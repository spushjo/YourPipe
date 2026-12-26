#!/usr/bin/env python3
"""Run sessions without anyone watching: a fresh Claude Code session per feature, each in its own worktree.

    python3 tools/kit/night_run.py --dry-run                 what would run, and whether it is safe to start
    python3 tools/kit/night_run.py                           a night as .claude/models.toml sets it
    python3 tools/kit/night_run.py --max 4 --parallel 2 --total 40 --until 07:00    other limits for one night
    python3 tools/kit/night_run.py F-012 F-015               these features, in this order
    python3 tools/kit/night_run.py --stage "spec 02-readings"    one run of another stage instead of features

It takes features that are ready and have no open pull request, runs `/feature` on each, and writes
runs/<date and time>/report.md for the morning, and what each run cost to runs/usage.jsonl.
Models, effort and limits come from .claude/models.toml on main. It never merges. It starts nothing new after --until, when --total
could not cover another feature, after two features in a row that did not finish, or when Claude Code itself
reports an error.
Budgets are Claude Code's own estimate in dollars; on a subscription they only bound the usage.
Standard library only.
"""
from __future__ import annotations

import argparse
import concurrent.futures as cf
import datetime as dt
import json
import os
import re
import shutil
import subprocess
import sys
import threading
import time
from pathlib import Path

import check
import models

ROOT = Path(__file__).resolve().parents[2]
OLDEST = (2, 1, 353)  # long commands, cut-off results and earlier answers were put right for `claude -p` up to here
ALONE = ("spec", "backlog")  # the other stages ask questions, or write to .claude/, which Claude Code lets only a person approve
STATUS = re.compile(r"^\W*Status:\W*(DONE|PARTIAL|BLOCKED|WAITING)\b", re.M)
LOG = threading.Lock()
ENV = {
    "KIT_UNATTENDED": "1",  # the Stop hook then refuses to wait for an answer
    "CLAUDE_CODE_DISABLE_BACKGROUND_TASKS": "1",  # reviewers finish before the turn does, so its end is really the end
    "CLAUDE_CODE_DISABLE_AUTO_MEMORY": "1",  # its notes would steer every later session without a person having seen them
    "BASH_DEFAULT_TIMEOUT_MS": "1200000",  # make verify runs for minutes, and may no longer move to the background
    "BASH_MAX_TIMEOUT_MS": "1200000",
}


def sh(*cmd: str, **kw) -> subprocess.CompletedProcess:
    exe = shutil.which(cmd[0])
    if not exe:
        return subprocess.CompletedProcess(cmd, 127, "", f"{cmd[0]} is not installed")
    return subprocess.run([exe, *cmd[1:]], cwd=ROOT, capture_output=True, text=True, encoding="utf-8", errors="replace", **kw)


def preflight(features: bool) -> list[str]:
    """Everything that would make an unattended run unsafe or pointless."""
    bad = []
    version = re.search(r"(\d+)\.(\d+)\.(\d+)", sh("claude", "--version").stdout or "")
    if not version:
        return ["Claude Code is not installed: https://code.claude.com/docs"]
    if tuple(map(int, version.groups())) < OLDEST:
        bad.append(f"Claude Code {version[0]} is older than {'.'.join(map(str, OLDEST))}: run `claude update`")
    if "Invalid settings" in (sh("claude", "doctor").stdout or ""):
        bad.append("`claude doctor` reports invalid settings; an unattended run would ignore the whole file, deny rules and hooks included")
    if sh("gh", "auth", "status").returncode:
        bad.append("the GitHub CLI is not signed in: run `gh auth login`")
        return bad
    sh("git", "fetch", "--quiet", "origin")
    rule = sh("gh", "api", "repos/{owner}/{repo}/branches/main", "--jq", ".protected").stdout.strip() == "true"
    ruleset = sh("gh", "api", "repos/{owner}/{repo}/rules/branches/main", "--jq", 'any(.[]; .type == "pull_request")').stdout.strip() == "true"
    if not (rule or ruleset):
        bad.append("main is not protected on GitHub; an unattended agent could push to it")
    repo = check.Repo(str(ROOT))
    try:
        if features:  # another stage checks its own gate when it starts
            bad += check.gate(repo, repo.main_ref(), "build")
    except check.Broken as e:
        bad.append(str(e))
    return bad


