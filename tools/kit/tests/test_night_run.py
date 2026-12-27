"""The night runner against stand-ins for claude and gh, in a copy of the kit. No model is called."""
import json
import os
import shutil
import stat
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from test_models import MODELS
from test_tools import ADR, DECISIONS, DOC, ROOT, backlog, feature, git, write

CLAUDE = r"""#!/usr/bin/env python3
import json, os, sys, time
a = sys.argv[1:]
plan = json.load(open(os.environ["FAKE_PLAN"]))
if a == ["--version"]:
    print(plan.get("version", "2.1.358 (Claude Code)"))
elif a == ["doctor"]:
    print("Invalid settings\n- x" if plan.get("bad_settings") else "2 warnings found")
else:
    fid = a[a.index("-p") + 1].split()[-1]
    def note(**facts):
        with open(os.environ["FAKE_LOG"], "a") as log:
            log.write(json.dumps({"id": fid} | facts) + "\n")
    note(args=a, unattended=os.environ.get("KIT_UNATTENDED"), foreground=os.environ.get("CLAUDE_CODE_DISABLE_BACKGROUND_TASKS"), no_own_memory=os.environ.get("CLAUDE_CODE_DISABLE_AUTO_MEMORY"))
    met, give_up = plan.get("waits_for", {}).get(fid), time.time() + 60
    while met and f'"id": "{met}"' not in open(os.environ["FAKE_LOG"]).read() and time.time() < give_up:
        time.sleep(0.05)
    if plan.get("worktrees"):
        name = a[a.index("--worktree") + 1]
        os.system(f"git worktree add -q .claude/worktrees/{name} -b worktree-{name} 2>/dev/null")
    note(ended=True)
    print(json.dumps(plan["runs"].get(fid, {"result": f"https://github.com/o/r/pull/{int(fid[2:]) if fid[2:].isdigit() else 99}\nStatus: DONE", "total_cost_usd": 4, "modelUsage": {"claude-opus-5-6": {"costUSD": 3.5}, "claude-haiku-5-5": {"costUSD": 0.5}}, "session_id": "s-" + fid})))
"""
GH = r"""#!/usr/bin/env python3
import json, os, sys
plan = json.load(open(os.environ["FAKE_PLAN"]))
if sys.argv[1] == "api" and "/rules/" in sys.argv[2]:
    print(json.dumps(plan.get("rules", [])))
elif sys.argv[1] == "api":
    on = plan.get("protected", True)
    print(json.dumps({"protected": on, "protection": {"required_status_checks": {"contexts": plan.get("required", ["verify"]) if on else []}}}))
elif sys.argv[1] == "repo":
    print(json.dumps({"visibility": "PRIVATE"}))
elif sys.argv[1] == "pr":
    print(json.dumps(plan.get("pulls", [])))
"""


