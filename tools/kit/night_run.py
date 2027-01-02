#!/usr/bin/env python3
"""Build a milestone without anyone watching: a fresh Claude Code session per feature, each in its own worktree.

    python3 tools/kit/night_run.py --dry-run                 what would run, and whether it is safe to start
    python3 tools/kit/night_run.py                           as .claude/models.toml sets it
    python3 tools/kit/night_run.py --max 20 --parallel 3 --total 150 --until 07:00    other limits for this run
    python3 tools/kit/night_run.py F-012 F-015               these features only, also if they wait with a draft
    python3 tools/kit/night_run.py --deliver                 open the milestone's pull request now, with what is finished
    python3 tools/kit/night_run.py --stage backlog           one run of another stage instead of features

The features of a milestone collect on the branch `milestone/M0`, which starts from main. The runner takes the features
that are ready there, runs `/feature` on each and merges its pull request into that branch, as soon as it has looked up
itself that CI passed on the last commit and, for high risk, that the acceptance-checker did. That makes the next ones
ready, and so it goes on. What can't go in is set aside with its reason, and everything that doesn't need it goes on.
When all are in, it opens one pull request into main. **It never merges into main**: that is the owner's word.

It starts nothing new after --until, when --total could not cover another feature, after three in a row that did not
get in, or when Claude Code itself reports an error. Start it again and it goes on where the branch stands.
It writes runs/<date and time>/report.md for the morning, and what each session cost to runs/usage.jsonl. Models, effort
and limits come from .claude/models.toml on main. Budgets are Claude Code's own estimate in dollars; on a subscription
they only bound the usage. Standard library only.
"""
from __future__ import annotations

import argparse
import collections
import concurrent.futures as cf
import datetime as dt
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import time
from pathlib import Path

import check
import models

ROOT = Path(__file__).resolve().parents[2]
OLDEST = (2, 1, 353)  # long commands, cut-off results and earlier answers were put right for `claude -p` up to here
ALONE = ("backlog",)  # the other stages ask questions, or write to .claude/, which Claude Code lets only a person approve
STATUS = re.compile(r"^\W*Status:\W*(DONE|PARTIAL|BLOCKED|WAITING)\b", re.M)
FINISHED = ("DONE", "PARTIAL")
SESSIONS = 3  # for one feature in one run: a part, the rest, and one that went wrong
IN_A_ROW = 3  # so many without a result are no accident any more
POLL = float(os.environ.get("KIT_POLL", "30"))  # seconds between two questions about CI
PATIENCE = 90  # so many questions, 45 minutes: a run may take 20, and two may stand before it
PULL = "url,number,title,body,state,isDraft,headRefOid,headRefName,baseRefName,mergeable,statusCheckRollup"
BODY = 60_000  # GitHub takes 65 536 characters
NOTHING = {"text": "", "error": False, "status": "NO STATUS", "pr": "", "cost": 0.0, "minutes": 0.0, "refused": [], "session": "", "in": False, "stop": False, "why": "", "left": ""}
LOG = threading.Lock()
FETCH = threading.Lock()
LAND = threading.Lock()  # one at a time, because each merge makes the others out of date
ENV = {
    "KIT_UNATTENDED": "1",  # the Stop hook then refuses to wait for an answer
    "CLAUDE_CODE_DISABLE_BACKGROUND_TASKS": "1",  # reviewers finish before the turn does, so its end is really the end
    "CLAUDE_CODE_DISABLE_AUTO_MEMORY": "1",  # its notes would steer every later session without a person having seen them
    "BASH_DEFAULT_TIMEOUT_MS": "1200000",  # make verify runs for minutes, and may no longer move to the background
    "BASH_MAX_TIMEOUT_MS": "1200000",
}