def candidates(wanted: list[str]) -> tuple[list[dict], list[str]]:
    repo = check.Repo(str(ROOT))
    features = check.load_features(repo.on(repo.main_ref(), check.FEATURES))
    pulls = json.loads(sh("gh", "pr", "list", "--state", "open", "--limit", "200", "--json", "title,headRefName,url").stdout or "[]")
    open_pr = {i: p["url"] for p in pulls for i in re.findall(r"F-\d{3}", f"{p['title']} {p['headRefName']}")}
    start, notes = [], []
    for f in check.ready(features):
        if f["id"] in open_pr:
            notes.append(f"{f['id']} waits for you: {open_pr[f['id']]}")
        else:
            start.append(f)
    if wanted:
        by_id = {f["id"]: f for f in start}
        notes += [f"{i} was asked for but is not ready, or has an open pull request" for i in wanted if i not in by_id]
        start = [by_id[i] for i in wanted if i in by_id]
    return start, notes


def stage_job(text: str) -> dict:
    words = text.strip().lstrip("/")
    slug = re.sub(r"[^a-z0-9]+", "-", words.lower()).strip("-")[:40]
    return {"id": slug, "title": f"/{words}", "module": "-", "risk": "high", "prompt": f"/{words}", "stage": words.split(" ")[0]}


def command(feature: dict, a: argparse.Namespace) -> list[str]:
    c = a.settings["stages"][feature["stage"]] if "stage" in feature else a.settings["features"][feature["risk"]]
    c = c | ({"model": a.model} if a.model else {}) | ({"effort": a.effort} if a.effort else {})
    fallback = [m for m in a.settings["night"]["fallback"] if m != c["model"]]
    cmd = ["claude", "-p", feature.get("prompt") or f"/feature {feature['id']}", "--worktree", feature["id"].lower(), "--name", f"night {feature['id']}",
           "--permission-mode", "auto", "--permission-prompts", "none", "--model", c["model"], "--effort", c["effort"],
           "--max-budget-usd", f"{a.budget:g}", "--output-format", "json"]
    return cmd + (["--fallback-model", ",".join(fallback)] if fallback else [])


def worktree_of(feature: dict) -> str:
    for line in sh("git", "worktree", "list", "--porcelain").stdout.splitlines():
        if line.startswith("worktree ") and line.endswith(f"/{feature['id'].lower()}"):
            return line.removeprefix("worktree ")
    return ""


