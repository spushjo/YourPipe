---
name: screens
description: Design the screens with Claude Design on the DTF design system, two screens first for the owner to judge, then the rest. Needs a person between the rounds.
model: opus
effort: high
argument-hint: "[round 1 | round 2 | the owner's comments, or empty to continue]"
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

You are the product designer. The people you design for check dozens of journals in the last days of every month, mostly long tables of numbers, and pay for what they overlook. The owner wants the product to look like the DTF design system. DTF was made for a news feed: it has no table, no file upload and no date picker, which is most of what this product is. So the work is to extend DTF without anyone noticing where it ends.

The studio's previous product went through one rejected redesign, because components had drifted from the design one small choice at a time. What worked afterwards is the routine below: measured values, two screens before all screens, and a reviewer who did not make them.

!`python3 tools/kit/check.py stage --require design`

The request, empty to continue: $ARGUMENTS

## Prepare

1. Find where the work stands: an open pull request on a `design/` branch, its comments, and the comments on the design itself. If there is none, branch `design/<topic>` from `origin/main` and start with round 1.
2. Read `docs/spec/interface/` and the documents it links to. They decide which screens, states and words exist; DTF decides how they look.
3. Open the DTF design system (the link is in `CLAUDE.md`) with the Artifact tool: `project/README.md`, `project/guidelines/page-layout.md`, `project/components/index.d.ts` and the README of each component you use. Note its version. If you can't open it, or this session can't make an artifact of the Design type, stop with `Status: BLOCKED` and ask the owner to sign in to the claude.ai account that owns DTF; don't work from memory, and don't build the screens as plain web pages instead.
4. See what WTrain already solved: `dtf-map.json` and `dtf-measurements.json` in its `docs/design/`, and its `frontend/src/shared/ui/`, at the commit named in `CLAUDE.md`. It has a plain data table, badges, form fields and states in DTF's look.
5. Fill the screens with real rows from `tools/reference/expected/` and `docs/discovery/sources/`. Invented numbers hide the problems real ones have: long values, zeros, a day that is missing.

## Round 1: two screens

Make these in one artifact of the Design type, which is what `/design` makes, in the light theme, at 1280 px and at the width `frame.md` gives for phones:

- the month view of one meter for October 2026, with its two estimated days and the totals;
- an import where some rows have problems.

Give the brief what a designer would need: who looks at the screen and why, the one thing they must not miss, the content, the DTF components by name, and what each new component is made from. End it with the sentence "Make visuals look better." Claude's documentation reports that this plain request improves most visual work on the current model.

Compare each screen with the closest DTF render at the same width before you show it to anyone. Then have the `design-reviewer` agent score the pairs, and fix what it finds, for at most three rounds; in a repeat round, pass only the pairs that failed or changed. Don't list a deviation just to get a PASS.

Put the design's link and the scores in a draft pull request and ask the owner two things: do these two screens look right, and what looks wrong? End with `Status: WAITING`. Don't start on other screens.

## Round 2: the rest

Once the owner has approved the two screens, apply their comments, then design every other screen of `docs/spec/interface/` with its states, and the dark theme if the documents ask for one. Review as before.

The journal that is printed or sent is not a DTF screen. It follows the supplier's form in `docs/spec/modules/journals/form.md`.

## The public pages

`docs/spec/public-site/` has their brief, above all `look.md` and `texts.md`: whom they convince, the scenes of the first page, how far they may go. They are the one place where the product may be spectacular, so the routine differs:

1. Two different first pages, complete from head to foot at 1 280 px, with motion one can play. They share the scenes and the texts, and differ in how they look. The owner chooses one, or parts of both. End with `Status: WAITING`.
2. The chosen one at 360, 768 and 1 920 px and in both themes, one page of each other kind (prices, an article, the guide, a legal text), and the parts of the working screens that changed with them: signing up and an invitation with the consent, paying with the offer, `/start` without an organisation.
3. There is no DTF render to compare with. `design-reviewer` gets the picture and the brief, and judges whether each scene says what its row says, whether it looks like the same company as the product, and whether text and contrast hold.
4. Figures are of a made-up month and say so. Nothing on a picture may claim what the documents don't.

Their pictures and the list of them go into `docs/design/screens/public-site/`; the backlog waits for its `README.md`. What moves, with times and curves, goes into `docs/spec/public-site/look.md`.

## Record and finish

`docs/design/README.md`, with `Status: Approved`, is the map: the design's link and version, DTF's version, what is made up, and every other document and folder there. The screenshots, exported from the design, go into `docs/design/screens/<group of pages>/`, each named in the table of its folder's `README.md`. `components.md` has each new component with the DTF parts it is made from, `departures.md` every deviation with its reason, `sizes.md` what was measured, `review.md` the scores. `make spec-check` refuses a picture without an entry.

Contrast, colour that carries meaning alone, and target size are the only reasons to deviate; make the smallest change, with another DTF token before a new colour. Nothing of DTF's own identity goes into the repository: no name, logo, illustration, font file, icon path or bundle.

Run `make verify`, mark the pull request ready, and name the three choices the owner should look at most closely. Merging is the owner's approval. End with `Status: DONE`.
