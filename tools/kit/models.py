#!/usr/bin/env python3
"""Which model does which work: reads .claude/models.toml, the one place where that is decided.

    python3 tools/kit/models.py show                    who works with which model and effort
    python3 tools/kit/models.py apply                   copy the choices to where Claude Code reads them (make models)
    python3 tools/kit/models.py start spec              open a stage with its model for the whole session (make start RUN=...)
    python3 tools/kit/models.py usage [--days 30]       what sessions and night runs on this machine cost (make usage)
    python3 tools/kit/models.py claude                  where the claude command is

A model or effort named in a skill holds only for the turn that starts it, so `start` also passes both to the session,
and `apply` writes those of [default] to settings.json for every later turn.
Standard library only.
"""
from __future__ import annotations

import argparse
import collections
import datetime as dt
import json
import re
import shutil
import subprocess
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FILE = ".claude/models.toml"
FAMILIES = ("opus", "sonnet", "haiku", "fable")
MODEL = re.compile(rf"(?:{'|'.join(FAMILIES)})(?:\[1m\])?|claude-[a-z0-9]+(?:-[a-z0-9]+)+(?:\[1m\])?")
EFFORT = ("low", "medium", "high", "xhigh", "max")
NIGHT = {"features": int, "parallel": int, "feature_budget": (int, float), "total_budget": (int, float), "fallback": list}
GROUPS = ("stages", "features", "reviewers")
# Dollars for a million tokens: input, written to the cache for 5 minutes, for an hour, read from it, output. List prices of
# December 2026: https://platform.claude.com/docs/en/about-claude/pricing. The report names a model that is missing here.
PRICES = {"claude-opus-5-6": (4, 5, 8, 0.2, 20), "claude-sonnet-5-6": (2, 2.5, 4, 0.1, 10)}


class Wrong(Exception):
    """models.toml says something that would not work."""


def load(text: str) -> dict:
    """The settings with every gap filled from [default]. Raises Wrong with every fault it finds."""
    try:
        raw = tomllib.loads(text)
    except tomllib.TOMLDecodeError as e:
        raise Wrong(f"{FILE}: {e}") from None
    bad = [f"[{k}] is not a section; use default, {', '.join(GROUPS)} or night" for k in raw if k not in ("default", "night", *GROUPS)]

    def entry(where: str, value: object, base: dict) -> dict:
        if not isinstance(value, dict):
            bad.append(f"{where} should look like {{ model = \"opus\", effort = \"high\" }}")
            return base
        bad.extend(f"{where}: '{k}' is not a setting; use model or effort" for k in value if k not in ("model", "effort"))
        merged = base | {k: v for k, v in value.items() if k in ("model", "effort")}
        if not MODEL.fullmatch(str(merged.get("model"))):
            bad.append(f"{where}: model '{merged.get('model')}' is neither {', '.join(FAMILIES)} nor a full name such as claude-opus-5-6")
        if merged.get("effort") not in EFFORT:
            bad.append(f"{where}: effort '{merged.get('effort')}' is not one of {', '.join(EFFORT)}")
        return merged

    default = entry("default", raw.get("default", {}), {})
    if default.get("effort") == "max":  # Claude Code would refuse the settings file
        bad.append("default: effort 'max' can't be what every session starts with; use xhigh or less")
    out: dict = {"default": default}
    for group in GROUPS:
        out[group] = {name: entry(f"{group}.{name}", v, default) for name, v in raw.get(group, {}).items()}
    bad.extend(f"features.{r} is missing" for r in ("normal", "high") if r not in out["features"])
    night = raw.get("night", {})
    for k, kind in NIGHT.items():
        v = night.get(k)
        if not isinstance(v, kind) or isinstance(v, bool) or (k != "fallback" and v <= 0):
            bad.append(f"night.{k} is missing or not {'a list of models' if k == 'fallback' else 'a number above 0'}")
        elif k == "fallback":
            bad.extend(f"night.fallback: '{m}' is not a model" for m in v if not MODEL.fullmatch(str(m)))
    bad.extend(f"night.{k} is not a setting; use {', '.join(NIGHT)}" for k in night if k not in NIGHT)
    out["night"] = night
    if bad:
        raise Wrong("\n".join(f"{FILE}: {b}" for b in dict.fromkeys(bad)))
    return out


