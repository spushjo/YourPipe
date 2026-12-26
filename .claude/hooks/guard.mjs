// PreToolUse hook for Edit and Write: the few rules that have no exceptions (tools/kit/protected.json).
// It stops an agent early and says why; tools/kit/check.py repeats the check in CI, where shell edits show too.
import { execFileSync } from "node:child_process";
import { existsSync, readFileSync } from "node:fs";
import { dirname, relative, resolve, sep } from "node:path";
import { fileURLToPath } from "node:url";

const BACKLOG = "docs/backlog/feature_list.json";

export function ruleFor(rules, path) {
  return rules.find((r) => path === r.path || (r.path.endsWith("/") && path.startsWith(r.path)));
}

export function allowed(rule, branch) {
  return !rule || rule.branches.includes("*") || rule.branches.some((b) => branch.startsWith(b));
}

/** Why this backlog change is not one feature going from false to true, or undefined when it is. */
export function backlogProblem(before, after) {
  let next;
  try {
    next = JSON.parse(after).features;
  } catch {
    return "the result is not valid JSON";
  }
  const prev = JSON.parse(before).features;
  if (!Array.isArray(next) || prev.map((f) => f.id).join() !== next.map((f) => f.id).join()) {
    return "features may not be added, removed or reordered here";
  }
  const changed = prev.flatMap((f, i) =>
    [...new Set([...Object.keys(f), ...Object.keys(next[i])])]
      .filter((k) => JSON.stringify(f[k]) !== JSON.stringify(next[i][k]))
      .map((k) => [f.id, k, next[i][k]]),
  );
  const wrong = changed.find(([, key, value]) => key !== "passes" || value !== true);
  if (wrong) return `${wrong[0]}: ${wrong[1]} may not change; only passes may go from false to true`;
  if (changed.length > 1) return "one session delivers one feature, so only one passes may change";
}

/** The file as the tool call would leave it. */
export function resultOf(input, current) {
  if (typeof input.content === "string") return input.content;
  const swap = () => input.new_string;
  return input.replace_all ? current.replaceAll(input.old_string, swap) : current.replace(input.old_string, swap);
}

function git(cwd, ...args) {
  return execFileSync("git", ["-C", cwd, ...args], { encoding: "utf8", stdio: ["ignore", "pipe", "ignore"] }).trim();
}

/** Local files that git ignores, such as runs/, may lie anywhere. */
function ignored(root, path) {
  try {
    git(root, "check-ignore", "-q", path);
    return true;
  } catch {
    return false;
  }
}

function block(reason) {
  console.error(reason);
  process.exit(2);
}

function main() {
  const call = JSON.parse(readFileSync(0, "utf8"));
  const input = call.tool_input ?? {};
  const target = input.file_path ?? input.notebook_path;
  if (!target) return;
  const file = resolve(call.cwd ?? ".", target);
  let folder = dirname(file);
  while (!existsSync(folder) && dirname(folder) !== folder) folder = dirname(folder);
  let root;
  try {
    root = git(folder, "rev-parse", "--show-toplevel");
  } catch {
    return; // outside any repository: scratch files are free
  }
  const path = relative(root, file).split(sep).join("/");
  const table = resolve(root, "tools/kit/protected.json");
  if (!existsSync(table)) return; // another repository
  const branch = git(root, "branch", "--show-current");
  const { rules, root: top } = JSON.parse(readFileSync(table, "utf8"));
  if (!top.entries.includes(path.split("/")[0]) && !ignored(root, path)) block(`${path} would add to the root folder; ${top.why}.`);
  const rule = ruleFor(rules, path);
  if (!allowed(rule, branch)) {
    block(`${path} can't change on branch '${branch}', only on ${rule.branches.join(" or ")}: ${rule.why}.`);
  }
  if (path === BACKLOG && !branch.startsWith("backlog/") && existsSync(file)) {
    const before = readFileSync(file, "utf8");
    const problem = backlogProblem(before, resultOf(input, before));
    if (problem) block(`${BACKLOG}: ${problem}. If the feature is wrong, record that as a blocker in the Handover.`);
  }
}

if (process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url)) main();
