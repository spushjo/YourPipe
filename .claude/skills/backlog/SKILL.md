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

You plan the work for sessions that run at night. Each takes one feature, has nobody to ask, and stops when its pull request is open. A script then merges it into the branch of its milestone, which unlocks what depends on it, and a person merges the finished milestone into `main`. Two sessions never work in one module at the same time. So the length of the chains and the spread over modules decide how fast the product appears, and the size of a milestone how much the owner has to try at once.

!`python3 tools/kit/check.py stage --require backlog`

The request, empty for the whole backlog: $ARGUMENTS

## Cut

Branch `backlog/<topic>` from `origin/main` and write `docs/backlog/feature_list.json` in the format of `docs/backlog/feature_list.schema.json`. If a `backlog/` branch with an open draft exists, continue there: its description and commits say what is done and what comes next.

The specification and the design together nearly fill a context, so the work takes several short sessions, each with only its own part in view:

1. **First session.** Read the contents page, `docs/spec/README.md`, then `overview.md`, `invariants.md`, `journal/month.md`, `system/architecture.md`, `system/data-model.md`, the ADRs, `development/repository.md` and `docs/design/README.md`. Settle the milestones and cut M0. Open a draft pull request whose description holds the milestones, the order of the documents, the gaps found so far, and which comes next.
2. **Each further session,** one or two entries of "The order of building" on that page, each with the documents in brackets and the pictures that show it. Many documents have a "Build order": start from it. `system/frontend.md` and `pages/journeys-and-pages.md` come with "Working pages"; `development/`, `system/api.md` and `system/targets.md` with the last one. Write the features while the text is in front of you, commit, push, and bring the description up to date.
3. **Last session.** `make backlog-check` lists what no feature covers. Trust that list over your memory, open the document again for each entry, and go on to [Check](#check).

End each session but the last with `Status: WAITING` and the line to type: `/clear`, then `/backlog`. In an unattended run, go straight on to the next part.

- A feature is a slice someone can see working, from the database to the screen or the API, that fits one session and about 600 changed lines without generated files.
- It changes one module. When a user's step needs two modules, the first feature adds the contract and the second uses it.
- `depends_on` lists only what must exist first. Every needless entry removes work that could run in parallel. From the second milestone on, each milestone starts with at least three ready features in different modules.
- `risk` is `high` for anything that touches reported numbers, isolation between organisations, access, money, migrations or stored data.
- **Nothing is made up here.** Each criterion has a `source`, the heading that demands it, and says nothing that isn't there. If you miss a heading for something the product needs, or have to choose between two behaviours, that is a gap in the specification: go on as under [Gaps](#gaps).
- `covers` names the invariants the feature has to hold in place (`I-04`) and the journeys it completes, in the words of the first column of "The journeys" in `development/test-cases.md`. An invariant stands in the feature that builds what holds it, a journey in the last feature it needs.
- Name in a criterion the rules it shows by their numbers (`MONTH-10`), beside its `source`.
- `spec_refs` name headings, not whole documents, and with the sources of the criteria they come to at most 6 000 words, which `make backlog-check` counts. A feature that needs more is two features, or names too much.
- Requests, tables, events, texts and layout that the specification leaves open are the builder's. Don't settle them in a criterion, and don't take them for a gap.
- A picture can be older than the text. `docs/design/README.md` and the lists in its folders say which wait to be drawn again; where they differ, the text counts. Name in the pull request the pages that `/screens` has to draw first, and give their features no place among the first of a milestone.
- Each criterion names an input, an action and a result one can watch fail. Expected numbers are named by their place in `tools/reference/expected/`, not copied.
- Put what is most uncertain early. Here that is the numbers and isolation, not the screens.

Milestone M0 is a walking skeleton: one of the real meter files goes in, one total of the journal comes out on a page, for one of two organisations, through CI and onto the [test server](../../../docs/spec/operations/installation.md#the-test-server). Its first features carry over from WTrain what `docs/spec/development/repository.md` lists under "What the first features take from WTrain". After M0 the workflow itself is proven, before much is built on it.

## Gaps

A sentence written into a feature is built at night by a session that takes it for the owner's word. So a gap is never filled in the backlog.

- **Small, and either answer is safe:** settle it in the document that is its home, in the same pull request, and list it there under "Settled on the way" with the heading.
- **Anything that changes a reported number, stored data, access, the API, a price or a promise to customers:** record a blocker. Leave the features that need it out, with the blocker as the reason in `left_out`, and cut the rest.
- **More than five gaps, or a topic without a document:** stop with `Status: BLOCKED` and say what `/spec` has to write.

## Check

1. `make backlog-check` passes, and shows how many features are ready in how many modules.
2. The same check fails while an invariant, a journey or a heading is neither covered nor in `left_out` with a reason, and when a feature covers something no document has. A heading that demands nothing, such as how to read a table, may stand in `left_out`; one that demands something may only if a document says it comes later. Put `left_out` in the pull request, without the headings that demand nothing.
3. Give the `spec-critic` agent four features with the files their `spec_refs` name: the first, the riskiest, the one with the most dependencies, and one screen. If any is NOT READY, the gap is usually in the spec: fix it there in the same pull request if it is small, otherwise end with `Status: BLOCKED` and say which document needs `/spec` again.

## Finish

Run `make verify`, push and mark the pull request ready, with the milestones in a table (goal, features, what the owner will be able to do), what you left out and why, and what you settled on the way. Merging it opens the way for unattended runs. End with `Status: DONE`, `PARTIAL` or `BLOCKED`.
