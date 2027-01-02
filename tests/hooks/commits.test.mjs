// What the commit hooks refuse, repair and let through (docs/spec/development/git-and-ci.md, "Commits"), in a clone of its own.
import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { cpSync, mkdtempSync, rmSync, symlinkSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { dirname, join } from "node:path";
import { after, before, test } from "node:test";
import { fileURLToPath } from "node:url";

const root = join(dirname(fileURLToPath(import.meta.url)), "../..");
const folder = mkdtempSync(join(tmpdir(), "yourpipe-hooks-"));
const clone = join(folder, "clone");
// A run that is itself started by a git hook hands down GIT_DIR and the like, which would point at the real repository.
const env = Object.fromEntries(Object.entries(process.env).filter(([name]) => !/^(GIT_|HUSKY$)/.test(name)));

function run(command, args, cwd = clone) {
  const r = spawnSync(command, args, { cwd, env, encoding: "utf8" });
  return { code: r.status, said: `${r.stdout}${r.stderr}${r.error ?? ""}` };
}

function git(...args) {
  const r = run("git", args);
  assert.equal(r.code, 0, `git ${args.join(" ")}: ${r.said}`);
  return r.said.trim();
}

const commit = (title) => run("git", ["commit", "--allow-empty", "-m", title]);

function stage(path, text) {
  writeFileSync(join(clone, path), text);
  git("add", path);
}

before(() => {
  const files = run("git", ["ls-files", "-co", "--exclude-standard", "frontend", ".gitignore", ".gitattributes"], root).said.trim().split("\n");
  for (const file of files) cpSync(join(root, file), join(clone, file), { recursive: true });
  symlinkSync(join(root, "frontend/node_modules"), join(clone, "frontend/node_modules"), "junction");
  git("init", "-q", "-b", "feat/F-000-trial");
  git("config", "user.name", "Trial");
  git("config", "user.email", "trial@example.invalid");
  git("add", ".");
  git("commit", "-q", "-m", "chore(kit): begin");
  // What `npm ci` does at the end of `make deps`.
  const prepare = spawnSync("npm run prepare", { cwd: join(clone, "frontend"), env, encoding: "utf8", shell: true });
  assert.equal(prepare.status, 0, `${prepare.stdout}${prepare.stderr}`);
});

after(() => rmSync(folder, { recursive: true, force: true }));

test("a title is refused with what is wrong about it, and a good one is taken", () => {
  for (const [title, reason] of [
    ["update stuff", /type may not be empty/],
    ["feat(meters): take readings", /scope must be one of .*metering/],
    [`feat(metering): ${"x".repeat(64)}`, /must not be longer than 72 characters, current length is 80/],
  ]) {
    const before = git("rev-parse", "HEAD");
    const { code, said } = commit(title);
    assert.notEqual(code, 0, `accepted: ${title}`);
    assert.match(said, reason);
    assert.equal(git("rev-parse", "HEAD"), before);
  }
  const { code, said } = commit("feat(metering): take readings");
  assert.equal(code, 0, said);
});

test("a staged file is formatted in the commit, a wrong one stops it, and the push is free", () => {
  stage("frontend/formatted.ts", "export const days = [ 1,2 ]\n");
  const { code, said } = commit("feat(frontend): a file that is badly formatted");
  assert.equal(code, 0, said);
  assert.equal(git("show", "HEAD:frontend/formatted.ts"), "export const days = [1, 2];");

  const before = git("rev-parse", "HEAD");
  stage("frontend/refused.ts", "export const day: any = 1;\n");
  const refused = commit("feat(frontend): a file the linter refuses");
  assert.notEqual(refused.code, 0);
  assert.match(refused.said, /no-explicit-any/);
  assert.equal(git("rev-parse", "HEAD"), before);

  // The refused file is still staged, and without the tools every hook that does something fails.
  rmSync(join(clone, "frontend/node_modules"), { recursive: true });
  assert.equal(run("git", ["init", "-q", "--bare", join(folder, "origin.git")]).code, 0);
  git("push", "-q", join(folder, "origin.git"), "HEAD");
});