def read(root: Path = ROOT) -> dict:
    p = root / FILE
    if not p.is_file():
        raise Wrong(f"{FILE} is missing")
    return load(p.read_text(encoding="utf-8"))


def choice(settings: dict, words: str, risk: str = "normal") -> dict:
    """The model and effort for a command such as "spec D-16" or "feature F-012"."""
    name = words.strip().lstrip("/").split(" ")[0]
    if name == "feature":
        return settings["features"][risk]
    if name not in settings["stages"]:
        raise Wrong(f"'{name}' is not a stage; use feature, {', '.join(settings['stages'])}")
    return settings["stages"][name]


def with_fields(text: str, fields: dict[str, str]) -> str:
    """The same file with these front matter fields set, right after its description."""
    head, body = re.match(r"(---\n.*?\n)(---\n.*)", text, re.S).groups()
    head = re.sub(r"^(?:model|effort):.*\n", "", head, flags=re.M)
    lines = "".join(f"{k}: {v}\n" for k, v in fields.items())
    return re.sub(r"^(description:.*\n)", lambda m: m[1] + lines, head, count=1, flags=re.M) + body


def wanted(root: Path, settings: dict) -> dict[Path, str]:
    """Every file that repeats a choice, as it should read."""
    out: dict[Path, str] = {}
    bad = []
    for group, pattern, name_of in (("stages", "skills/*/SKILL.md", lambda p: p.parent.name), ("reviewers", "agents/*.md", lambda p: p.stem)):
        files = {name_of(p): p for p in sorted((root / ".claude").glob(pattern))}
        files.pop("feature", None)  # its model depends on the risk, so the session that starts it brings it
        bad += [f"{group}.{n} is missing" for n in files if n not in settings[group]]
        bad += [f"{group}.{n} has no file" for n in settings[group] if n not in files]
        out |= {p: with_fields(p.read_text(encoding="utf-8"), settings[group][n]) for n, p in files.items() if n in settings[group]}
    if bad:
        raise Wrong("\n".join(f"{FILE}: {b}" for b in bad))
    p = root / ".claude/settings.json"
    config = json.loads(p.read_text(encoding="utf-8"))
    want = {"model": settings["default"]["model"], "effortLevel": settings["default"]["effort"]}
    if any(config.get(k) != v for k, v in want.items()):
        first = {"$schema": config.pop("$schema")} if "$schema" in config else {}
        rest = {k: v for k, v in config.items() if k not in want}
        out[p] = json.dumps(first | want | rest, indent=2, ensure_ascii=False) + "\n"
    return out


def out_of_date(root: Path) -> list[Path]:
    return [p for p, text in wanted(root, read(root)).items() if p.read_text(encoding="utf-8") != text]


def apply(root: Path) -> int:
    settings = read(root)
    stale = {p: t for p, t in wanted(root, settings).items() if p.read_text(encoding="utf-8") != t}
    for p, text in stale.items():
        p.write_text(text, encoding="utf-8")
        print(f"updated {p.relative_to(root).as_posix()}")
    if not stale:
        print("everything already agrees with models.toml")
    print()
    return show(settings)


def show(settings: dict) -> int:
    rows = [("any other session", settings["default"])]
    rows += [(f"/{n}", v) for n, v in settings["stages"].items()]
    rows += [(f"/feature, {n} risk", v) for n, v in settings["features"].items()] + list(settings["reviewers"].items())
    for name, v in rows:
        print(f"  {name:26} {v['model']:20} {v['effort']}")
    n = settings["night"]
    print(f"\n  a night: features {n['features']}, at once {n['parallel']}, ${n['feature_budget']:g} each, ${n['total_budget']:g} in all; "
          f"fallback: {', '.join(n['fallback']) or 'none'}")
    return 0


