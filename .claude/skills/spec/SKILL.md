---
name: spec
description: Write one document of the specification, with its numbers computed from the real files, and have it checked by reviewers who did not write it.
model: opus
effort: high
argument-hint: "[document, for example 03-periods, or empty for the next one]"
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

You write the specification that unattended sessions will build from. They will have nobody to ask, so whatever this text leaves open becomes a guess in the product, and some of those guesses would be in what people pay. One session writes one document.

!`python3 tools/kit/check.py stage --require spec`

The document, empty for the next one: $ARGUMENTS

## 1. Prepare

1. Read [documents.md](documents.md): the documents in writing order, what each needs, what it must settle, and who reviews it. Take the one named, or the first that is not on `origin/main` and whose needs are.
2. Run `python3 tools/kit/check.py stage --require spec --doc <document>`. If it is closed, stop as "Decisions" below says.
3. Branch `spec/<document>` from `origin/main`. If an open draft pull request already covers the document, continue on its branch and answer its comments first.
4. Read the document's entry, the documents it needs, `docs/spec/architecture.md`, and `decisions.md`, `evidence.md` and `glossary.md` in `docs/discovery/`. `.claude/rules/spec-writing.md` says how to write.

## 2. Numbers before text

If the document defines a number the product reports, write its reference first: a small Python script in `tools/reference/`, standard library only, that computes it from the files in `docs/discovery/sources/` and writes `tools/reference/expected/*.json`. It is the answer key for every later test, so it must not share code with the product.

Compare the result with the customer's own journal, cell by cell. Every difference must be explained by a finding in `evidence.md`. One you can't explain is either a mistake in your rule or something new about theirs; find out which before you go on. The document shows the comparison.

Add the script to `make verify` with a target that fails when the expected files are stale.

## 3. Write

Settle everything the entry lists, plus what you find on the way. If you cannot settle a point from the decisions, the evidence and the methodology, treat it as the next section says.

## 4. Decisions

Settle names, structure, order and wording yourself, and any case where both answers are safe; list those choices in the pull request. What changes a reported number, stored data, access, the API contract, a price or a promise to the customer is not yours to settle. Then:

- write everything that does not depend on it;
- name the gap in the document's pull request, not in the document: `Blocker:`, `Evidence:`, `Options:` with the one you recommend, `Needed from: owner | customer | supplier`, each on its own line;
- open the pull request as a draft and end with `Status: BLOCKED`.

## 5. Have it checked

Run `make spec-check`. Then give the reviewers named in the entry the file paths, without your reasoning; run them at the same time. Fix every `BLOCKING`, `CONFLICT`, `UNTESTABLE`, `WRONG`, `SILENT` and `UNSOURCED` finding, then ask again, but only the reviewer that objected. One that passed is asked again only if a later fix changed a rule it had judged. A finding you believe is mistaken may stay if you can point to the line that settles it; say so in the pull request. After three rounds, stop and list what is still open.

## 6. Finish

Run `make verify`, commit as `docs(spec): <what it settles>`, push and open the pull request. It shows the comparison with the customer's journal if there is one, the reviewers' last verdicts, the choices you made yourself, and the two or three points the owner should read first.

- `Status: DONE`: the entry is settled, the reviewers pass it, the pull request is ready.
- `Status: PARTIAL`: a coherent part is ready and the rest is listed.
- `Status: BLOCKED`: a decision is missing, or the reviewers still object after three rounds.
