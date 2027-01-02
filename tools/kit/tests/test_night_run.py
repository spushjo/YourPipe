"""The night runner against stand-ins for Claude Code and GitHub, with a real git repository between them.

The stand-in for a session does what /feature does: it branches from the milestone, commits, pushes and opens a pull
request. The one for GitHub merges for real, so what the runner calls finished can be looked up in git."""
import contextlib
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import unittest
from pathlib import Path
from unittest import mock

from test_models import MODELS
from test_tools import ADR, DECISIONS, DOC, QUIET, backlog, feature, git, once, write

import check  # test_tools puts tools/kit on the path
import night_run

KIT = Path(night_run.__file__).parent
M0 = "origin/milestone/M0"
LIST = "docs/backlog/feature_list.json"
RULES = json.loads((KIT.parents[1] / ".github/main-ruleset.json").read_text(encoding="utf-8"))["rules"]  # GitHub protects main as we ask it to
BUSY = threading.Lock()  # two sessions of the test never write to git at the same moment


def answer(out="", code=0, err=""):
    return subprocess.CompletedProcess([], code, out, err)


@once
def two(base: Path) -> None:
    for place in (["--bare", base / "origin.git"], [base / "repo"]):
        git(base, "init", "-q", "--template=", "-b", "main", *map(str, place))
    write(base / "repo", {"docs/discovery/decisions.md": DECISIONS.replace("| open |", "| decided |"), "docs/adr/0001-modules.md": ADR, "docs/spec/system/data.md": DOC,
                          ".claude/models.toml": MODELS.replace("[stages]", "[stages]\nbacklog = {}"), ".gitignore": "runs/\n.claude/worktrees/\n"})


