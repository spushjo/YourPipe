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

Branch `backlog/<topic>` from `origin/main` and write `docs/backlog/feature_list.json` in the format of `docs/backlog/feature_list.schema.json`. If a `backlog/` branch with an open draft exists, continue there: its description and commits say what is done and what comes next.

The specification and the design together nearly fill a context, so the work takes several short sessions, each with only its own part in view:

1. **First session.** Read the map, `docs/spec/README.md`, then `product/`, `system/`, the ADRs, `development/repository.md` and `docs/design/README.md`. Settle the milestones and cut M0. Open a draft pull request whose description holds the milestones, the order of the parts below, the gaps found so far, and which part is next.
2. **Each further session,** one or two parts: the modules, those first that others build on, each with the pages of `interface/` that show it; then `operations/` with the rest of `development/` and `interface/`; then `public-site/`. Read the part, write its features while the text is in front of you, commit, push, and bring the description up to date.
3. **Last session.** `make backlog-check` lists what no feature covers. Trust that list over your memory, open the document again for each entry, and go on to [Check](#check).

End each session but the last with `Status: WAITING` and the line to type: `/clear`, then `/backlog`. In an unattended run, go straight on to the next part.

- A feature is a slice someone can see working, from the database to the screen or the API, that fits one session and about 600 changed lines without generated files.
- It changes one module. When a user's step needs two modules, the first feature adds the contract and the second uses it.
- `depends_on` lists only what must exist first. Every needless entry removes work that could run in parallel. From the second milestone on, each milestone starts with at least three ready features in different modules.
- `risk` is `high` for anything that touches reported numbers, isolation between organisations, access, money, migrations or stored data.
- **Nothing is made up here.** Each criterion has a `source`, the heading that demands it, and says nothing that isn't there. If you miss a heading for something the product needs, or have to choose between two behaviours, that is a gap in the specification: go on as under [Gaps](#gaps).
- `covers` names what the feature delivers from the lists of the specification: capabilities, invariants, requests, events, consumers, operations, tables, addresses. A thing two features share stands in the one that makes it.
- Each criterion names an input, an action and a result one can watch fail. Expected numbers are named by their place in `tools/reference/expected/`, not copied.
- Put what is most uncertain early. Here that is the numbers and isolation, not the screens.

Milestone M0 is a walking skeleton: one of the real meter files goes in, one total of the journal comes out on a page, for one of two organisations, through CI and onto the [test server](../../../docs/spec/operations/environments.md#the-test-server). Its first features carry over from WTrain what `docs/spec/development/repository.md` lists under "What the first features take from WTrain". After M0 the workflow itself is proven, before much is built on it.

## Gaps

A sentence written into a feature is built at night by a session that takes it for the owner's word. So a gap is never filled in the backlog.

- **Small, and either answer is safe:** settle it in the document that is its home, in the same pull request, and list it there under "Settled on the way" with the heading.
- **Anything that changes a reported number, stored data, access, the API, a price or a promise to customers:** record a blocker. Leave the features that need it out, with the blocker as the reason in `left_out`, and cut the rest.
- **More than five gaps, or a topic without a document:** stop with `Status: BLOCKED` and say what `/spec` has to write.

## Check

1. `make backlog-check` passes, and shows how many features are ready in how many modules.
2. The same check fails while anything the specification lists, or any heading of it, is neither covered nor in `left_out` with a reason, and when a feature covers something no document lists. A heading that demands nothing, such as how to read a table, may stand in `left_out`; one that demands something may only if a document says it comes later. Put `left_out` in the pull request, without the headings that demand nothing.
3. Give the `spec-critic` agent four features with the files their `spec_refs` name: the first, the riskiest, the one with the most dependencies, and one screen. If any is NOT READY, the gap is usually in the spec: fix it there in the same pull request if it is small, otherwise end with `Status: BLOCKED` and say which document needs `/spec` again.

## Finish

Run `make verify`, push and mark the pull request ready, with the milestones in a table (goal, features, what the owner will be able to do), what you left out and why, and what you settled on the way. Merging it opens the way for unattended runs. End with `Status: DONE`, `PARTIAL` or `BLOCKED`.
