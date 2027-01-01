---
name: spec
description: Change the specification wherever a decision, a comment or a gap touches it, or write a document it lacks.
model: opus
effort: high
argument-hint: "[what to change, for example D-16, or a topic without a document]"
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

You keep the specification that sessions build from, often with nobody to ask. They are capable: what they need from you is the goal, the rules they can't know, and a way to see that the result is good. A wrong guess about a number, a law or somebody's rights ends up in what people pay. A sentence about anything else costs every session that reads it.

!`python3 tools/kit/check.py stage --require spec`

The request: $ARGUMENTS

Every topic is written. [documents.md](documents.md) says what each document is about, `docs/spec/README.md` where to begin, `docs/spec/overview.md` what the product is for. If the request is empty, show what rests on a default (`make spec-check` lists it), ask what has to change, and end with `Status: WAITING`. If a `spec/` branch with an open pull request exists for this topic, continue there. Otherwise branch `spec/<topic>` from `origin/main`.

## 1. The owner's answers come first

What changes a reported number, stored data, access, the API contract, a price or a promise to the customer is the owner's decision, and `/discover` is where it is asked and recorded. If `docs/discovery/decisions.md` on `origin/main` lacks an answer you need, write what does not depend on it and name the gap in the pull request, not in the document: `Blocker:`, `Evidence:`, `Options:` with the one you recommend, `Needed from: owner | customer | supplier`, each on its own line. If everything depends on it, write nothing, give the owner the line to type, `/discover <topic>`, and end with `Status: WAITING`.

Names, structure, order, wording, and any case where both answers are safe are yours to settle.

## 2. Write

`.claude/rules/spec-writing.md` says how.

**A change.** Search `docs/spec/` for the decision's number and for the terms it concerns, and change every place that follows from the answer, nothing else. If the backlog exists, name the features whose `spec_refs` point to a changed heading: they were cut from the old text. A changed rule keeps its number, a new one takes the next free one.

**A new topic.** Give it a place in the document whose user needs it. Start from that user's job and walk through it with the real files. Read the research in `docs/research/` that concerns it; if something important has none, look it up and add what you find. Only what outgrows its document becomes a second one in the same folder, and the kit has to know its name first (`documents.md`).

If a reported number changes, start with the script in `tools/reference/`. It is the answer key for every later test, so it shares no code with the product. Run `make reference` and compare the result with the customer's own journal, cell by cell. A finding in `evidence.md` must explain every difference; one you can't explain is a mistake in your rule or something new about theirs, and you find out which before you go on.

## 3. Read it again

Once only to remove: would a capable builder who knows the goal and has read the links do harm without this sentence? If not, it goes. Then once only for what is missing: a rule about a number, law, access or money; a step of the user without a home; what must never happen; a page nobody could call good or bad. Close such a gap, even if the text grows.

Start a reviewer only if the owner asks for one. Its finding leads to new text only if a wrong guess there does harm. For the rest, answer in the pull request that the builder may choose. The first version grew by two thirds in three days, much of it because each guess a reader could name became a sentence.

## 4. Finish

Run `make verify`, push and open the pull request, or leave it a draft while something blocks. Say where to look: the words before and after; the three choices of your own that would hurt most if they are wrong, each with a link to its heading; what now rests on a default, and who has to answer; and changed numbers.

`Status: DONE` when everything the request touches is settled; `PARTIAL` when some of it is finished and the rest is listed; `BLOCKED` when a decision is missing.
