"""Compute the expected numbers, write them to expected/*.json and into the generated blocks of docs/. With --check: fail when either is stale."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

from cases import all_cases, june, october
from compare import codes_without_mark, compare, form
from read import ROOT
from render import BLOCKS

EXPECTED = Path(__file__).parent / "expected"
BLOCK = re.compile(r"(<!-- BEGIN GENERATED: ([a-z0-9-]+) -->\n).*?(<!-- END GENERATED -->)", re.S)


def main(check: bool) -> int:
    cases = all_cases() | {"comparison": {"sheets": compare(), "codes": codes_without_mark()}}
    first, corrected, november = october()
    cases |= {"form_october": form(first), "form_october_corrected": form(corrected), "form_november": form(november), "form_june": form(june("meter_failed"))}
    files = {EXPECTED / f"{name}.json": json.dumps(value, ensure_ascii=False, indent=1) + "\n" for name, value in cases.items()}
    problems = []
    for doc in sorted((ROOT / "docs").rglob("*.md")):
        old = doc.read_text(encoding="utf-8")
        unknown = {m[2] for m in BLOCK.finditer(old)} - set(BLOCKS)
        if unknown or old.count("<!-- BEGIN GENERATED") != len(BLOCK.findall(old)):
            problems.append(f"{doc.relative_to(ROOT).as_posix()}: a generated block has no known name or no end {sorted(unknown)}")
            continue
        files[doc] = BLOCK.sub(lambda m: f"{m[1]}{BLOCKS[m[2]](cases)}\n{m[3]}", old)
    stale = [p for p, new in files.items() if not p.exists() or p.read_text(encoding="utf-8") != new]
    stray = [p for p in EXPECTED.glob("*") if p not in files]
    problems += [f"{p.relative_to(ROOT).as_posix()}: nothing computes this file" for p in stray]
    if check:
        problems += [f"{p.relative_to(ROOT).as_posix()}: stale; run make reference" for p in stale]
    elif not problems:
        EXPECTED.mkdir(exist_ok=True)
        for p in stale:
            p.write_text(files[p], encoding="utf-8", newline="\n")
            print("wrote", p.relative_to(ROOT).as_posix())
    print("\n".join(problems) or f"reference: {len(cases)} files and every generated block are current")
    return bool(problems)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main("--check" in sys.argv[1:]))