class World(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        base = Path(self.tmp.name).resolve()
        self.root, self.origin = base / "repo", base / "origin.git"
        two(base)
        with open(self.root / ".git/config", "a", encoding="utf-8") as config:
            config.write(f'[user]\n\tname = t\n\temail = t@t\n[core]\n\tautocrlf = false\n{QUIET}[remote "origin"]\n\turl = {self.origin.as_posix()}\n\tfetch = +refs/heads/*:refs/remotes/origin/*\n')
        write(self.origin, {"objects/info/alternates": (self.root / ".git/objects").as_posix()})  # so that `publish` has nothing to send
        self.features = [feature("F-001"), feature("F-002"), feature("F-003", module="journal", risk="high"), feature("F-004", depends_on=["F-001"])]
        self.pulls, self.trees, self.calls, self.asked, self.order, self.log = {}, {}, [], [], [], threading.Lock()
        self.github = {"protected": False, "rules": RULES}
        self.says, self.writes, self.ci, self.verdicts, self.partly, self.beside, self.together = {}, {}, {}, {}, [], {}, None
        self.version, self.doctor = "2.1.358 (Claude Code)", "2 warnings found"
        self.real = night_run.sh

    def tearDown(self):
        self.tmp.cleanup()

    # ---- the stand-ins

    def sh(self, *cmd, **kw):
        if cmd[0] == "git":
            return self.real(*cmd, **kw)
        return (self.claude if cmd[0] == "claude" else self.gh)(list(cmd[1:]), kw.get("env") or {})

    def claude(self, a, env):
        if a in (["--version"], ["doctor"]):
            return answer(self.version if a == ["--version"] else self.doctor)
        work = a[a.index("-p") + 1].split()[-1]
        with self.log:
            self.calls.append({"id": work, "args": a, "env": env})
            self.order.append(f"{work} starts")
        if met := self.beside.get(work):
            self.assertTrue(met.wait(20), f"{work} waited in vain")
        for event in [e for i, e in self.beside.items() if i != work]:
            event.set()
        found = self.says.get(work)
        said = found.pop(0) if isinstance(found, list) and found else found if isinstance(found, dict) else None
        if said is None:
            with BUSY:
                said = {"result": self.session(work)}
            if self.together and self.ids().count(work) == 1:
                self.together.wait(20)  # both are finished before the first goes in
        with self.log:
            self.order.append(f"{work} ends")
        return answer(json.dumps({"total_cost_usd": 4, "session_id": "s-" + work, "modelUsage": {"claude-opus-5-6": {"costUSD": 3.5}, "claude-haiku-5-5": {"costUSD": 0.5}}} | said))

    def session(self, work):
        """What /feature leaves behind: commits on a branch, a pull request, and the checker's verdict."""
        if not work.startswith("F-"):
            return "https://github.com/o/r/pull/99\nStatus: DONE"
        number, branch, copy = int(work[2:]), f"feat/{work}-x", self.root / ".claude/worktrees" / work.lower()
        into = check.start_point(check.Repo(str(self.root)))
        start = f"origin/{branch}" if number in self.pulls and work not in self.partly else into
        if not copy.exists():
            git(self.root, "worktree", "add", "-q", "--lock", "-B", branch, str(copy), start)
        if start != into:
            git(copy, "merge", "-q", "-X", "ours", "-m", "up to date", into)
        part = work in self.partly
        if part:
            self.partly.remove(work)
        text = json.loads((copy / LIST).read_text(encoding="utf-8"))
        next(f for f in text["features"] if f["id"] == work)["passes"] = not part
        write(copy, {LIST: json.dumps(text, indent=2), **self.writes.get(work, {f"backend/{work}{'-part' if part else ''}.txt": "built\n"})})
        git(copy, "add", "-A")
        git(copy, "commit", "-q", "--allow-empty", "-m", "work")
        head = git(copy, "rev-parse", "HEAD").strip()
        self.publish(branch, head)
        if verdict := self.verdicts.get(work, "PASS"):
            write(self.root, {f".git/kit-verdicts/feat__{work}-x.json": json.dumps({"verdict": verdict, "commit": head})})
        pull = self.pulls.setdefault(number, {"heads": []})
        pull |= {"title": f"feat(metering): do {work} ({work}{', part 1' if part else ''})", "headRefName": branch, "baseRefName": into.removeprefix("origin/"), "state": "OPEN", "isDraft": False,
                 "body": f"## What and why\nx\n\n## Look here first\n<!-- a hint -->\nI chose blue for {work}.\n\n## Handover\n- Status: DONE\n- Rule proposals: {'none' if number != 1 else 'name the unit'}\n"}
        return f"https://github.com/o/r/pull/{number}\nStatus: {'PARTIAL' if part else 'DONE'}"

    def publish(self, branch, commit):
        """What a push leaves on GitHub. The runner has to fetch before it knows."""
        git(self.origin, "update-ref", f"refs/heads/{branch}", commit)

    def merged(self, base, head):
        """The files of both together, or None when they conflict."""
        if (base, head) not in self.trees:
            r = subprocess.run(["git", "-C", str(self.root), "merge-tree", "--write-tree", base, head], capture_output=True, text=True)
            self.trees[base, head] = r.stdout.split()[0] if r.returncode == 0 else None
        return self.trees[base, head]

    def tip(self, branch):
        return git(self.origin, "rev-parse", f"refs/heads/{branch}").strip()

    def seen(self, number):
        pull = self.pulls[number]
        head = self.tip(pull["headRefName"])
        if head not in pull["heads"]:
            pull["heads"].append(head)
        results = self.ci.get(number, ["SUCCESS"])
        result = results[min(len(pull["heads"]), len(results)) - 1]
        fits = self.merged(self.tip(pull["baseRefName"]), head)
        job = {"__typename": "CheckRun", "name": "verify", "status": "COMPLETED", "conclusion": result, "detailsUrl": "https://github.com/o/r/actions/runs/5/job/6"}
        return {k: v for k, v in pull.items() if k != "heads"} | {"url": f"https://github.com/o/r/pull/{number}", "number": number, "headRefOid": head, "mergeable": "MERGEABLE" if fits else "CONFLICTING", "statusCheckRollup": [job]}

    def gh(self, a, env=None):
        with self.log:
            self.asked.append(a)
        number = int(a[2].rsplit("/", 1)[-1]) if a[0] == "pr" and len(a) > 2 and "/pull/" in a[2] else 0
        if a[0] == "api" and "/rules/" in a[1]:
            return answer(json.dumps(self.github.get("rules", [])))
        if a[0] == "api" and "annotations" in a[1]:
            return answer(json.dumps([{"message": self.github.get("note", "exit code 2")}]))
        if a[0] == "api":
            on = self.github["protected"]
            return answer(json.dumps({"protected": on, "protection": {"required_status_checks": {"contexts": self.github.get("required", ["verify"]) if on else []}}}))
        if a[0] == "repo":
            return answer(json.dumps({"visibility": "PRIVATE"}))
        if a[:2] == ["pr", "list"]:
            return answer(json.dumps([self.seen(n) for n, p in self.pulls.items() if p["state"] == "OPEN"]))
        if a[:2] == ["pr", "view"]:
            return answer(json.dumps(self.seen(number)))
        if a[:2] == ["pr", "create"]:
            self.pulls[500] = {"heads": [], "title": a[a.index("--title") + 1], "headRefName": a[a.index("--head") + 1], "baseRefName": a[a.index("--base") + 1], "state": "OPEN", "isDraft": False,
                               "body": Path(a[a.index("--body-file") + 1]).read_text(encoding="utf-8")}
            return answer("https://github.com/o/r/pull/500\n")
        if a[:2] in (["pr", "update-branch"], ["pr", "merge"]):
            now = self.seen(number)
            base, head = self.tip(now["baseRefName"]), now["headRefOid"]
            tree = self.merged(base, head)
            if not tree:
                return answer(code=1, err="Cannot update PR branch due to conflicts")
            if a[1] == "update-branch":
                self.publish(now["headRefName"], git(self.root, "commit-tree", tree, "-p", head, "-p", base, "-m", "update").strip())
                return answer()
            self.assertEqual(a[a.index("--match-head-commit") + 1], head)
            self.assertIn("--squash", a)
            text = f"{a[a.index('--subject') + 1]}\n\n{Path(a[a.index('--body-file') + 1]).read_text(encoding='utf-8')}"
            self.publish(now["baseRefName"], git(self.root, "commit-tree", tree, "-p", base, "-m", text).strip())
            self.pulls[number]["state"] = "MERGED"
            return answer()
        return answer()  # gh auth status

    # ---- a night, and what is left of it

    def commit(self):
        git(self.root, "add", "-A")
        git(self.root, "commit", "-q", "--allow-empty", "-m", "x")
        return git(self.root, "rev-parse", "HEAD").strip()

    def night(self, *args, code=0):
        if self.features is not None:
            write(self.root, {LIST: backlog(*self.features)})
        self.publish("main", self.commit())
        self.features = None  # from here on git has them
        return self.again(*args, code=code)

    def begun(self, done, files=None):
        """M0 as an earlier run left it, with one feature in it."""
        write(self.root, {LIST: backlog(*self.features)})
        main = self.commit()
        write(self.root, {LIST: backlog(*[f | {"passes": f["id"] == done} for f in self.features])} | (files or {}))
        self.publish("milestone/M0", self.commit())
        self.publish("main", main)
        git(self.root, "reset", "-q", "--hard", main)
        git(self.root, "fetch", "-q", "origin")
        self.features = None

    def again(self, *args, code=0):
        shutil.rmtree(self.root / "runs", ignore_errors=True)
        self.calls, self.asked, self.order, out = [], [], [], io.StringIO()
        hidden = {k: v for k, v in os.environ.items() if k not in ("KIT_UNATTENDED", "GITHUB_HEAD_REF", "GITHUB_BASE_REF")}
        with mock.patch.dict(os.environ, hidden, clear=True), mock.patch.multiple(night_run, sh=self.sh, ROOT=self.root, POLL=0), \
                mock.patch.object(check, "gh", lambda repo, *a: json.loads(self.gh(list(a)).stdout)), mock.patch.object(sys, "argv", ["night_run.py", *args]), contextlib.redirect_stdout(out):
            got = night_run.main()
        self.out = out.getvalue()
        self.assertEqual(got, code, self.out)
        found = list(self.root.glob("runs/*/report.md"))
        self.report = found[0].read_text(encoding="utf-8") if found else ""
        return self.out

    def ids(self):
        return [c["id"] for c in self.calls]

    def done(self, ref=M0):
        return [f["id"] for f in json.loads(git(self.root, "show", f"{ref}:{LIST}"))["features"] if f["passes"]]

    def flag(self, name):
        args = self.calls[0]["args"]
        return args[args.index(name) + 1] if name in args else None


class Milestone(World):
    def test_a_milestone_is_built_to_its_end_and_handed_over(self):
        """What a finished feature makes ready follows in the same run, and main stays what it was."""
        self.night("--max", "9", "--total", "99")
        self.assertEqual(sorted(self.ids()), ["F-001", "F-002", "F-003", "F-004"])
        self.assertLess(self.order.index("F-001 ends"), self.order.index("F-004 starts"))
        self.assertEqual(self.done(), ["F-001", "F-002", "F-003", "F-004"])
        self.assertEqual(self.done("origin/main"), [])
        self.assertEqual(git(self.root, "show", f"{M0}:backend/F-004.txt"), "built\n")
        self.assertIn("every feature of M0 is in", self.report)
        self.assertIn("https://github.com/o/r/pull/500", self.report)
        pull = self.pulls[500]
        self.assertEqual((pull["baseRefName"], pull["headRefName"], pull["title"]), ("main", "milestone/M0", "feat(platform): M0, 4 features"))
        for words in ("| F-003 Feature F-003 | high | #3 |", "- [ ] F-001: As an operator", "I chose blue for F-002.", "F-001: name the unit", "- Status: DONE", "Create a merge commit"):
            self.assertIn(words, pull["body"])
        self.assertNotIn("a hint", pull["body"])
        self.assertFalse(list((self.root / ".claude/worktrees").glob("*")), "nothing is left of a feature that is in")

        merges = [a for a in self.asked if a[:2] == ["pr", "merge"]]
        self.assertEqual(len(merges), 4)
        self.assertFalse([a for a in merges if a[2].endswith("/500")], "only a person merges into main")
        self.assertIn("M0 is finished and waits for you: https://github.com/o/r/pull/500", self.again())
        self.assertEqual(self.ids(), [])

    def test_each_session_gets_its_settings(self):
        self.night("F-003")
        self.assertEqual([self.calls[0]["env"][k] for k in ("KIT_UNATTENDED", "CLAUDE_CODE_DISABLE_BACKGROUND_TASKS", "CLAUDE_CODE_DISABLE_AUTO_MEMORY")], ["1", "1", "1"])
        for name, value in {"--effort": "high", "--permission-prompts": "none", "--permission-mode": "auto", "--max-budget-usd": "10", "--worktree": "f-003", "--model": "opus", "--fallback-model": "sonnet"}.items():
            self.assertEqual(self.flag(name), value)

    def test_a_question_is_set_aside_and_the_rest_goes_on(self):
        self.says["F-001"] = {"result": "Blocker: no rule for a replaced meter\nEvidence: periods.md\nOptions: A / B; recommended: A\nNeeded from: owner\n\nStatus: BLOCKED",
                              "session_id": "abc", "permission_denials": [{"tool_name": "Bash"}]}
        self.night("--max", "9", "--total", "99")
        self.assertEqual(sorted(self.ids()), ["F-001", "F-002", "F-003"], "F-004 needs F-001")
        self.assertEqual(self.done(), ["F-002", "F-003"])
        self.assertIn("nothing else can start before what is set aside is in", self.report)
        for words in ("Blocker: no rule for a replaced meter", "claude --resume abc", "| Bash |", "python3 tools/kit/night_run.py F-001", "`milestone/M0` has 2 of its 4 features"):
            self.assertIn(words, self.report)
        self.assertNotIn(500, self.pulls)

    def test_an_answered_question_starts_again_by_name(self):
        self.begun("F-001")
        self.session("F-002")
        self.pulls[2]["isDraft"] = True
        self.assertIn("F-002 waits for you: https://github.com/o/r/pull/2", self.again("--dry-run"))
        self.again("F-002")
        self.assertEqual(self.ids(), ["F-002"])
        self.assertEqual(self.done(), ["F-001", "F-002"])

    def test_a_part_is_merged_and_the_rest_follows(self):
        self.partly = ["F-001"]
        self.night("F-001")
        self.assertEqual(self.ids(), ["F-001", "F-001"])
        self.assertEqual(self.done(), ["F-001"])
        self.assertEqual(len(git(self.root, "ls-tree", "--name-only", M0, "backend/").split()), 2)

    def test_what_was_finished_before_is_handed_in_without_a_session(self):
        self.begun("F-002")
        self.session("F-001")
        self.again("--max", "1", "--total", "99")
        self.assertNotIn("F-001", self.ids())
        self.assertIn("F-001", self.done())
        self.assertEqual(len(self.ids()), 1, "handing in is no start")

    def test_main_comes_into_the_milestone_first(self):
        self.begun("F-001")
        write(self.root, {"docs/spec/system/new.md": DOC})
        self.night("F-002")
        self.assertEqual(git(self.root, "show", f"{M0}:docs/spec/system/new.md"), DOC)
        self.assertEqual(self.done(), ["F-001", "F-002"])

    def test_a_conflict_with_main_is_named_and_starts_nothing(self):
        self.begun("F-001", {"docs/spec/system/data.md": "from the milestone\n"})
        write(self.root, {"docs/spec/system/data.md": "from main\n"})
        self.assertIn("changed the same lines in docs/spec/system/data.md", self.night("F-002", code=1))
        self.assertEqual(self.ids(), [])

    def test_a_part_of_a_milestone_can_be_handed_over(self):
        self.begun("F-001")
        self.assertIn("/pull/500", self.again("--deliver"))
        self.assertEqual(self.ids(), [])
        self.assertIn("a part", self.pulls[500]["title"])
        self.assertIn("- Status: PARTIAL", self.pulls[500]["body"])
        self.assertIn("F-003 Feature F-003", self.pulls[500]["body"])


class Landing(World):
    """Nothing goes into the milestone on a session's word."""

    def refused(self, words, *args, tries=1):
        self.night(*(args or ("F-001",)))
        self.assertEqual(len(self.calls), tries)
        self.assertEqual(self.done(), [])
        self.assertIn(words, self.report)
        self.assertFalse([a for a in self.asked if a[:2] == ["pr", "merge"]])

    def test_a_red_ci_gets_one_more_session(self):
        self.ci[1] = ["FAILURE", "SUCCESS"]
        self.night("F-001")
        self.assertEqual(self.ids(), ["F-001", "F-001"])
        self.assertEqual(self.done(), ["F-001"])
        self.assertIn("$8.00", self.report)

    def test_a_ci_that_stays_red_keeps_it_out(self):
        self.ci[1] = ["FAILURE"]
        self.refused("CI failed in verify", tries=2)

    def test_high_risk_needs_the_checkers_pass(self):
        self.verdicts["F-003"] = None
        self.refused("left no verdict", "F-003")
        pull = self.seen(3)
        for verdict, commit, words in (("FAIL", pull["headRefOid"], "last verdict is FAIL"), ("PASS", self.tip("main")[::-1], "isn't part of this pull request"), ("PASS", pull["headRefOid"], None)):
            with self.subTest(words), mock.patch.multiple(night_run, sh=self.sh, ROOT=self.root):
                write(self.root, {".git/kit-verdicts/feat__F-003-x.json": json.dumps({"verdict": verdict, "commit": commit})})
                why = night_run.unchecked({"risk": "high"}, pull)
                self.assertIn(words, why) if words else self.assertIsNone(why)

    def test_a_pull_request_into_main_is_left_to_the_owner(self):
        session = self.session
        def astray(work):
            said = session(work)
            self.pulls[1]["baseRefName"] = "main"
            return said
        self.session = astray
        self.refused("goes into main, not into milestone/M0")
        self.assertEqual(self.done("origin/main"), [])

    def test_ci_that_github_does_not_start_ends_the_run(self):
        self.ci = {n: ["FAILURE"] for n in range(1, 5)}
        self.github["note"] = "The job was not started because recent account payments have failed."
        self.refused("GitHub did not start CI", "--max", "4")

    def test_two_that_touch_the_same_lines_end_up_both_in(self):
        """The second is out of date when it is finished. GitHub can't merge it, so a session does."""
        self.features = [feature("F-001"), feature("F-002", module="journal")]
        self.writes = {"F-001": {"backend/same.txt": "one\n"}, "F-002": {"backend/same.txt": "two\n"}}
        self.together = threading.Barrier(2)
        self.night("--max", "2", "--parallel", "2", "--total", "99")
        self.assertEqual(self.done(), ["F-001", "F-002"])
        self.assertEqual(len(self.ids()), 3)

    def test_two_that_fit_are_brought_up_to_date_without_a_session(self):
        self.features = [feature("F-001"), feature("F-002", module="journal")]
        self.together = threading.Barrier(2)
        self.night("--max", "2", "--parallel", "2", "--total", "99")
        self.assertEqual(len(self.ids()), 2)
        self.assertEqual(self.done(), ["F-001", "F-002"])
        self.assertEqual(len([a for a in self.asked if a[:2] == ["pr", "update-branch"]]), 1)


class Limits(World):
    def test_unsafe_conditions_start_nothing(self):
        for change, words in (({"protected": False}, "not protected"), ({"protected": True, "required": []}, "does not require the check")):
            with self.subTest(words):
                self.github = change
                self.assertIn(words, self.night(code=1))
        self.github = {"protected": False, "rules": RULES}
        self.doctor = "Invalid settings\n- x"
        self.assertIn("invalid settings", self.again(code=1))
        self.version = "2.1.100"
        self.assertIn("older than", self.again(code=1))
        self.assertEqual(self.calls, [])
        self.assertEqual(git(self.origin, "branch", "--list", "milestone/*"), "")

    def test_a_closed_gate_starts_no_feature(self):
        write(self.root, {"docs/discovery/decisions.md": DECISIONS})
        self.assertIn("open decision D-02", self.night("--max", "1", code=1))
        self.assertEqual(self.calls, [])
        self.again("--stage", "backlog")
        self.assertEqual(len(self.calls), 1, "a stage checks its own gate when it starts")

    def test_three_in_a_row_stop_the_run(self):
        self.features = [feature(f"F-00{i}") for i in range(1, 7)]
        self.says = {f"F-00{i}": {"result": "Blocker: x\n\nStatus: BLOCKED"} for i in (1, 3, 4, 5)}
        self.night("--max", "9", "--total", "99")
        self.assertEqual(self.ids(), ["F-001", "F-002", "F-003", "F-004", "F-005"])
        self.assertIn("3 in a row did not get in", self.report)

    def test_an_error_stops_the_run(self):
        for said in ({"is_error": True, "result": "usage limit reached"}, {"subtype": "error_during_execution", "is_error": False, "errors": ["connection lost"]}):
            with self.subTest(said):
                self.says["F-001"] = said
                (self.night if self.features is not None else self.again)("--max", "3")
                self.assertEqual(self.ids(), ["F-001"])
                self.assertIn(said.get("result") or "connection lost", self.report)

    def test_one_feature_over_its_budget_does_not_end_the_run(self):
        self.says["F-001"] = {"subtype": "error_max_budget_usd", "is_error": True, "errors": ["Reached maximum budget ($10)"], "total_cost_usd": 10}
        self.night("--max", "2", "--total", "100")
        self.assertEqual(self.ids(), ["F-001", "F-002"])
        for words in ("| OUT OF BUDGET |", "higher `--budget`", "Reached maximum budget"):
            self.assertIn(words, self.report)

    def test_the_budget_of_the_run_holds(self):
        self.features = [feature(f"F-00{i}") for i in range(1, 6)]
        self.ci[2] = ["FAILURE"]
        self.night("--max", "5", "--budget", "5", "--total", "10")
        self.assertEqual(self.ids(), ["F-001", "F-002"])  # 4 + 4 are spent, and another 5, also for a repair, would pass 10
        self.assertIn("would not cover another feature", self.report)

    def test_sessions_side_by_side_never_share_a_module(self):
        self.features = [feature("F-001"), feature("F-002"), feature("F-003", module="journal")]
        self.beside = {"F-001": threading.Event()}  # F-001 can only end once F-003 has started beside it
        self.night("--max", "3", "--parallel", "2", "--total", "100")
        self.assertLess(self.order.index("F-003 starts"), self.order.index("F-001 ends"), self.order)
        self.assertLess(self.order.index("F-001 ends"), self.order.index("F-002 starts"), self.order)

    def test_stopping_by_hand_starts_nothing_new_and_leaves_a_report(self):
        wait, pressed = night_run.cf.wait, []
        def ctrl_c(*a, **kw):
            if not pressed:
                pressed.append(1)
                raise KeyboardInterrupt
            return wait(*a, **kw)
        with mock.patch.object(night_run.cf, "wait", ctrl_c):
            self.night("--max", "3")
        self.assertEqual(self.ids(), ["F-001"])
        self.assertIn("you stopped it", self.report)

    def test_a_fault_of_the_runner_still_leaves_a_report(self):
        with mock.patch.object(night_run, "land", side_effect=OSError("disk full")):
            self.night("--max", "2")
        self.assertEqual(self.ids(), ["F-001"])
        self.assertIn("The runner failed: OSError: disk full", self.report)

    def test_another_stage_runs_before_there_is_a_backlog(self):
        """Its status may stand in an earlier answer, when something in the background ended later."""
        self.features = []
        self.says["M1"] = {"earlier_results": ["https://github.com/o/r/pull/99\nStatus: DONE"], "result": "The reviewer finished too."}
        self.night("--stage", "backlog M1")
        self.assertEqual((self.flag("-p"), self.flag("--worktree")), ("/backlog M1", "backlog-m1"))
        self.assertIn("| DONE | https://github.com/o/r/pull/99 |", self.report)

    def test_a_stage_that_needs_a_person_is_refused(self):
        for stage in ("discover", "spec", "/screens round 1", "architect", "retro"):
            with self.subTest(stage), mock.patch.object(sys, "argv", ["night_run.py", "--stage", stage]), contextlib.redirect_stderr(io.StringIO()) as err, self.assertRaises(SystemExit):
                night_run.main()
            self.assertIn("need a person", err.getvalue())

    def test_the_settings_on_main_decide(self):
        self.features = [feature(f"F-00{i}") for i in range(1, 5)]
        self.night()  # MODELS: two features a night
        self.assertEqual(self.ids(), ["F-001", "F-002"])
        self.assertIn("2 features were started", self.report)
        self.assertEqual((self.flag("--model"), self.flag("--effort"), self.flag("--fallback-model")), ("sonnet", "medium", None))  # sonnet is the fallback, so there is none for sonnet itself
        log = [json.loads(x) for x in (self.root / "runs/usage.jsonl").read_text(encoding="utf-8").splitlines()]
        self.assertEqual([(x["id"], x["work"], x["model"], x["cost"], x["models"]["claude-haiku-5-5"]) for x in log],
                         [("F-001", "feature, normal risk", "sonnet", 4, 0.5), ("F-002", "feature, normal risk", "sonnet", 4, 0.5)])

    def test_wrong_settings_start_nothing(self):
        write(self.root, {".claude/models.toml": MODELS})
        self.assertIn("'backlog' is not a stage", self.night("--stage", "backlog", code=1))
        write(self.root, {".claude/models.toml": MODELS.replace('"sonnet"', '"sonet"')})
        self.assertIn("'sonet' is neither", self.night(code=1))
        self.assertEqual(self.calls, [])

    def test_a_dry_run_changes_nothing(self):
        out = self.night("--dry-run", "--max", "2", "--model", "claude-opus-5-6", "--effort", "xhigh")
        self.assertIn("--model claude-opus-5-6 --effort xhigh", out, "another model for this run")
        self.assertEqual(re.findall(r"would run (F-\d{3})", out), ["F-001", "F-002"])
        self.assertEqual(self.calls, [])
        self.assertEqual(git(self.origin, "branch", "--list", "milestone/*"), "")


if __name__ == "__main__":
    unittest.main()
