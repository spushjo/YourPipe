// Stop hook of the stage skills: a turn ends only with a status line, and a finished one only with its evidence.
// The evidence is looked up, not read from the message: the stamp that `make verify` leaves for this exact commit.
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
if (finished && needs.has("pr") && !/https:\/\/\S+\/pull\/\d+/.test(message)) {
  keepWorking(`Status: ${status} needs the link of the open pull request. Open it if there is none, then report again.`);
}
if (finished && needs.has("verify")) {
  const root = process.env.CLAUDE_PROJECT_DIR ?? call.cwd ?? ".";
  const args = [resolve(root, "tools/kit/check.py"), "--repo", call.cwd ?? root, "stamp", "--verify"];
  const run = ["python3", "python"].map((py) => spawnSync(py, args, { encoding: "utf8" })).find((r) => !r.error);
  if (run?.status !== 0) {
    keepWorking(
      `Status: ${status} needs a passing \`make verify\` on the commit you are handing over, and there is no record of one ` +
        `(${(run?.stdout || run?.stderr || "python3 not found").trim()}). Commit everything, run \`make verify\`, push, then report again.`,
    );
  }
}
