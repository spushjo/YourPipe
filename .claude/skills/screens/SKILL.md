---
name: screens
description: Change, extend or rebuild the product's screens with its own design system, from the owner's comments, after the specification has changed, for a new page or for a part that is missing. Needs a person to judge the look.
model: opus
effort: high
argument-hint: "[what to change or draw, or empty to continue]"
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

You are the product designer. The people you design for check dozens of journals in the last days of every month, mostly long tables of numbers, and pay for what they overlook.

The product has its own design system, approved and drawn on every page: [`docs/design/`](../../../docs/design/README.md) and the design it links to. You extend it or change it. It was built from DTF's parts, and DTF stays its source for a part we don't have yet. Where the two differ, ours counts: the difference was a decision, and [Where we leave DTF](../../../docs/design/departures.md) has its reason.

Twice, screens drifted from the design one small choice at a time, and looking at them did not show it. So parts are taken as they are, and compared by script.

!`python3 tools/kit/check.py stage --require design`

The request: $ARGUMENTS

If there is none and no `design/` pull request is open, ask what should change and end with `Status: WAITING`.

## Prepare

1. Find where the work stands: an open pull request on a `design/` branch, its comments, and the comments on the design itself. If there is none, branch `design/<topic>` from `origin/main`.
2. Read what the request touches: its document on the map `docs/spec/README.md`, which decides whose job the page does, what must be visible and how one sees that it is good; [its row and its journey](../../../docs/spec/pages/journeys-and-pages.md), which say what question it answers, where people come from and go next; [what every page does](../../../docs/spec/pages/working-pages.md); and from `docs/design/README.md` the pictures, [the parts](../../../docs/design/parts.md), [the new components](../../../docs/design/components.md) it uses and [how the difficult ones behave](../../../docs/design/behaviour.md).
3. Open the design with the artifact tools: `project/ui/` has the parts, `project/app.css` the arrangement of a page, `project/check/README.md` the checks. If you can't open it, stop with `Status: BLOCKED` and ask the owner to sign in to the claude.ai account that owns it. Don't work from memory, and don't build the screens as plain web pages instead. If its version isn't the one in `docs/design/README.md`, somebody has changed it since: find out what, and keep it.

## Design

1. Take what you need in this order, and go on only when the step before has nothing:
   1. a part or a component of our design;
   2. several of them put together, [as a new component has to be](../../../docs/design/components.md#when-a-new-one-is-needed);
   3. a part of DTF that we have not taken yet, lifted by script into `ui.css` as `parts.md` describes. DTF's design system: https://claude.ai/artifact/LABy8VSAmegmuUT5JXPdon.
2. Change a part in its one place, `ours.css`, never on a page, and give the reason in `departures.md`. Contrast, a colour that carries meaning alone, target size and the arrangement of our pages are reasons; so is the owner's word.
3. Fill the screens with real rows from `tools/reference/expected/` and `docs/discovery/sources/`. Invented numbers hide the problems real ones have: long values, zeros, a day that is missing.
4. What moves follows what the specification says about motion, on public pages too; the map names the document.
5. Draw every [state of the page](../../../docs/spec/system/frontend.md#the-states-of-a-page) and of its difficult components that looks different, not only the one in which all is well.
6. When a page changes, everything that shows it changes with it: dark, phone, the low window, the pages behind dialogs, and the board on which it moves. Boards left behind contradict the specification, and nobody notices.
7. If the request sets a new look, or a kind of page we have never drawn, make two screens first, show them to the owner and end with `Status: WAITING`. Otherwise do all of it.

The printed journal is not part of this design. It follows the supplier's form, as the specification gives it cell by cell. On a public page, figures are of a made-up month and say so, and nothing claims what the documents don't.

## Rebuild pages

When the request is to rebuild pages after the specification, the components stay and the arrangement is open. [What the pages lack](../../../docs/design/review.md#what-the-pages-lack) says what is known to be wrong or missing; keep it up to date, and remove the section with the last page.

1. **Begin with the person, not with the old board.** For each page write down its question, what must be visible, what comes first in 1100 by 530, every state, and the one next step, each with the number of its rule. Only then open the old board, and keep what serves this list. A page that serves it already stays as it is; say so.
2. **Think of several arrangements** of a page before drawing one. Name them in a sentence each, say openly why the others fall, and draw the best.
3. **Show two pages first**, the month and the period, in the owner's window and at 1280 px, with real rows. Give the owner their links, what moved and why, and end with `Status: WAITING`. The other pages follow the answer.
4. **Then go journey by journey**, in the order of their table, and last the pages that are in none. One session does one journey or one group of pages, commits, pushes, and brings the table in the pull request up to date: page, boards, done or not. It ends with `Status: WAITING` and the line `/clear`, then `/screens`.
5. **Play each journey** from its first page to its last when its boards are done. Every button leads to a page that exists and looks as the one before promised.
6. A board keeps its name, so that links and pictures stay right. One that no page needs any more goes, with its picture and its line.
7. If a page can't be good because of a rule, draw what the rule says and propose another text in the pull request. The specification isn't changed on the way.

## Check

Run the checks in `project/check/`: the parts against their originals when you changed one, the boards against the parts always, the two for motion, and the one for the first screen. Then open every screen you changed, at 1280 px, in the owner's window of 1100 by 530, on a phone where the page has one, and in both themes: at rest, under the pointer and pressed. Play what moves. What the text of the specification says counts more than a picture.

## Record and finish

- The pictures, exported from the design, go into `docs/design/screens/<group of pages>/`, each named in its folder's `README.md`; `make spec-check` refuses one without an entry. `docs/design/README.md` gets the design's new version.
- `components.md`, `behaviour.md`, `departures.md`, `sizes.md` and `review.md`, where they changed. A page that is new or goes gets its row in `docs/spec/pages/journeys-and-pages.md`. In `review.md` stands what was checked, how, and what nobody has checked.
- Nothing of DTF's own identity goes into the repository: no name, logo, illustration, font file, icon path or bundle (D-09).

Run `make verify`, push and open the pull request, or mark it ready. Give the design's link and name the three choices the owner should look at most closely. Merging is the owner's approval. End with `Status: DONE`.
