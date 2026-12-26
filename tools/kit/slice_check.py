#!/usr/bin/env python3
"""Measure how separable a Go backend is. The architect stage uses it as proof, CI as a guard.

    python3 tools/kit/slice_check.py spread  [--repo .] [--unit GLOB ...]     how many units one feature touches
    python3 tools/kit/slice_check.py imports [--repo .] [--modules DIR] [--public NAME]   who reaches into whom
    python3 tools/kit/slice_check.py tables  [--repo .] [--modules DIR]       who names another module's tables

`imports` and `tables` exit 1 when a module crosses another module's boundary. A module is a folder
directly under --modules (default backend/internal/modules); other modules may import only its --public package
(default "contract"). `spread` reads the feat(...) commits of the git history and only reports.
Standard library only.
"""
from __future__ import annotations

import argparse
import collections
import fnmatch
import re
import statistics
import subprocess
import sys
from pathlib import Path

GO_IMPORT = re.compile(r'^\s*(?:import\s+)?(?:[\w.]+\s+)?"([^"]+)"', re.M)
IMPORT_BLOCK = re.compile(r"^import\s*\((.*?)^\)|^import\s+[^\n(]+$", re.M | re.S)
CREATE_TABLE = re.compile(r"create\s+table\s+(?:if\s+not\s+exists\s+)?[\"`]?(?:\w+\.)?(\w+)", re.I)
STRINGS = re.compile(r'`[^`]*`|"(?:[^"\\\n]|\\.)*"')
# A table stands after one of these words. Comments, quoted values and columns are not tables.
NOT_CODE = re.compile(r"--[^\n]*|/\*.*?\*/|'(?:[^']|'')*'", re.S)
NAME = r'"?(?:\w+"?\."?)?(\w+)"?'
TABLE_AFTER = re.compile(rf"(?<!distinct )\b(?:from|join|into|update|references|table)\s+(?:only\s+)?{NAME}", re.I)
NEXT_TABLE = re.compile(rf"(?:\s+(?:as\s+)?\w+)?\s*,\s*{NAME}", re.I)
IS_SQL = re.compile(r"^\W*from\b|\b(select|insert|delete|join|set|references|table)\b", re.I)


def sources(repo: Path, under: Path, *suffixes: str):
    for p in sorted(under.rglob("*")):
        if p.suffix in suffixes and not p.name.endswith("_test.go") and p.is_file():
            yield p, p.relative_to(repo).as_posix(), p.read_text(encoding="utf-8")


def imports_of(text: str) -> set[str]:
    return {m for block in IMPORT_BLOCK.finditer(text) for m in GO_IMPORT.findall(block.group(0))}


def import_prefix(repo: Path, modules: Path) -> str:
    """The import path of the modules folder, by the nearest go.mod above it."""
    home = next((d for d in modules.parents if (d / "go.mod").is_file()), None)
    if home is None or not home.is_relative_to(repo):
        sys.exit(f"no go.mod above {modules.relative_to(repo).as_posix()}")
    name = re.search(r"^module\s+(\S+)", (home / "go.mod").read_text(encoding="utf-8"), re.M)[1]
    return f"{name}/{modules.relative_to(home).as_posix()}/"