def sh(*cmd: str, **kw) -> subprocess.CompletedProcess:
    exe = models.find_claude() if cmd[0] == "claude" else shutil.which(cmd[0])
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
    repo = check.Repo(str(ROOT))
    try:
        bad += check.github(repo)
        if features:  # another stage checks its own gate when it starts
            bad += check.gate(repo, repo.main_ref(), "build")
    except check.Broken as e:
        bad.append(str(e))
    return bad


def fetch(*what: str) -> None:
    with FETCH:
        sh("git", "fetch", "--quiet", *what or ("origin",))


def forget_merged() -> None:
    """Drop what this machine still remembers of milestone branches that GitHub has deleted. Nothing else is pruned."""
    heads = f"refs/heads/{check.MILESTONES}*"
    fetch("--prune", "origin", f"+{heads}:{heads.replace('heads', 'remotes/origin')}")


def holds(ref: str, commit: str) -> bool:
    return sh("git", "merge-base", "--is-ancestor", commit, ref).returncode == 0


# ---------------------------------------------------------------- the milestone's branch

def features_on(ref: str) -> list[dict]:
    return check.load_features(check.Repo(str(ROOT)).on(ref, check.FEATURES))


def prepare(branch: str) -> str | None:
    """Make the milestone's branch, or bring into it what has come to main since. None, or what a person has to do first."""
    ref = f"origin/{branch}"
    if sh("git", "rev-parse", "--verify", "--quiet", f"{ref}^{{commit}}").returncode:
        commit = sh("git", "rev-parse", "origin/main").stdout.strip()
    elif holds(ref, "origin/main"):
        return None
    else:  # without a checkout, so that no hook of the product and no open file gets in the way
        merged = sh("git", "merge-tree", "--write-tree", "--name-only", "--no-messages", ref, "origin/main")
        tree, *files = merged.stdout.split("\n")
        if merged.returncode:
            return (f"main and {branch} changed the same lines in {', '.join(f for f in files if f) or merged.stderr.strip()}. Type `/feature fix: merge origin/main into {branch}`, "
                    "and merge its pull request with \"Create a merge commit\", not with a squash")
        made = sh("git", "commit-tree", tree.strip(), "-p", ref, "-p", "origin/main", "-m", f"Merge main into {branch}")
        commit = made.stdout.strip()
        if made.returncode:
            return f"git could not merge main into {branch}: {made.stderr.strip()[-300:]}"
    pushed = sh("git", "push", "--quiet", "origin", f"{commit}:refs/heads/{branch}")  # git notes the new place of origin's branch itself
    return f"GitHub did not take {branch}: {pushed.stderr.strip()[-300:]}" if pushed.returncode else None


def open_pulls() -> list[dict]:
    return json.loads(sh("gh", "pr", "list", "--state", "open", "--limit", "200", "--json", "title,headRefName,baseRefName,isDraft,url").stdout or "[]")


def feature_pulls(pulls: list[dict]) -> dict[str, dict]:
    return {i: p for p in pulls for i in re.findall(r"F-\d{3}", f"{p['title']} {p['headRefName']}")[:1]}


def ask(link: str) -> dict:
    """The pull request as GitHub has it. A line that breaks for a moment ends no night."""
    for wait in (1, 4, None):
        try:
            return check.gh(check.Repo(str(ROOT)), "pr", "view", link, "--json", PULL)
        except check.Broken:
            if wait is None:
                raise
            time.sleep(min(wait, POLL))


def notes_of(pull: dict):
    place = re.search(r"github\.com/([\w.-]+/[\w.-]+)/pull/", pull["url"])
    return lambda job: [n["message"] for n in check.gh(check.Repo(str(ROOT)), "api", f"repos/{place[1] if place else '{owner}/{repo}'}/check-runs/{job}/annotations")]


def unchecked(feature: dict, pull: dict) -> str | None:
    """Why a high-risk feature may not go in by itself."""
    if feature["risk"] != "high":
        return None
    found = check.verdict(check.Repo(str(ROOT)), pull["headRefName"])
    if not found:
        return "the acceptance-checker left no verdict on this machine, and high risk doesn't go in without one"
    if found["verdict"] != "PASS":
        return f"the acceptance-checker's last verdict is {found['verdict']}"
    return None if holds(pull["headRefOid"], found["commit"]) else "the acceptance-checker passed a commit that isn't part of this pull request"