@unittest.skipIf(os.name == "nt", "the stand-ins are POSIX scripts")
class NightRun(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        base = Path(self.tmp.name).resolve()
        self.root, self.bin = base / "repo", base / "bin"
        shutil.copytree(ROOT / "tools/kit", self.root / "tools/kit", ignore=shutil.ignore_patterns("tests", "__pycache__"))
        for name, text in (("claude", CLAUDE), ("gh", GH)):
            write(self.bin, {name: text})
            (self.bin / name).chmod((self.bin / name).stat().st_mode | stat.S_IXUSR)
        git(self.root.parent, "init", "-q", "-b", "main", str(self.root))
        write(self.root, {"docs/discovery/decisions.md": DECISIONS.replace("| open |", "| decided |"), "docs/adr/0001-modules.md": ADR,
                          "docs/spec/system/data.md": DOC, ".claude/models.toml": MODELS.replace("[stages]", "[stages]\nbacklog = {}"), ".gitignore": "runs/\n__pycache__/\n"})
        self.features = [feature("F-001"), feature("F-002"), feature("F-003", module="journal", risk="high"), feature("F-004", depends_on=["F-001"])]
        self.plan = {"runs": {}}

    def tearDown(self):
        self.tmp.cleanup()

    def night(self, *args):
        write(self.root, {"docs/backlog/feature_list.json": backlog(*self.features)})
        git(self.root, "add", "-A")
        git(self.root, "commit", "-q", "--allow-empty", "-m", "x")
        write(self.bin, {"plan.json": json.dumps(self.plan)})
        env = os.environ | {"PATH": f"{self.bin}{os.pathsep}{os.environ['PATH']}", "FAKE_PLAN": str(self.bin / "plan.json"), "FAKE_LOG": str(self.bin / "log")}
        env.pop("KIT_UNATTENDED", None)
        r = subprocess.run([sys.executable, str(self.root / "tools/kit/night_run.py"), *args], env=env, capture_output=True, text=True, encoding="utf-8")
        log = self.bin / "log"
        self.log = [json.loads(x) for x in log.read_text().splitlines()] if log.exists() else []
        self.calls = [x for x in self.log if "args" in x]
        reports = list(self.root.glob("runs/*/report.md"))
        self.report = reports[0].read_text(encoding="utf-8") if reports else ""
        self.assertEqual(r.stderr, "")
        return r

    def ids(self):
        return [c["id"] for c in self.calls]

    def test_unsafe_conditions_start_nothing(self):
        for change, words in (({"protected": False}, "not protected"), ({"required": []}, "does not require the check"), ({"bad_settings": True}, "invalid settings"), ({"version": "2.1.100"}, "older than")):
            with self.subTest(words):
                self.plan = {"runs": {}} | change
                r = self.night("--max", "3")
                self.assertEqual(r.returncode, 1)
                self.assertIn(words, r.stdout)
                self.assertEqual(self.calls, [])

    def test_a_closed_gate_starts_no_feature(self):
        write(self.root, {"docs/discovery/decisions.md": DECISIONS})
        r = self.night("--max", "1")
        self.assertEqual(r.returncode, 1, r.stdout)
        self.assertIn("open decision D-02", r.stdout)
        self.assertEqual(self.calls, [])
        self.assertEqual(self.night("--stage", "backlog").returncode, 0, "a stage checks its own gate when it starts")
        self.assertEqual(len(self.calls), 1)

    def test_a_ruleset_counts_as_protection(self):
        self.plan |= {"protected": False, "rules": json.loads((ROOT / ".github/main-ruleset.json").read_text(encoding="utf-8"))["rules"]}
        self.night("--max", "1")
        self.assertEqual(self.ids(), ["F-001"])

    def test_only_ready_features_without_a_pull_request(self):
        self.plan["pulls"] = [{"title": "feat(metering): x (F-001)", "headRefName": "feat/F-001-x", "url": "https://github.com/o/r/pull/1"}]
        self.night("--max", "9")
        self.assertEqual(self.ids(), ["F-002", "F-003"])
        self.assertIn("F-001 waits for you", self.report)
        call = next(c for c in self.calls if c["id"] == "F-003")
        self.assertEqual((call["unattended"], call["foreground"], call["no_own_memory"]), ("1", "1", "1"))
        for flag, value in (("--effort", "high"), ("--permission-prompts", "none"), ("--permission-mode", "auto"), ("--max-budget-usd", "10"), ("--worktree", "f-003"), ("--model", "opus"), ("--fallback-model", "sonnet")):
            self.assertEqual(call["args"][call["args"].index(flag) + 1], value)

    def test_blocker_reaches_the_morning_report(self):
        self.plan["runs"]["F-001"] = {"result": "Blocker: no rule for a replaced meter\nEvidence: periods.md\nOptions: A / B; recommended: A\nNeeded from: owner\n\nStatus: BLOCKED",
                                      "session_id": "abc", "permission_denials": [{"tool_name": "Bash"}]}
        self.night("--max", "1")
        self.assertIn("Blocker: no rule for a replaced meter", self.report)
        self.assertIn("claude --resume abc", self.report)
        self.assertIn("| Bash |", self.report)

    def test_status_in_an_earlier_answer_counts(self):
        self.plan["runs"]["F-001"] = {"earlier_results": ["https://github.com/o/r/pull/5\nStatus: DONE"], "result": "The reviewer finished too."}
        self.night("--max", "1")
        self.assertIn("| DONE | https://github.com/o/r/pull/5 |", self.report)

    def test_two_failures_stop_the_night(self):
        blocked = {"result": "Blocker: x\n\nStatus: BLOCKED"}
        self.features = [feature(f"F-00{i}") for i in range(1, 6)]
        self.plan["runs"] = {"F-001": blocked, "F-002": blocked}
        self.night("--max", "5")
        self.assertEqual(self.ids(), ["F-001", "F-002"])
        self.assertIn("two features in a row did not finish", self.report)

    def test_an_error_stops_the_night(self):
        self.plan["runs"]["F-001"] = {"is_error": True, "result": "usage limit reached"}
        self.night("--max", "3")
        self.assertEqual(self.ids(), ["F-001"])
        self.assertIn("usage limit reached", self.report)

    def test_one_feature_over_its_budget_does_not_end_the_night(self):
        over = {"subtype": "error_max_budget_usd", "is_error": True, "errors": ["Reached maximum budget ($10)"], "total_cost_usd": 10, "session_id": "s"}
        self.features = [feature(f"F-00{i}") for i in range(1, 6)]
        self.plan["runs"] = {"F-001": over, "F-003": over, "F-004": over}
        self.night("--max", "5", "--total", "100")
        self.assertEqual(self.ids(), ["F-001", "F-002", "F-003", "F-004"])  # one is an accident, two in a row are a pattern
        self.assertIn("| OUT OF BUDGET |", self.report)
        self.assertIn("higher `--budget`", self.report)
        self.assertIn("Reached maximum budget", self.report)

    def test_an_error_without_a_result_stops_the_night(self):
        self.plan["runs"]["F-001"] = {"subtype": "error_during_execution", "is_error": False, "errors": ["connection lost"]}
        self.night("--max", "3")
        self.assertEqual(self.ids(), ["F-001"])
        self.assertIn("connection lost", self.report)

    def test_the_total_budget_holds(self):
        self.features = [feature(f"F-00{i}") for i in range(1, 6)]
        self.night("--max", "5", "--budget", "5", "--total", "10")
        self.assertEqual(len(self.calls), 2)  # 4 + 4 are spent, and another 5 would pass 10
        self.assertIn("would not cover another feature", self.report)

    def test_parallel_runs_never_share_a_module(self):
        self.features = [feature("F-001"), feature("F-002"), feature("F-003", module="journal")]
        self.plan["waits_for"] = {"F-001": "F-003"}  # F-001 can only end once F-003 has started beside it
        self.night("--max", "3", "--parallel", "2", "--total", "100")
        order = [f"{x['id']} {'ends' if 'ended' in x else 'starts'}" for x in self.log]
        self.assertLess(order.index("F-003 starts"), order.index("F-001 ends"), order)
        self.assertLess(order.index("F-001 ends"), order.index("F-002 starts"), order)

    def test_a_copy_is_removed_only_when_its_work_is_pushed(self):
        self.plan |= {"worktrees": True, "runs": {"F-002": {"result": "I ran out of budget."}}}
        self.night("--max", "2")
        self.assertFalse((self.root / ".claude/worktrees/f-001").exists())
        self.assertTrue((self.root / ".claude/worktrees/f-002").exists())
        self.assertIn("worktrees/f-002", self.report)

    def test_another_stage_runs_before_there_is_a_backlog(self):
        self.features = []
        r = self.night("--stage", "backlog M1")
        self.assertEqual(r.returncode, 0, r.stdout)
        args = self.calls[0]["args"]
        self.assertEqual(args[args.index("-p") + 1], "/backlog M1")
        self.assertEqual(args[args.index("--worktree") + 1], "backlog-m1")
        self.assertIn("pull/99", self.report)

    def test_a_stage_that_needs_a_person_is_refused(self):
        env = os.environ | {"PATH": f"{self.bin}{os.pathsep}{os.environ['PATH']}"}
        for stage in ("discover", "spec", "/screens round 1", "architect", "retro"):
            r = subprocess.run([sys.executable, str(self.root / "tools/kit/night_run.py"), "--stage", stage], env=env, capture_output=True, text=True, encoding="utf-8")
            self.assertEqual(r.returncode, 2, stage)
            self.assertIn("need a person", r.stderr)

    def test_the_settings_on_main_decide(self):
        self.features = [feature(f"F-00{i}") for i in range(1, 5)]
        self.night()  # MODELS: two features a night
        self.assertEqual(self.ids(), ["F-001", "F-002"])
        args = self.calls[0]["args"]
        self.assertEqual((args[args.index("--model") + 1], args[args.index("--effort") + 1]), ("sonnet", "medium"))
        self.assertNotIn("--fallback-model", args)  # sonnet is the fallback, so there is none for sonnet itself
        log = [json.loads(x) for x in (self.root / "runs/usage.jsonl").read_text().splitlines()]
        self.assertEqual([(x["id"], x["work"], x["model"], x["cost"], x["models"]["claude-haiku-5-5"]) for x in log],
                         [("F-001", "feature, normal risk", "sonnet", 4, 0.5), ("F-002", "feature, normal risk", "sonnet", 4, 0.5)])

    def test_another_model_for_one_night(self):
        self.night("--max", "1", "--model", "claude-opus-5-6", "--effort", "xhigh")
        args = self.calls[0]["args"]
        self.assertEqual((args[args.index("--model") + 1], args[args.index("--effort") + 1]), ("claude-opus-5-6", "xhigh"))

    def test_a_stage_without_a_choice_starts_nothing(self):
        write(self.root, {".claude/models.toml": MODELS})
        r = self.night("--stage", "backlog")
        self.assertEqual(r.returncode, 1)
        self.assertIn("'backlog' is not a stage", r.stdout)
        self.assertEqual(self.calls, [])

    def test_broken_model_settings_start_nothing(self):
        write(self.root, {".claude/models.toml": MODELS.replace('"sonnet"', '"sonet"')})
        r = self.night("--max", "1")
        self.assertEqual(r.returncode, 1)
        self.assertIn("'sonet' is neither", r.stdout)
        self.assertEqual(self.calls, [])

    def test_dry_run_starts_nothing(self):
        r = self.night("--dry-run", "--max", "2")
        self.assertIn("would run F-001", r.stdout)
        self.assertEqual(self.calls, [])


if __name__ == "__main__":
    unittest.main()
