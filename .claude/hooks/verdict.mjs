// SubagentStop hook for the acceptance-checker: keeps its verdict, with the branch and the commit it looked at.
// The night runner lets a high-risk feature into its milestone only with a PASS from here (tools/kit/night_run.py),
// so that it looks the verdict up and doesn't take the building session's word for it.
// It never stops anything: without a record the feature waits for a person.
import { execFileSync } from "node:child_process";
import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { join } from "node:path";

const call = JSON.parse(readFileSync(0, "utf8"));
const said = [...(call.last_assistant_message ?? "").matchAll(/Verdict:[\s*_`]*(PASS|FAIL)\b/g)].at(-1)?.[1];

function git(cwd, ...args) {
  return execFileSync("git", ["-C", cwd, ...args], { encoding: "utf8", stdio: ["ignore", "pipe", "ignore"] }).trim();
}

// The checker may have ended in a temporary folder of its own; the project's is the second try.
for (const cwd of [call.cwd, process.env.CLAUDE_PROJECT_DIR].filter(Boolean)) {
  try {
    const branch = git(cwd, "branch", "--show-current");
    if (!branch) continue;
    const folder = join(git(cwd, "rev-parse", "--path-format=absolute", "--git-common-dir"), "kit-verdicts");
    mkdirSync(folder, { recursive: true });
    const record = { verdict: said ?? "NONE", commit: git(cwd, "rev-parse", "HEAD"), at: new Date().toISOString() };
    writeFileSync(join(folder, `${branch.replaceAll("/", "__")}.json`), `${JSON.stringify(record)}\n`);
    break;
  } catch {
    // not a repository, or one without a commit
  }
}
