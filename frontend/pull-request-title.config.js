import commits from "./commitlint.config.js";

// The title becomes the commit on main, so "Revert …" and "Merge …", which git writes on a branch, don't pass here.
export default { ...commits, defaultIgnores: false };