def run(feature: dict, a: argparse.Namespace, out: Path) -> dict:
    began = time.monotonic()
    cmd = command(feature, a)
    r = sh(*cmd, env=os.environ | ENV, stdin=subprocess.DEVNULL)
    (out / f"{feature['id']}.json").write_text(r.stdout or "{}", encoding="utf-8")
    if r.stderr:
        (out / f"{feature['id']}.stderr.txt").write_text(r.stderr, encoding="utf-8")
    try:
        answer = json.loads(r.stdout)
    except ValueError:
        answer = {"is_error": True, "result": (r.stderr or r.stdout or f"exit code {r.returncode}").strip()[-500:]}
    # If something did run in the background and started another turn, the status sits in an earlier answer.
    texts = [*(answer.get("earlier_results") or []), answer.get("result") or "\n".join(map(str, answer.get("errors") or []))]
    text = next((t for t in reversed(texts) if STATUS.search(t)), texts[-1])
    status = STATUS.search(text)
    spent_out = answer.get("subtype") == "error_max_budget_usd"  # this feature's limit, no reason to end the night
    error = not spent_out and (bool(answer.get("is_error")) or str(answer.get("subtype")).startswith("error"))
    done = {
        "feature": feature, "text": text, "error": error,
        "status": "OUT OF BUDGET" if spent_out else "ERROR" if error else status[1] if status else "NO STATUS",
        "pr": (re.findall(r"https://\S+?/pull/\d+", text) or [""])[-1],
        "cost": float(answer.get("total_cost_usd") or 0), "minutes": (time.monotonic() - began) / 60,
        "refused": [d.get("tool_name", "?") for d in answer.get("permission_denials") or []], "session": answer.get("session_id", ""),
    }
    line = {"at": dt.datetime.now().isoformat(timespec="seconds"), "id": feature["id"], "work": f"/{feature['stage']}" if "stage" in feature else f"feature, {feature['risk']} risk",
            "model": cmd[cmd.index("--model") + 1], "effort": cmd[cmd.index("--effort") + 1], "status": done["status"], "pr": done["pr"],
            "cost": done["cost"], "minutes": round(done["minutes"], 1),
            "models": {m: float((u or {}).get("costUSD") or 0) for m, u in (answer.get("modelUsage") or {}).items()}}
    with LOG, open(out.parent / "usage.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps(line, ensure_ascii=False) + "\n")
    # With a pull request everything is pushed, and a leftover copy would keep the branch from being opened elsewhere.
    if done["pr"] and (path := worktree_of(feature)):
        sh("git", "worktree", "remove", path)  # refuses if anything is not committed
    done["left"] = worktree_of(feature)
    return done


def report(results: list[dict], notes: list[str], ended: str) -> str:
    lines = [f"# Night run {dt.date.today().isoformat()}", "", f"Stopped because {ended}. Spent about ${sum(r['cost'] for r in results):.2f}.", ""]
    if results:
        lines += ["| Feature | Status | Pull request | Cost | Minutes | Refused actions |", "| --- | --- | --- | --- | --- | --- |"]
        for r in results:
            lines.append(f"| {r['feature']['id']} {r['feature']['title']} | {r['status']} | {r['pr'] or '-'} | ${r['cost']:.2f} | {r['minutes']:.0f} | {', '.join(sorted(set(r['refused']))) or '-'} |")
    review = [r for r in results if r["status"] in ("DONE", "PARTIAL")]
    stuck = [r for r in results if r not in review]
    if review:
        lines += ["", "## Review and merge", "", *[f"- {r['pr']}{' (more parts follow)' if r['status'] == 'PARTIAL' else ''}{' **high risk**' if r['feature']['risk'] == 'high' else ''}" for r in review]]
    if stuck:
        lines += ["", "## Needs a decision or a look"]
        for r in stuck:
            facts = re.findall(r"^\W*((?:Blocker|Evidence|Options|Needed from):.*)$", r["text"], re.M)
            lines += ["", f"### {r['feature']['id']}: {r['status']}", "", *(facts or [r["text"].strip()[-600:] or "no output"])]
            if r["session"]:
                lines += ["", f"Look inside: `claude --resume {r['session']}`"]
            if r["left"]:
                lines += ["", f"Its unfinished copy of the code is in `{r['left']}`. The next run of the same work goes on there; to start afresh, remove it with `git worktree remove`."]
            if r["status"] == "OUT OF BUDGET":
                lines += ["", "Run it again with a higher `--budget`, or have `/backlog` cut it smaller."]
    if notes:
        lines += ["", "## Not started", "", *[f"- {n}" for n in notes]]
    return "\n".join(lines) + "\n"


def main() -> int:
    for s in (sys.stdout, sys.stderr):
        s.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("features", nargs="*", metavar="F-NNN")
    p.add_argument("--stage", metavar="TEXT", help='run one stage once instead: "spec", "spec 02-readings" or "backlog"')
    p.add_argument("--max", type=int, help="how many features to start")
    p.add_argument("--parallel", type=int, help="how many at once, never two in one module")
    p.add_argument("--budget", type=float, help="most dollars for one feature")
    p.add_argument("--total", type=float, help="most dollars for the night")
    p.add_argument("--until", help="start nothing new after this local time, for example 07:00")
    p.add_argument("--model", help="another model for this night, to try it out; reviewers keep theirs")
    p.add_argument("--effort", choices=models.EFFORT, help="another effort for this night")
    p.add_argument("--dry-run", action="store_true")
    a = p.parse_args()
    if a.stage is not None and a.stage.strip().lstrip("/").split(" ")[0] not in ALONE:
        p.error(f"--stage takes {' or '.join(ALONE)}; the other stages need a person")

    if a.stage and (a.model or a.effort):
        p.error("--model and --effort are for features; a stage carries its own choice from .claude/models.toml")
    if a.model and not models.MODEL.fullmatch(a.model):
        p.error(f"--model takes {', '.join(models.FAMILIES)} or a full name such as claude-opus-5-6")
    bad = preflight(features=not a.stage)
    try:
        repo = check.Repo(str(ROOT))
        a.settings = models.load(repo.on(repo.main_ref(), models.FILE) or "")
        if a.stage:
            models.choice(a.settings, a.stage)
        night = a.settings["night"]
        a.max, a.parallel = a.max or night["features"], a.parallel or night["parallel"]
        a.budget, a.total = a.budget or night["feature_budget"], a.total or night["total_budget"]
    except (models.Wrong, check.Broken) as e:
        bad.append(str(e))
    for b in bad:
        print(f"NOT SAFE TO START: {b}")
    if bad:
        return 1
    queue, notes = ([stage_job(a.stage)], []) if a.stage else candidates(a.features)
    queue = queue[: max(a.max, len(a.features))]
    if a.dry_run or not queue:
        print("\n".join(notes))
        for f in queue:
            print(f"would run {f['id']} ({f['module']}, {f['risk']} risk): {' '.join(command(f, a))}")
        if not queue:
            print("nothing is ready to start")
        return 0

    stop_at = None
    if a.until:
        stop_at = dt.datetime.combine(dt.date.today(), dt.time.fromisoformat(a.until))
        stop_at += dt.timedelta(days=stop_at <= dt.datetime.now())
    out = ROOT / "runs" / f"{dt.datetime.now():%Y-%m-%d-%H%M}"
    out.mkdir(parents=True, exist_ok=True)
    results: list[dict] = []
    running: dict[cf.Future, dict] = {}
    ended = ""

    def affordable() -> bool:
        return sum(r["cost"] for r in results) + a.budget * (len(running) + 1) <= a.total

    with cf.ThreadPoolExecutor(max_workers=a.parallel) as pool:
        while queue or running:
            if not ended:
                tail = [r["status"] for r in results[-2:]]
                if any(r["error"] for r in results):
                    ended = "Claude Code reported an error"
                elif len(tail) == 2 and not {"DONE", "PARTIAL"} & set(tail):
                    ended = "two features in a row did not finish"
                elif not running and not affordable():
                    ended = "the night's budget would not cover another feature"
                elif stop_at and dt.datetime.now() >= stop_at:
                    ended = f"it is past {a.until}"
            while queue and not ended and len(running) < a.parallel and affordable():
                busy = {f["module"] for f in running.values()}
                free = next((f for f in queue if f["module"] not in busy), None)
                if not free:
                    break
                queue.remove(free)
                print(f"{dt.datetime.now():%H:%M} {free['id']} starts")
                running[pool.submit(run, free, a, out)] = free
            if not running:
                break
            for future in cf.wait(running, return_when=cf.FIRST_COMPLETED).done:
                running.pop(future)
                r = future.result()
                results.append(r)
                print(f"{dt.datetime.now():%H:%M} {r['feature']['id']} {r['status']} {r['pr']} ${r['cost']:.2f}")
    notes += [f"{f['id']} {f['title']}" for f in queue]
    text = report(results, notes, ended or "every chosen feature was tried")
    (out / "report.md").write_text(text, encoding="utf-8")
    print(f"\n{text}\nSaved in {out.relative_to(ROOT).as_posix()}/report.md")
    return 0


if __name__ == "__main__":
    sys.exit(main())
