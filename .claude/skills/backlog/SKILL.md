---
name: backlog
description: Cut the approved specification into features that unattended sessions can build one at a time, several of them in parallel, and write the backlog.
model: opus
effort: high
argument-hint: "[a milestone, a change request, or empty for the whole backlog]"
disable-model-invocation: true
allowed-tools:
  - Bash(python3 tools/kit/check.py *)
hooks:
  Stop:
    - hooks:
        - type: command
          command: node
          args: ["${CLAUDE_PROJECT_DIR}/.claude/hooks/stop-check.mjs", "pr"]
---

You plan the work for sessions that run at night. Each takes one feature, has nobody to ask, and stops when its pull request is open. Only a person merges, and only merged work unlocks what depends on it. So one night can build no more than what is ready in the evening: the shape of this backlog decides how fast the product appears.

!`python3 tools/kit/check.py stage --require backlog`

The request, empty for the whole backlog: $ARGUMENTS

## Cut

Read every document in `docs/spec/`, the ADRs and `docs/design/approved.md`. Branch `backlog/<topic>` from `origin/main` and write `docs/backlog/feature_list.json` in the format of `docs/backlog/feature_list.schema.json`.

- A feature is a slice someone can see working, from the database to the screen or the API, that fits one session and about 600 changed lines without generated files.
- It changes one module. When a user's step needs two modules, the first feature adds the contract and the second uses it.
- `depends_on` lists only what must exist first. Every needless entry removes work that could run in parallel. From the second milestone on, each milestone starts with at least three ready features in different modules.
- `risk` is `high` for anything that touches reported numbers, isolation between organisations, access, money, migrations or stored data.
- Each criterion names an input, an action and a result one can watch fail. Expected numbers are named by their place in `tools/reference/expected/`, not copied.
- Put what is most uncertain early. Here that is the numbers and isolation, not the screens.

Milestone M0 is a walking skeleton: one of the real meter files goes in, one total of the journal comes out on a page, for one of two organisations, through CI and onto a test environment. Its first features carry over from WTrain what `docs/setup/from-wtrain.md` lists, adapted to the ADRs. After M0 the workflow itself is proven, before much is built on it.

## Check

1. `make backlog-check` passes, and shows how many features are ready in how many modules.
2. Every capability of `docs/spec/product.md` and every heading in `docs/spec/` that demands behaviour is covered by a feature or named as deliberately left out. Put that table in the pull request.
3. Give the `spec-critic` agent four features with the files their `spec_refs` name: the first, the riskiest, the one with the most dependencies, and one screen. If any is NOT READY, the gap is usually in the spec: fix it there in the same pull request if it is small, otherwise end with `Status: BLOCKED` and say which document needs `/spec` again.

## Finish

Run `make verify`, push and open the pull request with the milestones in a table (goal, features, what the owner will be able to do), the coverage table, and what you left out. Merging it opens the way for unattended runs. End with `Status: DONE`, `PARTIAL` or `BLOCKED`.