def land(link: str, feature: dict, branch: str) -> tuple[str, str]:
    """Merge a finished feature into its milestone. Everything is looked up here; what the session said decides nothing.

    `in`; `repair`, which another session can do; `waits` for a person; `stop`, when no other feature would fare better."""
    with LAND:
        try:
            return landing(link, feature, branch)
        except (check.Broken, KeyError, ValueError) as e:
            return "waits", f"GitHub's answer could not be used: {e}"


def landing(link: str, feature: dict, branch: str) -> tuple[str, str]:
    updated = ""
    for _ in range(PATIENCE):
        pull = ask(link)
        if pull["state"] == "MERGED":
            fetch()
            return "in", "merged already"
        if pull["state"] != "OPEN":
            return "waits", "its pull request was closed"
        if pull["baseRefName"] != branch or not branch.startswith(check.MILESTONES):
            return "waits", f"its pull request goes into {pull['baseRefName']}, not into {branch}"
        if feature["id"] not in pull["headRefName"]:
            return "waits", f"its pull request comes from {pull['headRefName']}, which is another piece of work: read it, and merge it by hand if it is right"
        if pull["isDraft"]:
            return "waits", "its pull request is a draft"
        fetch()
        head = pull["headRefOid"]
        if why := unchecked(feature, pull):
            return "waits", why
        if not holds(head, f"origin/{branch}"):
            if pull["mergeable"] == "CONFLICTING":
                return "repair", f"it conflicts with {branch}"
            if updated != head:  # once for each commit; GitHub needs a moment to show the new one
                if (r := sh("gh", "pr", "update-branch", link)).returncode:
                    return "repair", f"GitHub could not bring it up to date with {branch}: {r.stderr.strip()[-200:]}"
                updated = head
            time.sleep(POLL)
            continue
        problem = check.ci_problem(pull, head, notes_of(pull))
        if problem and problem.startswith(check.NEVER_RAN):
            return "stop", problem
        if problem and not problem.startswith(check.UNFINISHED):
            return "repair", problem
        if problem or pull["mergeable"] == "UNKNOWN":
            time.sleep(POLL)
            continue
        with tempfile.TemporaryDirectory() as folder:
            body = Path(folder) / "body.md"
            body.write_text(pull["body"] or "", encoding="utf-8")
            r = sh("gh", "pr", "merge", link, "--squash", "--match-head-commit", head, "--subject", f"{pull['title']} (#{pull['number']})", "--body-file", str(body))
        fetch()
        if r.returncode and ask(link)["state"] != "MERGED":
            return "waits", f"GitHub did not merge it: {r.stderr.strip()[-300:]}"
        return "in", ""
    return "waits", "CI did not finish in time"


# ---------------------------------------------------------------- sessions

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
        a.spent.append(done["cost"])
    return done


def tidy(feature: dict) -> str:
    """Remove the session's copy of the code. What is left of it stays when something in it is not committed."""
    if path := worktree_of(feature):
        sh("git", "worktree", "unlock", path)  # Claude Code locks it, and nobody unlocks it after `claude -p`
        sh("git", "worktree", "remove", path)
    return worktree_of(feature)


def build(feature: dict, a: argparse.Namespace, out: Path, room, link: str = "") -> dict:
    """One feature, from its session to the milestone's branch. `link`: it has a pull request already, so only try that."""
    done = NOTHING | ({"feature": feature, "status": "DONE", "pr": link} if link else run(feature, a, out))
    for again in (True, False):
        if "stage" in feature or done["error"] or done["status"] not in FINISHED:
            break
        if not done["pr"]:
            done["why"] = "it named no pull request"
            break
        state, done["why"] = land(done["pr"], feature, a.branch)
        done["in"], done["stop"] = state == "in", state == "stop"
        if state != "repair" or not again or not room(0):
            break
        print(f"{dt.datetime.now():%H:%M} {feature['id']} goes back to a session: {done['why'][:120]}")
        more = run(feature, a, out)
        done |= more | {k: done[k] + more[k] for k in ("cost", "minutes", "refused")}
    # With a pull request everything is pushed, and a leftover copy would keep the branch from being opened elsewhere.
    done["left"] = tidy(feature) if done["pr"] else worktree_of(feature)
    return done


