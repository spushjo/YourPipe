#!/usr/bin/env python3
"""Catch the mistakes Claude Code stays silent about.

A misspelt field in a skill or agent is ignored, front matter that does not parse drops every field, and an
unattended run skips a settings file that fails validation, deny rules and hooks included. Each of those would
switch off a guard without a word, so `make kit-check` looks for them. With the claude command installed it
also asks Claude Code itself. Standard library only.
"""
from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

import models

ROOT = Path(__file__).resolve().parents[2]
SKILL = {"name", "description", "when_to_use", "argument-hint", "arguments", "disable-model-invocation", "user-invocable",
         "allowed-tools", "disallowed-tools", "model", "effort", "context", "agent", "background", "hooks", "paths", "shell", "metadata"}
AGENT = {"name", "description", "tools", "disallowedTools", "model", "permissionMode", "maxTurns", "autoCompactWindow", "skills",
         "mcpServers", "hooks", "memory", "background", "effort", "isolation", "color", "initialPrompt", "omitClaudeMd", "experimental"}
GRADERS = {"regex", "tool_order", "tool_used", "file_exists", "llm", "baseline"}
# Files the stages write; a prompt may name them before they exist.
LATER = {".claude/rules/backend.md", ".claude/rules/frontend.md"}


def front_matter(path: Path) -> tuple[dict[str, str], str] | None:
    """Top-level keys and the body. None when the block is not where Claude Code looks for it."""
    m = re.match(r"---\n(.*?)\n---\n(.*)", path.read_text(encoding="utf-8"), re.S)
    if not m:
        return None
    return {k: v.strip().strip("\"'") for k, v in re.findall(r"^([A-Za-z_-]+):[ \t]*(.*)$", m[1], re.M)}, m[2]


def harmless(report: str) -> bool:
    """Whether `claude plugin validate` only minds that a plugin would not load CLAUDE.md. The kit is a plugin only so
    that its prompts can be tested, so that is no fault here. The mark before a finding depends on the terminal."""
    found = [x for part in re.findall(r"Found \d+ (?:error|warning)s?:\n(.*?)(?=\n\S|\Z)", report, re.S) for x in re.findall(r"^\s*[>❯] (.*)", part, re.M)]
    return bool(found) and all(x.startswith("root: CLAUDE.md at the plugin root") for x in found)


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    bad: list[str] = []
    claude = ROOT / ".claude"

    def check(path: Path, known: set[str], name: str) -> None:
        rel = path.relative_to(ROOT).as_posix()
        parsed = front_matter(path)
        if not parsed:
            bad.append(f"{rel}: front matter must start on line 1 between --- lines")
            return
        fields, body = parsed
        bad.extend(f"{rel}: '{k}' is not a field Claude Code knows; it would be ignored" for k in fields if k not in known)
        if fields.get("name") != name:
            bad.append(f"{rel}: name should be '{name}'")
        if not 20 <= len(fields.get("description", "")) <= 1000:
            bad.append(f"{rel}: description should be 20 to 1000 characters")
        if body.count("\n") > 400:
            bad.append(f"{rel}: {body.count(chr(10))} lines; move detail to a file beside it")

    skills = sorted((claude / "skills").glob("*/SKILL.md"))
    agents = sorted((claude / "agents").glob("*.md"))
    for p in skills:
        check(p, SKILL, p.parent.name)
    for p in agents:
        check(p, AGENT, p.stem)

    try:
        bad.extend(f"{p.relative_to(ROOT).as_posix()}: model or effort differs from {models.FILE}; run `make models`" for p in models.out_of_date(ROOT))
    except (models.Wrong, AttributeError) as e:  # AttributeError: front matter that is reported above
        bad.append(str(e))
    settings = json.loads((claude / "settings.json").read_text(encoding="utf-8"))
    hooks = re.findall(r"\$\{CLAUDE_PROJECT_DIR\}/([\w./-]+)", json.dumps(settings) + "".join(p.read_text(encoding="utf-8") for p in skills))
    bad.extend(f"hook script {h} does not exist" for h in sorted(set(hooks)) if not (ROOT / h).is_file())

    guide = claude / "CLAUDE.md"
    prompts = [guide, *sorted(ROOT.glob("*.md")), *skills, *agents, *sorted((claude / "rules").glob("*.md")),
               *sorted((claude / "skills").glob("*/*.md")), *sorted((ROOT / "docs").glob("*/*.md"))]
    for p in dict.fromkeys(prompts):
        text = p.read_text(encoding="utf-8")
        named = re.findall(r"(?<![\w/.-])((?:\.claude|tools/kit|docs/spec|docs/adr|docs/design|docs/discovery)/[\w./-]+\.(?:md|mjs|py|json|csv|xlsx))\b", text)
        bad.extend(f"{p.relative_to(ROOT).as_posix()}: names {n}, which does not exist" for n in sorted(set(named)) if n not in LATER and not (ROOT / n).exists())
    if (n := guide.read_text(encoding="utf-8").count("\n")) > 120:
        bad.append(f"CLAUDE.md has {n} lines; every session pays for each one, so keep it under 120")

    cases = sorted(p.parent for p in (claude / "evals").glob("*/prompt.md"))
    for case in cases:
        graders = sorted((case / "graders").glob("*.md"))
        if not graders:
            bad.append(f"{case.relative_to(ROOT).as_posix()}: no graders")
        for g in graders:
            parsed = front_matter(g)
            if not parsed or parsed[0].get("type") not in GRADERS:
                bad.append(f"{g.relative_to(ROOT).as_posix()}: type should be one of {', '.join(sorted(GRADERS))}")

    asked = "not installed, skipped"
    if exe := shutil.which("claude"):
        asked = "agrees"
        r = subprocess.run([exe, "plugin", "validate", "--strict", str(claude)], capture_output=True, text=True, encoding="utf-8", errors="replace")
        if r.returncode and not harmless(r.stdout):
            bad.append(f"claude plugin validate: {(r.stdout + r.stderr).strip()[:1500]}")
        r = subprocess.run([exe, "doctor"], cwd=ROOT, capture_output=True, text=True, encoding="utf-8", errors="replace")
        if "Invalid settings" in r.stdout:
            bad.append("claude doctor: " + r.stdout[r.stdout.index("Invalid settings"):][:1500])
    print("\n".join(bad) if bad else f"{len(skills)} skills, {len(agents)} agents, {len(cases)} prompt tests, settings and hooks are sound; Claude Code: {asked}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
