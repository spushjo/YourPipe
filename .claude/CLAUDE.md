# CLAUDE.md

We are building a web platform that turns meter archives into the monthly heat journal a building's managing company hands to its heat supplier. Today people do this by hand in Excel, and the numbers decide what residents pay. Users belong to organisations, organisations have buildings, buildings have meters. A user sees only their own organisations. A subscription counts buildings or meters. A new meter model is configuration, not code.

## How work moves

- One session does one piece of work: a feature, a stage, or one round of the owner's comments. A stage opens one pull request, which may take several sessions. Merged on `main` means approved, and only a person merges there; work on a branch is a proposal. The features of a milestone collect on `milestone/M0` first, where a script merges them ([how](../docs/spec/development/git-and-ci.md#the-path-of-a-change)).
- When a piece is pushed and the next one is different work, say so and give the owner the line to type after `/clear`. What the next session needs stands on the branch and in its pull request, not in this conversation.
- The owner starts each stage with a skill: `/discover`, `/architect`, `/spec`, `/screens`, `/backlog`, `/feature`, `/retro`. `python3 tools/kit/check.py stage` shows where the project stands.
- The files in this repository are the memory between sessions. Put what a later session has to know into one, in the same pull request: a name into the glossary, a choice into an ADR or the spec. Where your branch may not change that file, propose it in the Handover that ends the pull request, under "Rule proposals". Otherwise the Handover says only what is unfinished; it stays on GitHub, and few sessions read it. Your own memory folder is for the owner's preferences, not for facts about the project.
- Run the kit's commands and follow what they print. Read the source of `tools/kit/` and the other stages' skills only when your task is to change them.
- `docs/spec/README.md` is the contents page of the specification: a folder for each topic, and how to read a document. `system/` and `development/` say how we build, the rest what the product must do. Read the documents of your task, `docs/spec/invariants.md` and what they link to, not everything. Name a rule by its number (`MONTH-10`). What they leave open is yours to settle, within the last point of this list.
- When sources disagree, this is the order: `docs/discovery/decisions.md`, then `docs/adr/`, then `docs/spec/`, then `docs/design/`, then the code. Report the contradiction; don't settle it quietly.
- Settle small things yourself and say so in the pull request. What changes a reported number, stored data, who can see what, the API contract or the price is the owner's decision: record a blocker.

## What the files won't tell you

- The sample journal is evidence, not an answer key. `docs/discovery/evidence.md` lists where it is wrong, cell by cell.
- The last days of nearly every period have no readings when the journal is due. The old journal hides this by copying earlier days. We mark such days as estimated and settle the difference later (D-02).
- Meter exports arrive with dates in US order (`10/20/2026`), journals in Russian order (`20.10.2026`). One value can't tell you which; consecutive days can.
- `V1` and `V2` are cubic metres. The old journal writes them into its tonnes columns unchanged.
- A meter's running total can restart under the same serial number, as it did in spring 2026.
- Use the names in `docs/discovery/glossary.md`, in code too.

## Commands

- `make verify` is the gate before a pull request, and it records a pass for the exact commit. CI runs the same on Linux, and no stage can report DONE before it has passed on the commit you pushed. `docs/spec/development/git-and-ci.md` says what to do when a check is red or never ran, and when `main` or the milestone has moved: merge it into your branch, don't rebase.
- `.claude/models.toml` decides which model and effort each stage and reviewer uses. When you start one of the reviewers, don't choose a model for it; start any other agent with `model: sonnet`, and only when it saves this session a lot of reading.
- `make help` lists every target. `make spec-check`, `make backlog-check` and `make slice-check` are the fast ones.
- `python3 tools/kit/journal_check.py JOURNAL.xlsx [METER.csv]` finds the known kinds of mistakes in a journal.

## Conventions

- Documents, code, commits and pull requests are in English. The interface is in Russian and goes through the translation files.
- Conventional Commits. Branches are `<stage or type>/<topic>`: `discover/`, `architecture/`, `spec/`, `design/`, `backlog/`, `feat/F-NNN-`, `fix/`, `retro/`. The name decides which files the branch may change (`tools/kit/protected.json`).
- The root folder is full, and a hook refuses a new entry there. New files go into `backend/`, `frontend/`, `deploy/`, `tests/`, `docs/` or `tools/`.
- Pinned versions, no `^` or `~`. Generated files are changed through their source.
- The look is our own design system: `docs/design/README.md` and the design it links to. It was built from DTF's parts and differs from them on purpose, so take values and states from ours. Only `/screens` goes back to DTF, for a part we don't have yet. DTF's name, logo, illustrations, fonts and bundle stay out of this repository.
- WTrain (https://github.com/spushjo/WTrain, commit `7c264c8`) is where proven parts come from. `docs/adr/0006-what-comes-from-wtrain.md` says which and why, `docs/spec/development/repository.md` what the first features copy and what they change on the way.
