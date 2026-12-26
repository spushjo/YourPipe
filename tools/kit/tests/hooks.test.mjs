// Tests of .claude/hooks, run as Claude Code runs them: JSON on stdin, exit code 2 blocks. Run: node --test tools/kit/tests/
import assert from "node:assert/strict";
import { execFileSync, spawnSync } from "node:child_process";
import { cpSync, mkdirSync, mkdtempSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join, resolve } from "node:path";
import { after, before, test } from "node:test";
import { fileURLToPath } from "node:url";

const ROOT = resolve(fileURLToPath(import.meta.url), "../../../..");
const HOOKS = join(ROOT, ".claude/hooks");
const feature = (id, over = {}) => ({ id, title: `Feature ${id}`, acceptance: ["a"], passes: false, ...over });
const list = (...features) => JSON.stringify({ features }, null, 2);
let repo;

const git = (...args) => execFileSync("git", ["-C", repo, "-c", "user.name=t", "-c", "user.email=t@t", ...args], { encoding: "utf8" });
const on = (branch) => git("switch", "-q", "-C", branch);
const hook = (name, args, input, env = {}) =>
  spawnSync("node", [join(HOOKS, name), ...args], {
    input: JSON.stringify({ cwd: repo, ...input }),
    encoding: "utf8",
    env: { ...process.env, CLAUDE_PROJECT_DIR: ROOT, KIT_UNATTENDED: "", ...env },
  });
const edit = (path, tool_input = { old_string: "a", new_string: "b" }) =>
  hook("guard.mjs", [], { tool_name: "Edit", tool_input: { file_path: join(repo, path), ...tool_input } });
const stop = (args, last_assistant_message, env) => hook("stop-check.mjs", args, { last_assistant_message }, env);

before(() => {
  repo = mkdtempSync(join(tmpdir(), "kit-"));
  git("init", "-q", "-b", "main");
  mkdirSync(join(repo, "tools/kit"), { recursive: true });
  mkdirSync(join(repo, "docs/backlog"), { recursive: true });
  for (const file of ["tools/kit/kit.mk", "tools/kit/protected.json"]) cpSync(join(ROOT, file), join(repo, file));
  writeFileSync(join(repo, "Makefile"), "include tools/kit/kit.mk\nverify: protected-check kit-check spec-check backlog-check slice-check\n\t@$(PYTHON) tools/kit/check.py stamp\n");
  writeFileSync(join(repo, "docs/backlog/feature_list.json"), list(feature("F-001"), feature("F-002")));
  git("add", "-A");
  git("commit", "-q", "-m", "x");
});
after(() => rmSync(repo, { recursive: true, force: true }));

test("a feature session may change code and may not change its own rules", () => {
  on("feat/F-001-x");
  assert.equal(edit("backend/internal/modules/metering/new.go").status, 0);
  for (const path of [".claude/settings.json", ".claude/hooks/guard.mjs", ".claude/CLAUDE.md", "REVIEW.md", "tools/kit/check.py", "docs/backlog/feature_list.schema.json", "docs/discovery/decisions.md", "docs/discovery/glossary.md"]) {
    const r = edit(path);
    assert.equal(r.status, 2, `${path} should be blocked`);
    assert.match(r.stderr, /can't change on branch 'feat\/F-001-x'/);
  }
});

test("each stage may write what it owns", () => {
  on("discover/first");
  assert.equal(edit("docs/discovery/decisions.md").status, 0);
  assert.equal(edit(".claude/CLAUDE.md").status, 2);
  on("architecture/modules");
  assert.equal(edit(".claude/rules/backend.md").status, 0);
  assert.equal(edit(".claude/settings.json").status, 2);
  on("spec/data-model");
  assert.equal(edit("docs/discovery/evidence.md").status, 0);
  assert.equal(edit("docs/discovery/glossary.md").status, 0);
  assert.equal(edit("docs/discovery/decisions.md").status, 2);
  on("retro/2027-02");
  assert.equal(edit(".claude/settings.json").status, 0);
});

test("nothing new goes into the root, except what git ignores", () => {
  on("feat/F-001-x");
  for (const path of ["NOTES.md", "scripts/a.sh"]) assert.match(edit(path).stderr, /would add to the root folder/);
  assert.equal(edit("deploy/compose.yml").status, 0);
  writeFileSync(join(repo, ".gitignore"), "runs/\n");
  assert.equal(edit("runs/notes.md").status, 0);
  rmSync(join(repo, ".gitignore"));
});

test("a fresh worktree branch gets no special rights", () => {
  on("worktree-f-001");
  assert.equal(edit(".claude/CLAUDE.md").status, 2);
});

test("a feature session may only set its own passes", () => {
  on("feat/F-001-x");
  const path = "docs/backlog/feature_list.json";
  const put = (content) => edit(path, { content });
  assert.equal(put(list(feature("F-001", { passes: true }), feature("F-002"))).status, 0);
  assert.match(put(list(feature("F-001", { acceptance: ["easier"] }), feature("F-002"))).stderr, /acceptance may not change/);
  assert.match(put(list(feature("F-001"))).stderr, /added, removed or reordered/);
  assert.match(put(list(feature("F-001", { passes: true }), feature("F-002", { passes: true }))).stderr, /one session delivers one feature/);
  assert.match(put("{").stderr, /not valid JSON/);
  assert.equal(edit(path, { old_string: '"passes": false', new_string: '"passes": true' }).status, 0);
  assert.equal(edit(path, { old_string: '"a"', new_string: '"$&"' }).status, 2);
  on("backlog/first");
  assert.equal(put(list(feature("F-003"))).status, 0);
});

test("files outside the repository are free", () => {
  const r = hook("guard.mjs", [], { tool_name: "Write", tool_input: { file_path: join(tmpdir(), "kit-scratch", "CLAUDE.md"), content: "x" } });
  assert.equal(r.status, 0);
});

test("a turn needs a status line", () => {
  assert.equal(stop([], "I will do that next.").status, 2);
  assert.equal(stop([], "Done for now.\n\n**Status: BLOCKED**").status, 0);
  assert.equal(stop([], "Which one?\n\nStatus: WAITING").status, 0);
});

test("an unattended run may not wait for an answer", () => {
  const r = stop([], "Which one?\n\nStatus: WAITING", { KIT_UNATTENDED: "1" });
  assert.equal(r.status, 2);
  assert.match(r.stderr, /Nobody will answer/);
});

test("finished work needs its pull request", () => {
  assert.match(stop(["pr"], "Status: DONE").stderr, /pull request/);
  assert.equal(stop(["pr"], "https://github.com/o/r/pull/7\nStatus: DONE").status, 0);
});

test("saying that make verify passed is not enough", () => {
  on("feat/F-001-x");
  const message = "make verify passed. https://github.com/o/r/pull/7\nStatus: DONE";
  const check = (...args) => spawnSync("python3", [join(ROOT, "tools/kit/check.py"), "--repo", repo, ...args], { encoding: "utf8" });
  assert.match(stop(["pr", "verify"], message).stderr, /no record/);
  assert.equal(check("stamp").status, 0);
  assert.equal(stop(["pr", "verify"], message).status, 0);
  writeFileSync(join(repo, "late.txt"), "a change after the check");
  assert.equal(stop(["pr", "verify"], message).status, 2);
  git("add", "-A");
  git("commit", "-q", "-m", "late");
  assert.equal(stop(["pr", "verify"], message).status, 2);
  assert.equal(check("stamp").status, 0);
  assert.equal(stop(["pr", "verify"], message).status, 0);
});
