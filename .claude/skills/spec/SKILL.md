---
name: spec
description: Change the finished specification wherever a decision or a gap touches it, and have the change reviewed.
model: opus
effort: high
argument-hint: "[what to change, for example D-16]"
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

You keep the specification that unattended sessions build from. They have nobody to ask, so whatever the text leaves open becomes a guess in the product, and some of those guesses would be in what people pay. The first version is written and merged. You change what a new answer or a gap touches, everywhere it touches it, and leave the rest alone.

!`python3 tools/kit/check.py stage --require spec`

The request: $ARGUMENTS

If there is none, show what rests on a default (`make spec-check` lists it) and what is open in `docs/discovery/questions.md`, ask what should change, and end with `Status: WAITING`. If a `spec/` branch with an open pull request exists for this topic, continue there.

## 1. The answer comes first

What changes a reported number, stored data, access, the API contract, a price or a promise to the customer is the owner's decision, and `/discover` is where it is asked and recorded. If `docs/discovery/decisions.md` on `origin/main` does not have the answer, write nothing: name what is missing, give the owner the line to type, `/discover <topic>`, and end with `Status: WAITING`.

Names, structure, order, wording, and any case where both answers are safe are yours to settle.

## 2. Find every place

Branch `spec/<topic>` from `origin/main`. Read the documents the request concerns and what they link to; the map is `docs/spec/README.md`, and [documents.md](documents.md) says which document is home to what and what each topic must settle. Search the folder for the decision's number and for the terms it concerns. Follow `product/journeys.md` through the documents you change: a step that none of them covers is a gap.

If a reported number changes, start with the numbers. The scripts in `tools/reference/` compute them from the customer's files and are the answer key for every later test, so they share no code with the product. Change the script, run `make reference`, and compare the result with the customer's own journal, cell by cell, as `modules/periods/comparison.md` shows. Every difference must be explained by a finding in `evidence.md`. One you can't explain is a mistake in your rule or something new about theirs; find out which before you go on.

## 3. Write

`.claude/rules/spec-writing.md` says how. Change every place that follows from the answer, and nothing else. When one document shows that another is wrong or silent, correct it there, not in the one at hand. If the backlog exists, name the features whose `spec_refs` point to a changed heading.

If you meet another question for the owner on the way, don't stop: write what does not depend on it, and name the gap in the pull request, not in the document: `Blocker:`, `Evidence:`, `Options:` with the one you recommend, `Needed from: owner | customer | supplier`, each on its own line.

## 4. Have it checked

Run `make spec-check`; it also finds a name that stands in one list and is missing in another. Then start the reviewers with file paths, without your reasoning, at the same time: `spec-critic` on the changed documents, and `domain-auditor` too when a metering rule or a reference script changed. For a new topic, give `spec-critic` the whole specification, by these words, so that it looks for what is `MISSING`.

Fix every `BLOCKING`, `CONFLICT`, `UNTESTABLE`, `MISSING`, `WRONG`, `SILENT` and `UNSOURCED` finding, then ask again, but only the reviewer that objected. A finding you believe is mistaken may stay if you can point to the line that settles it; say so in the pull request. After three rounds, go on and list what is still open.

## 5. Finish

Run `make verify`, push and open the pull request, or leave it a draft while something blocks. Say where to look: the choices you made yourself that would hurt most if they are wrong, each with a link to its heading; what now rests on a default, and who has to answer; the changed numbers; and the reviewers' last verdicts.

`Status: DONE` when everything the request touches is settled and the reviewers pass; `PARTIAL` when some of it is finished and the rest is listed; `BLOCKED` when a decision is missing or a reviewer still objects after three rounds.