def find_claude(home: Path | None = None) -> str | None:
    """The claude command, or the one inside the VS Code or VSCodium extension, which is not on the PATH."""
    if exe := shutil.which("claude"):
        return exe
    inside = (home or Path.home()).glob(".vscode*/extensions/anthropic.claude-code-*/resources/native-binary/claude*")
    newest = max(inside, key=lambda p: [int(n) for n in re.findall(r"\d+", p.parts[-4])[:3]], default=None)
    return str(newest) if newest else None


def start(settings: dict, words: str) -> int:
    import check  # only here: the other commands need no repository

    words = words.strip().lstrip("/")
    risk = "normal"
    if words.split(" ")[0] == "feature":
        repo = check.Repo(str(ROOT))
        text = repo.on(check.start_point(repo), check.FEATURES)
        features = check.load_features(text) if text else []
        asked = re.search(r"F-\d{3}", words)
        found = [f for f in features if f["id"] == asked[0]] if asked else check.ready(features)
        risk = found[0]["risk"] if found else "high"  # a fix, or nothing planned yet: the careful choice
    c = choice(settings, words, risk)
    exe = find_claude()
    if not exe:
        raise Wrong("Claude Code is not installed: https://code.claude.com/docs")
    print(f"/{words} with {c['model']}, effort {c['effort']}")
    return subprocess.call([exe, "--model", c["model"], "--effort", c["effort"], f"/{words}"], cwd=ROOT)


# ---------------------------------------------------------------- what it cost

def cost(model: str, u: dict) -> list[float]:
    """Dollars for one answer: input, written to the cache, read from it, output."""
    p, made = PRICES[model], u.get("cache_creation") or {"ephemeral_1h_input_tokens": u.get("cache_creation_input_tokens", 0)}
    written = made.get("ephemeral_5m_input_tokens", 0) * p[1] + made.get("ephemeral_1h_input_tokens", 0) * p[2]
    return [x / 1e6 for x in (u.get("input_tokens", 0) * p[0], written, u.get("cache_read_input_tokens", 0) * p[3], u.get("output_tokens", 0) * p[4])]


def talk(path: Path, since: str) -> tuple[str, dict[str, tuple[str, dict]], int]:
    """The stage a session was opened with, its answers by id, because each is written down once for every block it has,
    and how often its context was full and had to be summarised."""
    stage, answers, full = "other", {}, 0
    with open(path, encoding="utf-8", errors="replace") as f:
        for line in f:
            full += '"subtype":"compact_boundary"' in line  # quoted inside a message, it would have backslashes
            if stage == "other" and (m := re.search(r"<command-name>/([\w-]+)", line)) and (ROOT / ".claude/skills" / m[1]).is_dir():
                stage = f"/{m[1]}"
            if '"usage"' not in line or '"assistant"' not in line:  # the rest is large: pictures, files that were read
                continue
            try:
                d = json.loads(line)
            except ValueError:
                continue
            said = d.get("message") or {}
            if d.get("type") == "assistant" and said.get("usage") and d.get("timestamp", "") >= since:
                answers[said["id"]] = said["model"], said["usage"]
    return stage, answers, full