# ---------------------------------------------------------------- what the owner gets

def section(text: str, heading: str) -> str:
    """What stands under a heading of a pull request's description, without the template's comments."""
    text = re.sub(r"<!--.*?-->", "", text.replace("\r\n", "\n"), flags=re.S)
    m = re.search(rf"^## {re.escape(heading)}[ ]*\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    return m[1].strip() if m else ""


def delivery(branch: str) -> tuple[str, str]:
    """Title and text of the pull request that brings a milestone to main."""
    name = branch.removeprefix(check.MILESTONES)
    before = {f["id"] for f in features_on("origin/main") if f["passes"]}
    ours = [f for f in features_on(f"origin/{branch}") if f["milestone"] == name]
    new, missing = [f for f in ours if f["passes"] and f["id"] not in before], [f for f in ours if not f["passes"]]
    commits = {}
    for entry in sh("git", "log", "--first-parent", "--no-merges", "--format=%s%n%b%x00", f"origin/main..origin/{branch}").stdout.split("\0"):
        title, _, text = entry.strip().partition("\n")
        for i in re.findall(r"F-\d{3}", title)[:1]:
            commits.setdefault(i, []).append((title, text))
    def pulls(i: str) -> str:
        return ", ".join(re.findall(r"\(#\d+\)$", t)[0].strip("()") for t, _ in commits.get(i, []) if re.search(r"\(#\d+\)$", t)) or "-"
    def collected(heading: str) -> list[str]:
        return [f"**{f['id']} {f['title']}**\n\n{said}\n" for f in new for _, text in commits.get(f["id"], []) if (said := section(text, heading))]
    proposals = [f"{f['id']}: {m[1].strip()}" for f in new for _, text in commits.get(f["id"], [])
                 if (m := re.search(r"^- Rule proposals:(.*)$", section(text, "Handover"), re.M)) and m[1].strip(" .\"").lower() not in ("", "none")]
    lines = ["## What and why", "",
             f"{name}{'' if not missing else ', a part of it'}: {len(new)} features, built by unattended sessions. Each came into `{branch}` by itself, after CI had passed on its last commit and, for high risk, the acceptance-checker. "
             "**Nobody has read them yet: try the product, and merge when it does what you want.** What is wrong becomes `/feature fix: …`, which goes into the same branch and so into this pull request.", "",
             "Merge with **\"Create a merge commit\"**, not with a squash, so that each feature stays a commit of its own on `main` and can be taken back alone.", "",
             "## Evidence", "", "| Feature | Risk | Pull request |", "| --- | --- | --- |", *[f"| {f['id']} {f['title']} | {f['risk']} | {pulls(f['id'])} |" for f in new], "",
             "## Look here first", "", "Try these:", "", *[f"- [ ] {f['id']}: {f['user_story']}" for f in new], "", "What the sessions want you to judge:", "", *(collected("Look here first") or ["nothing"]), "",
             "## Handover", "", f"- Status: {'PARTIAL' if missing else 'DONE'}", f"- Remaining: {'; '.join(f['id'] + ' ' + f['title'] for f in missing) or 'nothing'}",
             f"- Rule proposals: {'none' if not proposals else ''}", *[f"  - {p}" for p in proposals]]
    text = "\n".join(lines) + "\n"
    if len(text) > BODY:
        text = text[:BODY].rsplit("\n", 1)[0] + "\n\nThe rest didn't fit. Each feature's own pull request has it.\n"
    return f"feat(platform): {name}{', a part' if missing else ''}, {len(new)} features", text


def deliver(branch: str) -> str:
    """Open the milestone's pull request into main. The link, or what was in the way."""
    if why := prepare(branch):  # main may have moved since the run began
        return why
    for p in open_pulls():
        if p["headRefName"] == branch:
            return p["url"]
    if sh("git", "diff", "--quiet", "origin/main", f"origin/{branch}").returncode == 0:
        return f"nothing is in {branch} yet that main doesn't have"
    title, text = delivery(branch)
    with tempfile.TemporaryDirectory() as folder:
        body = Path(folder) / "body.md"
        body.write_text(text, encoding="utf-8")
        r = sh("gh", "pr", "create", "--base", "main", "--head", branch, "--title", title, "--body-file", str(body))
    return (re.findall(r"https://\S+?/pull/\d+", r.stdout) or [f"GitHub did not open the pull request: {r.stderr.strip()[-300:]}"])[0]


def report(results: list[dict], notes: list[str], ended: str, branch: str = "", link: str = "") -> str:
    lines = [f"# Night run {dt.date.today().isoformat()}", "", f"Stopped because {ended}. Spent about ${sum(r['cost'] for r in results):.2f}.", ""]
    if branch:
        ours = [f for f in features_on(f"origin/{branch}") if f["milestone"] == branch.removeprefix(check.MILESTONES)]
        lines += [f"`{branch}` has {sum(f['passes'] for f in ours)} of its {len(ours)} features.", ""]
    if link:
        lines += ["## Try it, and merge", "", f"- {link}", ""]
    if results:
        lines += [f"| Work | Status |{' In the milestone |' if branch else ''} Pull request | Cost | Minutes | Refused actions |", f"| --- | --- |{' --- |' if branch else ''} --- | --- | --- | --- |"]
        for r in results:
            lines.append(f"| {r['feature']['id']} {r['feature']['title']} | {r['status']} |{(' yes |' if r['in'] else ' no |') if branch else ''} {r['pr'] or '-'} | ${r['cost']:.2f} | {r['minutes']:.0f} | {', '.join(sorted(set(r['refused']))) or '-'} |")
    fine = [r for r in results if (r["in"] if branch else r["status"] in FINISHED)]
    stuck = [r for r in results if r not in fine]
    if fine and not branch:
        lines += ["", "## Review and merge", "", *[f"- {r['pr']}{' (more parts follow)' if r['status'] == 'PARTIAL' else ''}" for r in fine]]
    if stuck:
        lines += ["", "## Needs a decision or a look"]
        for r in stuck:
            facts = re.findall(r"^\W*((?:Blocker|Evidence|Options|Needed from):.*)$", r["text"], re.M)
            lines += ["", f"### {r['feature']['id']}: {r['status']}", ""]
            if r["why"]:
                lines += [f"Not in the milestone: {r['why']}.", ""]
            lines += facts or [r["text"].strip()[-600:] or "no output"]
            if r["session"]:
                lines += ["", f"Look inside: `claude --resume {r['session']}`"]
            if r["left"]:
                lines += ["", f"Its unfinished copy of the code is in `{r['left']}`. The next run of the same work goes on there; to start afresh, remove it with `git worktree remove`."]
            if r["status"] == "OUT OF BUDGET":
                lines += ["", "Run it again with a higher `--budget`, or have `/backlog` cut it smaller."]
            elif branch:
                lines += ["", f"Write your answer into its pull request, then: `python3 tools/kit/night_run.py {r['feature']['id']}`"]
    if notes:
        lines += ["", "## Not started", "", *[f"- {n}" for n in notes]]
    return "\n".join(lines) + "\n"


# ---------------------------------------------------------------- the run

def options() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("features", nargs="*", metavar="F-NNN")
    p.add_argument("--stage", metavar="TEXT", help='run one stage once instead: "backlog", or "backlog" with a request')
    p.add_argument("--deliver", action="store_true", help="build nothing; open the milestone's pull request with what is finished")
    p.add_argument("--max", type=int, help="how many features to start")
    p.add_argument("--parallel", type=int, help="how many at once, never two in one module")
    p.add_argument("--budget", type=float, help="most dollars for one session")
    p.add_argument("--total", type=float, help="most dollars for the whole run")
    p.add_argument("--until", help="start nothing new after this local time, for example 07:00")
    p.add_argument("--model", help="another model for this run, to try it out; reviewers keep theirs")
    p.add_argument("--effort", choices=models.EFFORT, help="another effort for this run")
    p.add_argument("--dry-run", action="store_true")
    a = p.parse_args()
    if a.stage is not None and a.stage.strip().lstrip("/").split(" ")[0] not in ALONE:
        p.error(f"--stage takes {' or '.join(ALONE)}; the other stages need a person")
    if a.stage and (a.model or a.effort):
        p.error("--model and --effort are for features; a stage carries its own choice from .claude/models.toml")
    if a.model and not models.MODEL.fullmatch(a.model):
        p.error(f"--model takes {', '.join(models.FAMILIES)} or a full name such as claude-opus-5-6")
    return a


def main() -> int:
    for s in (sys.stdout, sys.stderr):
        if hasattr(s, "reconfigure"):
            s.reconfigure(encoding="utf-8", line_buffering=True)
    a = options()
    bad, a.branch, a.spent = preflight(features=not a.stage), "", []
    try:
        repo = check.Repo(str(ROOT))
        a.settings = models.load(repo.on(repo.main_ref(), models.FILE) or "")
        if a.stage:
            models.choice(a.settings, a.stage)
        night = a.settings["night"]
        a.max, a.parallel = a.max or max(night["features"], len(a.features)), a.parallel or night["parallel"]
        a.budget, a.total = a.budget or night["feature_budget"], a.total or night["total_budget"]
        if not a.stage and not bad:
            forget_merged()
            name = check.under_construction(repo)
            if not name:
                print("every feature of the backlog is on main")
                return 0
            a.branch = check.MILESTONES + name
            if not a.dry_run and (why := prepare(a.branch)):
                bad.append(why)
    except (models.Wrong, check.Broken) as e:
        bad.append(str(e))
    for b in bad:
        print(f"NOT SAFE TO START: {b}")
    if bad:
        return 1
    if a.deliver:
        print(deliver(a.branch) if not a.dry_run else f"would open a pull request from {a.branch} into main")
        return 0
    return go_on(a)


def go_on(a: argparse.Namespace) -> int:
    alone = [stage_job(a.stage)] if a.stage else []
    name = a.branch.removeprefix(check.MILESTONES)
    there = a.branch and not sh("git", "rev-parse", "--verify", "--quiet", f"origin/{a.branch}^{{commit}}").returncode
    ref = f"origin/{a.branch}" if there else "origin/main"
    waiting = feature_pulls(open_pulls()) if a.branch else {}
    notes, aside, started = [], set(), collections.Counter()
    hand_in = {}  # finished before this run, and not in yet: a run that broke off, or a session somebody started by hand
    for i, p in waiting.items():
        if i in a.features:
            continue
        if p["baseRefName"] == a.branch and not p["isDraft"]:
            hand_in[i] = p["url"]
        else:
            aside.add(i)
            notes.append(f"{i} waits for you: {p['url']}")

    def queue() -> list[dict]:
        """What can start now, whether or not a limit allows it."""
        if a.stage:
            return [j for j in alone if not started[j["id"]]]
        fits = [f for f in check.ready(features_on(ref)) if f["milestone"] == name and f["id"] not in aside and started[f["id"]] < SESSIONS]
        return [f for i in a.features for f in fits if f["id"] == i] if a.features else fits

    def full() -> bool:
        return sum(i not in hand_in for i in started) >= a.max

    def allowed() -> list[dict]:
        """A feature that has begun may be finished, and one that only has to be handed in is no start."""
        return [f for f in queue() if not full() or f["id"] in started or f["id"] in hand_in]

    if a.dry_run or not queue():
        print("\n".join(notes))
        if a.branch:
            print(f"features collect on {a.branch}{'' if there else ', which the first run makes from main'}")
        for f in queue()[: a.max + len(hand_in)]:
            print(f"would hand in {hand_in[f['id']]}" if f["id"] in hand_in else f"would run {f['id']} ({f['module']}, {f['risk']} risk): {' '.join(command(f, a))}")
        if a.branch and there and all(f["passes"] for f in features_on(ref) if f["milestone"] == name):
            print(f"{name} is finished" + ("" if a.dry_run else f" and waits for you: {deliver(a.branch)}"))
        elif not queue():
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

    def room(more: int) -> bool:
        """Whether the run's budget covers what is under way and `more` sessions beside it."""
        return sum(a.spent) + a.budget * (len(running) + more) <= a.total

    def stuck(r: dict) -> bool:
        return not (r["in"] if a.branch else r["status"] in FINISHED)

    with cf.ThreadPoolExecutor(max_workers=a.parallel) as pool:
        while True:
            if not ended:
                if any(r["error"] for r in results):
                    ended = "Claude Code reported an error"
                elif why := next((r["why"] for r in results if r["stop"]), ""):
                    ended = why
                elif len(results) >= IN_A_ROW and all(map(stuck, results[-IN_A_ROW:])):
                    ended = f"{IN_A_ROW} in a row did not get in"
                elif stop_at and dt.datetime.now() >= stop_at:
                    ended = f"it is past {a.until}"
            while not ended and len(running) < a.parallel and room(1):
                busy = {f["module"] for f in running.values()}
                free = next((f for f in allowed() if f["module"] not in busy), None)
                if not free:
                    break
                started[free["id"]] += 1
                link = hand_in.get(free["id"], "") if started[free["id"]] == 1 else ""
                print(f"{dt.datetime.now():%H:%M} {free['id']} {'is handed in' if link else 'starts'}: {free['title']}")
                running[pool.submit(build, free, a, out, room, link)] = free
            if not running:
                break
            try:
                finished = cf.wait(running, return_when=cf.FIRST_COMPLETED).done
            except KeyboardInterrupt:  # the sessions got it too; what they pushed stays, and the report says how far they came
                ended, finished = "you stopped it", ()
            for future in finished:
                f = running.pop(future)
                try:
                    r = future.result()
                except Exception as e:  # a fault of the runner itself: the report still has to say what the others did
                    r = NOTHING | {"feature": f, "text": f"The runner failed: {type(e).__name__}: {e}", "error": True, "status": "ERROR", "left": worktree_of(f)}
                results.append(r)
                if stuck(r):
                    aside.add(f["id"])
                where = "" if not a.branch else f", in {a.branch}" if r["in"] else ", set aside"
                print(f"{dt.datetime.now():%H:%M} {f['id']} {r['status']}{where} {r['pr']} ${r['cost']:.2f}")
    link, left = "", queue()
    if a.branch and all(f["passes"] for f in features_on(ref) if f["milestone"] == name):
        ended, link = f"every feature of {name} is in", deliver(a.branch)
    elif not ended:
        ended = ("the run's budget would not cover another feature" if left and not room(1) else "every chosen feature was tried" if a.features or a.stage
                 else f"{a.max} features were started" if left and full() else "nothing else can start before what is set aside is in")
    notes += [f"{f['id']} {f['title']}" for f in left]
    notes += [f"{i} was asked for but is not ready in {a.branch}" for i in a.features if not started[i]]
    text = report(results, notes, ended, a.branch, link)
    (out / "report.md").write_text(text, encoding="utf-8")
    print(f"\n{text}\nSaved in {out.relative_to(ROOT).as_posix()}/report.md")
    return 0


if __name__ == "__main__":
    sys.exit(main())
