"""config_check.py against a small kit with one silent mistake at a time."""
import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import config_check  # noqa: E402

from test_tools import write
from test_models import MODELS

SKILL, AGENT = ".claude/skills/build/SKILL.md", ".claude/agents/critic.md"
SETTINGS, GRADER = ".claude/settings.json", ".claude/evals/gaps/graders/verdict.md"
FILES = {
    ".claude/models.toml": MODELS,
    ".claude/CLAUDE.md": "# Guide\n\nThe facts are in `docs/discovery/evidence.md`.\n",
    "docs/discovery/evidence.md": "# Evidence\n",
    SETTINGS: '{"model": "opus", "effortLevel": "medium", "hooks": {"Stop": [{"hooks": [{"type": "command", "command": "node", "args": ["${CLAUDE_PROJECT_DIR}/.claude/hooks/stop.mjs"]}]}]}}',
    ".claude/hooks/stop.mjs": "",
    SKILL: "---\nname: build\ndescription: Build the next feature of the backlog.\nmodel: opus\neffort: high\ndisable-model-invocation: true\n---\n\nBuild it.\n",
    AGENT: "---\nname: critic\ndescription: Reads a document as the person who builds from it.\nmodel: sonnet\neffort: medium\ntools: Read\n---\n\nRead it.\n",
    ".claude/evals/gaps/prompt.md": "Give the document to the critic.\n",
    GRADER: "---\ntype: regex\n---\n\nNOT READY\n",
}


class ConfigCheck(unittest.TestCase):
    def result(self, **changed):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write(root, FILES | changed)
            out = io.TextIOWrapper(io.BytesIO(), encoding="utf-8", write_through=True)
            # Without the claude command only the checks written here answer.
            with mock.patch.object(config_check, "ROOT", root), mock.patch.object(config_check.models, "find_claude", lambda: None), contextlib.redirect_stdout(out):
                code = config_check.main()
            return code, out.buffer.getvalue().decode("utf-8")

    def test_a_sound_kit_passes(self):
        code, out = self.result()
        self.assertEqual(code, 0, out)
        self.assertIn("1 skills, 1 agents, 1 prompt tests", out)

    def test_only_the_known_warning_of_claude_code_is_harmless(self):
        report = "⚠ Found 1 warning:\n\n  {0} root: CLAUDE.md at the plugin root is not loaded as project context.\n\nProvides:\n\n  {0} skills: kit:spec\n"
        for mark in (">", "❯"):
            with self.subTest(mark):
                self.assertTrue(config_check.harmless(report.format(mark)))
                self.assertFalse(config_check.harmless(report.format(mark).replace("\n\nProvides", f"\n  {mark} agents: unknown field\n\nProvides")))
        self.assertFalse(config_check.harmless("✖ Found 1 error:\n\n  ❯ skills: no description\n"))

    def test_silent_mistakes_are_named(self):
        for name, old, new, words in (
            (".claude/CLAUDE.md", "docs/discovery/evidence.md", "docs/spec/gone.md", "CLAUDE.md: names docs/spec/gone.md, which does not exist"),
            (SKILL, "disable-model-invocation:", "disable-model-invocations:", "'disable-model-invocations' is not a field"),
            (SKILL, "---\nname", "\n---\nname", "must start on line 1"),
            (SKILL, "effort: high", "effort: low", "SKILL.md: model or effort differs"),
            (AGENT, "model: sonnet", "model: opus", "critic.md: model or effort differs"),
            (SETTINGS, "opus", "haiku", "settings.json: model or effort differs"),
            (SETTINGS, "medium", "xhigh", "settings.json: model or effort differs"),
            (".claude/models.toml", "critic", "critics", "reviewers.critic is missing"),
            (AGENT, "name: critic", "name: critics", "name should be 'critic'"),
            (SETTINGS, "hooks/stop.mjs", "hooks/end.mjs", "hook script .claude/hooks/end.mjs does not exist"),
            (".claude/CLAUDE.md", "evidence.md", "findings.md", "names docs/discovery/findings.md"),
            (GRADER, "type: regex", "type: regexp", "type should be one of"),
        ):
            with self.subTest(words):
                self.assertIn(old, FILES[name])
                code, out = self.result(**{name: FILES[name].replace(old, new, 1)})
                self.assertEqual(code, 1, out)
                self.assertIn(words, out)


if __name__ == "__main__":
    unittest.main()