def sessions(folder: Path, since: str) -> None:
    """What the sessions a person started cost, by stage, from the transcripts Claude Code keeps on this machine for 30 days."""
    rows, parts, unknown = collections.defaultdict(lambda: [0, 0, 0.0, 0.0, 0]), [0.0] * 4, set()
    for path in sorted(folder.glob("*.jsonl")):
        stage, answers, full = talk(path, since)
        if not answers:
            continue
        row = rows[stage]
        row[0] += 1
        row[1] += len(answers)
        row[4] += full
        agents = [a for p in path.with_suffix("").glob("subagents/**/*.jsonl") for a in talk(p, since)[1].values()]
        for column, found in ((2, answers.values()), (3, agents)):
            for model, u in found:
                if model not in PRICES:
                    unknown.add(model)
                    continue
                dollars = cost(model, u)
                row[column] += sum(dollars)
                if column == 2:
                    parts = [a + b for a, b in zip(parts, dollars)]
    if not rows:
        return
    print(f"sessions you started: about ${sum(r[2] + r[3] for r in rows.values()):.2f} at list prices. On a subscription, use it only to compare\n")
    print(f"{'work':24}{'sessions':>9}{'answers':>9}{'summarised':>12}{'$ itself':>10}{'$ agents':>10}")
    for stage, (n, answers, own, agents, full) in sorted(rows.items(), key=lambda r: -r[1][2] - r[1][3]):
        print(f"{stage:24}{n:9}{answers:9}{full:12}{own:10.2f}{agents:10.2f}")
    print("\nsummarised: how often the context was full. Work that has it often is too large for one session")
    print(f"the sessions themselves: written to the cache ${parts[1]:.2f}, read from it ${parts[2]:.2f}, answers and thinking ${parts[3]:.2f}")
    if unknown := unknown - {"<synthetic>"}:
        print(f"not counted, because tools/kit/models.py has no price for them: {', '.join(sorted(unknown))}")
    print()


def usage(log: Path, days: int, folder: Path | None = None) -> int:
    since = (dt.date.today() - dt.timedelta(days=days)).isoformat()
    if folder:
        sessions(folder, since)
    runs = [json.loads(x) for x in log.read_text(encoding="utf-8").splitlines() if x.strip()] if log.is_file() else []
    runs = [r for r in runs if r["at"][:10] >= since]
    if not runs:
        print(f"no night runs in the last {days} days on this machine")
        return 0
    total = sum(r["cost"] for r in runs)
    print(f"{len(runs)} night runs in the last {days} days, about ${total:.2f}\n")

    groups = collections.defaultdict(list)
    for r in runs:
        groups[r["work"], r["model"], r["effort"]].append(r)
    print(f"{'work':24}{'model':20}{'effort':8}{'runs':>5}{'done':>6}{'$ per done':>12}{'minutes':>9}")
    for (work, model, effort), rs in sorted(groups.items()):
        done = sum(r["status"] == "DONE" for r in rs)
        per = f"{sum(r['cost'] for r in rs) / done:.2f}" if done else "-"
        print(f"{work:24}{model:20}{effort:8}{len(rs):5}{done:6}{per:>12}{sum(r['minutes'] for r in rs) / len(rs):9.0f}")

    by_model = collections.Counter()
    for r in runs:
        by_model.update(r["models"])
    print("\nwhere the money went (reviewers and Claude Code's own helpers included)")
    for model, cost in by_model.most_common():
        print(f"  {model:32} ${cost:8.2f}  {100 * cost / (sum(by_model.values()) or 1):3.0f} %")
    dear = sorted(runs, key=lambda r: -r["cost"])[:3]
    print("\nmost expensive: " + ", ".join(f"{r['id']} ${r['cost']:.2f} ({r['status']})" for r in dear))
    if min(len(rs) for rs in groups.values()) < 10:
        print("With fewer than ten runs in a row of the table, a difference between models may be chance.")
    return 0


def main(argv: list[str] | None = None) -> int:
    for s in (sys.stdout, sys.stderr):
        if hasattr(s, "reconfigure"):
            s.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="what", required=True)
    sub.add_parser("show")
    sub.add_parser("apply")
    sub.add_parser("claude")
    sub.add_parser("start").add_argument("words")
    sub.add_parser("usage").add_argument("--days", type=int, default=30)
    a = p.parse_args(argv)
    try:
        if a.what == "usage":
            return usage(ROOT / "runs/usage.jsonl", a.days, Path.home() / ".claude/projects" / re.sub(r"[^A-Za-z0-9]", "-", str(ROOT)))
        if a.what == "claude":
            print(find_claude() or "claude")
            return 0
        if a.what == "apply":
            return apply(ROOT)
        return show(read()) if a.what == "show" else start(read(), a.words)
    except Wrong as e:
        print(e)
        return 1


if __name__ == "__main__":
    sys.exit(main())
