"""models.py: the choices are checked, filled in, copied to the right files and counted."""
import contextlib
import datetime as dt
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import models  # noqa: E402

MODELS = """[default]
model = "opus"
effort = "medium"
[stages]
build = { effort = "high" }
[features]
normal = { model = "sonnet" }
high = { effort = "high" }
[reviewers]
critic = { model = "sonnet" }
[night]
features = 2
parallel = 1
feature_budget = 10
total_budget = 30
fallback = ["sonnet"]
"""
SKILL = "---\nname: spec\ndescription: Write a document.\neffort: low\nhooks:\n  Stop:\n    - hooks: []\n---\n\nmodel: this line is text\n"
AGENT = "---\nname: critic\ndescription: Reads it.\ntools: Read\n---\n\nRead it.\n"


def said(fn, *args):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = fn(*args)
    return code, out.getvalue()


class Models(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        for name, text in {"skills/spec/SKILL.md": SKILL, "skills/feature/SKILL.md": SKILL.replace("spec", "feature"), "agents/critic.md": AGENT,
                           "settings.json": '{"$schema": "x", "permissions": {}}', "models.toml": MODELS.replace("build", "spec")}.items():
            p = self.root / ".claude" / name
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(text, encoding="utf-8")

    def tearDown(self):
        self.tmp.cleanup()

    def text(self, name):
        return (self.root / ".claude" / name).read_text(encoding="utf-8")

    def test_apply_copies_each_choice_once(self):
        self.assertEqual(len(models.out_of_date(self.root)), 3)
        self.assertEqual(said(models.apply, self.root)[0], 0)
        self.assertEqual(self.text("skills/spec/SKILL.md"), SKILL.replace("effort: low\n", "").replace("document.\n", "document.\nmodel: opus\neffort: high\n"))
        self.assertIn("model: sonnet\neffort: medium\ntools: Read", self.text("agents/critic.md"))
        self.assertNotIn("model: opus", self.text("skills/feature/SKILL.md"))  # it depends on the risk
        self.assertEqual(list(json.loads(self.text("settings.json"))), ["$schema", "model", "effortLevel", "permissions"])
        self.assertEqual(json.loads(self.text("settings.json"))["effortLevel"], "medium")
        self.assertEqual(models.out_of_date(self.root), [])

    def test_faults_are_named(self):
        for old, new, words in (
            ('model = "opus"', 'model = "opsu"', "model 'opsu' is neither"),
            ('effort = "medium"', 'effort = "extreme"', "effort 'extreme' is not one of"),
            ('normal = { model', 'normal = { modle', "'modle' is not a setting"),
            ('effort = "medium"', 'effort = "max"', "default: effort 'max' can't be"),
            ("[night]", "[nights]", "[nights] is not a section"),
            ("total_budget = 30", 'total_budget = "30"', "night.total_budget is missing or not"),
            ("normal = ", "low = ", "features.normal is missing"),
            ("[default]", "[default", models.FILE),
        ):
            with self.subTest(words), self.assertRaises(models.Wrong) as caught:
                models.load(MODELS.replace(old, new, 1))
            self.assertIn(words, str(caught.exception))

    def test_full_names_and_long_context_are_fine(self):
        for name in ("claude-opus-5-6", "sonnet[1m]", "fable"):
            self.assertEqual(models.load(MODELS.replace('"opus"', f'"{name}"'))["features"]["high"]["model"], name)

    def test_choice_by_command_and_risk(self):
        s = models.load(MODELS)
        self.assertEqual(models.choice(s, "/build all"), {"model": "opus", "effort": "high"})
        self.assertEqual(models.choice(s, "feature F-001", "high")["model"], "opus")
        self.assertEqual(models.choice(s, "feature F-001", "normal")["model"], "sonnet")
        with self.assertRaises(models.Wrong):
            models.choice(s, "deploy")

    def test_usage_counts_failed_runs_into_the_price_of_a_finished_one(self):
        now = dt.datetime.now()
        run = {"at": now.isoformat(), "id": "F-001", "work": "feature, normal risk", "model": "sonnet", "effort": "medium", "status": "DONE", "cost": 4, "minutes": 30, "models": {"claude-sonnet-5-6": 3, "claude-opus-5-6": 1}}
        old = run | {"at": (now - dt.timedelta(days=90)).isoformat(), "cost": 100}
        log = self.root / "usage.jsonl"
        self.assertIn("no night runs", said(models.usage, log, 30)[1])
        log.write_text("\n".join(map(json.dumps, [run, run | {"id": "F-002", "status": "BLOCKED", "cost": 6}, old])) + "\n", encoding="utf-8")
        out = said(models.usage, log, 30)[1]
        self.assertIn("2 night runs", out)
        self.assertRegex(out, r"sonnet +medium +2 +1 +10\.00")
        self.assertRegex(out, r"claude-opus-5-6 +\$ +2\.00 +25 %")

    def test_usage_counts_the_sessions_a_person_started(self):
        def answer(i, model, **tokens):
            return json.dumps({"type": "assistant", "timestamp": dt.datetime.now().isoformat(), "message": {"id": i, "model": model, "usage": tokens}})

        talk = self.root / "talks/one.jsonl"
        helper = self.root / "talks/one/subagents/agent-1.jsonl"
        helper.parent.mkdir(parents=True)
        first = answer("a", "claude-opus-5-6", output_tokens=100_000, cache_read_input_tokens=5_000_000)
        talk.write_text("\n".join([
            '{"type": "user", "message": {"content": "<command-name>/effort</command-name>"}}', '{"type": "user", "message": {"content": "<command-name>/spec</command-name>"}}',
            first, first,  # one answer is written once for each of its blocks
            '{"type":"system","subtype":"compact_boundary"}', r'{"type":"user","message":{"content":"it said \"subtype\":\"compact_boundary\""}}',
            answer("b", "claude-opus-5-6", cache_creation={"ephemeral_1h_input_tokens": 1_000_000}), answer("c", "claude-new-9", output_tokens=5)]), encoding="utf-8")
        helper.write_text(answer("d", "claude-sonnet-5-6", output_tokens=300_000), encoding="utf-8")
        out = said(models.usage, self.root / "none.jsonl", 30, self.root / "talks")[1]
        self.assertRegex(out, r"/spec +1 +3 +1 +11\.00 +3\.00")
        self.assertIn("written to the cache $8.00, read from it $1.00, answers and thinking $2.00", out)
        self.assertIn("claude-new-9", out)  # named, because its price is unknown

    def test_claude_is_found_inside_the_editor(self):
        exe = self.root / ".vscode-oss/extensions/anthropic.claude-code-2.1.358-win32-x64/resources/native-binary/claude.exe"
        for p in (exe, Path(str(exe).replace("2.1.358", "2.1.99"))):
            p.parent.mkdir(parents=True)
            p.write_text("", encoding="utf-8")
        with mock.patch("shutil.which", return_value=None):
            self.assertEqual(models.find_claude(self.root), str(exe))
            self.assertIsNone(models.find_claude(self.root / "nobody"))
        with mock.patch("shutil.which", return_value="/bin/claude"):
            self.assertEqual(models.find_claude(self.root), "/bin/claude")


if __name__ == "__main__":
    unittest.main()
