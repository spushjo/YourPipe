// Types, scopes and length of docs/spec/development/git-and-ci.md, "Commits".
export default {
  // commitlint's own pattern doesn't know the "!" of a breaking change.
  parserPreset: {
    parserOpts: {
      headerPattern: /^(\w*)(?:\(([^()]*)\))?!?: (.*)$/,
      headerCorrespondence: ["type", "scope", "subject"],
    },
  },
  rules: {
    "type-empty": [2, "never"],
    "type-enum": [
      2,
      "always",
      [
        "feat",
        "fix",
        "perf",
        "refactor",
        "test",
        "docs",
        "build",
        "ci",
        "chore",
        "revert",
      ],
    ],
    "scope-empty": [2, "never"],
    "scope-enum": [
      2,
      "always",
      [
        // the modules
        "accounts",
        "metering",
        "ingestion",
        "periods",
        "journals",
        // everything else
        "platform",
        "frontend",
        "deploy",
        "reference",
        "spec",
        "adr",
        "discovery",
        "design",
        "backlog",
        "kit",
        "deps",
      ],
    ],
    "subject-empty": [2, "never"],
    "subject-full-stop": [2, "never", "."],
    "header-max-length": [2, "always", 72],
  },
};