def spread(repo: Path, units: list[str], root: str) -> int:
    out = subprocess.run(["git", "-C", str(repo), "log", "--no-merges", "--reverse", "--numstat", "--format=@%h %s"],
                         capture_output=True, text=True, encoding="utf-8", check=True).stdout
    commits: list[tuple[str, list[str]]] = []
    for line in out.splitlines():
        if line.startswith("@"):
            commits.append((line[1:], []))
        elif line.strip():
            commits[-1][1].append(line.split("\t", 2)[2])

    def unit(path: str) -> str:
        folder = path.rsplit("/", 1)[0]
        best = ""
        for u in units:
            depth = u.count("/") + 1
            head = "/".join(folder.split("/")[:depth])
            if fnmatch.fnmatchcase(head, u) and len(head) > len(best):
                best = head
        return best or folder

    widths, touched = [], collections.Counter()
    for title, files in commits:
        code = [f for f in files if f.startswith(root) and f.endswith(".go") and not f.endswith("_test.go")]
        if not re.match(r"\w+ feat\(", title) or len(code) < 3:
            continue
        found = sorted({unit(f) for f in code})
        widths.append(len(found))
        touched.update(set(code))
        print(f"{len(found):3d} units  {title[:78]}")
    if not widths:
        print("no feature commits that change three or more backend files")
        return 0
    print(f"\n{len(widths)} features; units per feature: median {statistics.median(widths):g}, most {max(widths)}")
    print("files most features had to change: " + ", ".join(f"{f} ({n})" for f, n in touched.most_common(3)))
    return 0


def crossings(repo: Path, modules: Path, public: str) -> list[str]:
    prefix = import_prefix(repo, modules)
    bad = []
    for _, name, text in sources(repo, modules, ".go"):
        own = name[len(modules.relative_to(repo).as_posix()) + 1:].split("/")[0]
        for imp in imports_of(text):
            if imp.startswith(prefix):
                other, _, rest = imp[len(prefix):].partition("/")
                if other != own and rest.split("/")[0] != public:
                    bad.append(f"{name} imports {other}/{rest or '(root)'}; only {other}/{public} is open to other modules")
    return bad


def tables_in(sql: str) -> set[str]:
    """The tables a statement names, also the later ones in `from a, b`."""
    sql, found = NOT_CODE.sub(" ", sql), set()
    for m in TABLE_AFTER.finditer(sql):
        while m:
            found.add(m[1].lower())
            m = NEXT_TABLE.match(sql, m.end())
    return found


def table_crossings(repo: Path, modules: Path) -> list[str]:
    base = modules.relative_to(repo).as_posix()
    files = [(name, name[len(base) + 1:].split("/")[0], text) for _, name, text in sources(repo, modules, ".go", ".sql")]
    owner: dict[str, str] = {}
    bad = []
    for name, own, text in files:
        for table in CREATE_TABLE.findall(text):
            if owner.setdefault(table.lower(), own) != own:
                bad.append(f"{name} creates table {table}, which {owner[table.lower()]} also creates")
    for name, own, text in files:
        spans = [text] if name.endswith(".sql") else [s[1:-1] for s in STRINGS.findall(text)]
        words = {w for s in spans if IS_SQL.search(s) for w in tables_in(s)}
        words |= {s.strip('"`').lower() for s in re.findall(r"\.(?:Table|From|Join)\((\"[^\"]+\"|`[^`]+`)", text)}
        for table in sorted(words & owner.keys()):
            if owner[table] != own:
                bad.append(f"{name} names table {table}, which belongs to {owner[table]}")
    return bad


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("what", choices=["spread", "imports", "tables"])
    p.add_argument("--repo", default=".")
    p.add_argument("--modules", default="backend/internal/modules")
    p.add_argument("--public", default="contract")
    p.add_argument("--root", default="backend/", help="spread: count files under this path")
    p.add_argument("--unit", action="append", help="spread: a glob that names one unit, for example backend/internal/modules/*")
    a = p.parse_args()
    repo = Path(a.repo).resolve()
    if a.what == "spread":
        return spread(repo, a.unit or ["backend/internal/modules/*", "backend/internal/*"], a.root)
    modules = repo / a.modules
    if not modules.is_dir():
        print(f"{a.modules} does not exist yet; nothing to check")
        return 0
    bad = crossings(repo, modules, a.public) if a.what == "imports" else table_crossings(repo, modules)
    for line in bad:
        print(line)
    names = [d.name for d in sorted(modules.iterdir()) if d.is_dir()]
    print(f"{len(names)} modules ({', '.join(names)}); {len(bad)} boundary crossings")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
