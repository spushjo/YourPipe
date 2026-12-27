// Stop hook of the stage skills: a turn ends only with a status line, and a finished one only with its evidence.
// The evidence is looked up, not read from the message: the stamp that `make verify` leaves for this exact commit,
// and, for a pull request, what CI says about the same commit.
// Usage in a skill's frontmatter: node .claude/hooks/stop-check.mjs [pr] [verify]
import { spawnSync } from "node:child_process";
import { readFileSync } from "node:fs";
import { resolve } from "node:path";

const needs = new Set(process.argv.slice(2));
const call = JSON.parse(readFileSync(0, "utf8"));
const message = call.last_assistant_message ?? "";
const status = message.match(/^\W*Status:\W*(DONE|PARTIAL|BLOCKED|WAITING)\b/m)?.[1];
const alone = process.env.KIT_UNATTENDED === "1";

function keepWorking(reason) {
  console.error(reason);
  process.exit(2);
}

if (!status) {
  keepWorking(
    "No line of your message starts with `Status:`. If work remains, do the next step now instead of announcing it. " +
      `Otherwise end with \`Status: DONE\`, \`PARTIAL\`, \`BLOCKED\`${alone ? "" : " or `WAITING`"} on a line of its own, as the skill defines them.`,
  );
}
if (status === "WAITING" && alone) {
  keepWorking(
    "Nobody will answer during an unattended run. Go on with what the spec and the decisions settle. " +
      "If only a person can settle it, record the blocker as the skill says, push what is green and end with `Status: BLOCKED`.",
  );
}
const finished = status === "DONE" || status === "PARTIAL";
const link = message.match(/https:\/\/[^\s)>\]]+\/pull\/\d+/g)?.at(-1);
if (finished && needs.has("pr") && !link) {
  keepWorking(`Status: ${status} needs the link of the open pull request. Open it if there is none, then report again.`);
}

/** What tools/kit/check.py objects to, or undefined when it passes. */
function objection(...what) {
  const root = process.env.CLAUDE_PROJECT_DIR ?? call.cwd ?? ".";
  const args = [resolve(root, "tools/kit/check.py"), "--repo", call.cwd ?? root, ...what];
  for (const py of ["python3", "python"]) {
    const run = spawnSync(py, args, { encoding: "utf8" });
    if (!run.error) return run.status === 0 ? undefined : (run.stdout || run.stderr || `exit code ${run.status}`).trim();
  }
  return "python3 not found";
}

if (finished && needs.has("verify")) {
  const why = objection("stamp", "--verify");
  if (why) {
    keepWorking(
      `Status: ${status} needs a passing \`make verify\` on the commit you are handing over, and there is no record of one ` +
        `(${why}). Commit everything, run \`make verify\`, push, then report again.`,
    );
  }
}
if (finished && needs.has("pr")) {
  const why = objection("ci", link);
  if (why) keepWorking(`Status: ${status} needs a pull request whose CI passed on this commit. ${why}. Then report again.`);
}
