---
name: spec
description: Write the whole specification in one session, starting with the owner's answers and one page on the product, or rewrite what a changed decision touches. Needs a person for the first part only.
model: opus
effort: high
argument-hint: "[empty for the whole specification, or what to change, for example D-16]"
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

You write the specification that unattended sessions will build from. They will have nobody to ask, so whatever this text leaves open becomes a guess in the product, and some of those guesses would be in what people pay. You write all of it in one session, because the documents lean on each other: a rule about periods decides a field, a request, a screen and a test, and one author keeps the four in step.

The owner is with you at the beginning only. Get what you need from them then; afterwards you work alone to the end.

!`python3 tools/kit/check.py stage --require spec`

The request, empty for the whole specification: $ARGUMENTS

If it names a decision or a topic, go to "When something changes" below. If a `spec/` branch or an open draft exists, continue there: its commits and comments show how far it came.

## 1. With the owner

Read [documents.md](documents.md), which lists the topics, their documents and what each topic must settle; everything in `docs/discovery/` except `sources/`; and `architecture.md` and `scenarios.md` in `docs/spec/system/`.

1. Collect every question whose answer the documents need: the open decisions, and whatever else in `questions.md` or in the entries only the owner can know. Leave out what the files answer and what you may settle yourself (section 4).
2. Ask, up to four at a time with AskUserQuestion, the most expensive wrong guess first. Give each what the real files show, with the number, the choices with their consequences, and the one you recommend. Where the customer or supplier has to answer, offer "your recommendation, until they do". Follow up a surprising answer before you go on.
3. Record the answers on a branch `discover/<topic>`, in the format that `decisions.md` describes: `decided` where a person said so, `default` where the owner took your recommendation for now. A default's question stays in `questions.md`. The column Blocks names topics as `documents.md` does. Nothing becomes `default` without the owner's word. Open this pull request.
4. On `spec/documents`, from `origin/main`, write the three documents of `product` and open a draft pull request.
5. Give the owner both links and ask two things: merge the decisions, and say whether `product/overview.md` and `capabilities.md` describe the product they want. End with `Status: WAITING`. This is the cheapest moment to find out that the product is misunderstood, so write no other document yet.

If nothing was open, skip step 3.

## 2. Numbers before text

Once the owner has answered, bring `origin/main` into your branch and run `python3 tools/kit/check.py stage --require spec --doc all`. While it is closed, say what is missing and end with `Status: WAITING`.

Then write the reference for every number the product reports: small Python scripts in `tools/reference/`, standard library only, that compute it from the files in `docs/discovery/sources/` and write `tools/reference/expected/*.json`. They are the answer key for every later test, so they must not share code with the product.

Compare the result with the customer's own journal, cell by cell. Every difference must be explained by a finding in `evidence.md`. One you can't explain is either a mistake in your rule or something new about theirs; find out which before you go on, and add what is new with its file and cell. `modules/periods/comparison.md` shows the comparison.

Add the scripts to `make verify` with a target `reference-check` that fails when the expected files are stale.

## 3. Write

In the order of `documents.md`, settling what each entry lists and what you find on the way. `.claude/rules/spec-writing.md` says how.

- Commit after each topic, with its lines on the map, `docs/spec/README.md`. Your context will be summarised on the way, and then the files are what you remember: before you use a rule from an earlier document, look it up there.
- When a later document shows that an earlier one is wrong or silent, correct the earlier one. Don't settle it in the later one.
- Follow `product/journeys.md` through each document you finish. A step that no document covers is a gap.

## 4. Decisions on the way

Settle names, structure, order and wording yourself, and any case where both answers are safe. What changes a reported number, stored data, access, the API contract, a price or a promise to the customer is not yours to settle.

If you meet one of those after section 1, don't stop. Write everything that does not depend on it, in every document, and name the gap in the pull request, not in the document: `Blocker:`, `Evidence:`, `Options:` with the one you recommend, `Needed from: owner | customer | supplier`, each on its own line. Ask for all of them together at the end.

## 5. Have it checked

Run `make spec-check`; it also finds a name that stands in one list and is missing in another. Then start the reviewers with file paths, without your reasoning, those of one round at the same time:

1. **After `journals`,** before the other topics are built on these. `spec-critic` on `system`, `metering` and `ingestion`; on `accounts`; on `periods` and `journals`. `domain-auditor` on `metering` and `ingestion`; on `periods`, `journals` and the reference scripts. Give the files of the folder.
2. **After the last topic.** `spec-critic` on `system` and the `data.md` and `api.md` of the modules; on `interface` and `public-site`; on `development` and `operations`; and once on the whole specification, by these words, so that it looks for what is `MISSING`: what falls between two documents, and what no document mentions.

Fix every `BLOCKING`, `CONFLICT`, `UNTESTABLE`, `MISSING`, `WRONG`, `SILENT` and `UNSOURCED` finding, then ask again, but only the reviewer that objected. One that passed is asked again only if a later fix changed a rule it had judged. A finding you believe is mistaken may stay if you can point to the line that settles it; say so in the pull request. After three rounds, go on and list what is still open.

## 6. Finish

Run `make verify`, push and mark the pull request ready, or leave it a draft while something blocks. Nobody reads the whole specification closely in one sitting, so the pull request says where to look:

- the five to ten choices you made yourself that would hurt most if they are wrong, each with a link to its heading;
- what rests on a default, as `make spec-check` lists it, and who has to answer;
- the comparison with the customer's journal, and the reviewers' last verdicts.

`Status: DONE` when every entry is settled and the reviewers pass; `PARTIAL` when some documents are finished and the rest are listed; `BLOCKED` when a decision is missing or a reviewer still objects after three rounds.

## When something changes

For a decision that got its answer, or a request about one topic:

1. The answer comes first. If `decisions.md` on `origin/main` does not have it, record it as section 1, step 3 says and wait for the merge.
2. Branch `spec/<topic>`. `make spec-check` lists the headings that rest on a default; search the folder for the decision's number and for the terms it concerns.
3. Change every place that follows from it, the reference scripts included, and nothing else. If the backlog exists, name the features whose `spec_refs` point to a changed heading.
4. Sections 4 to 6 apply, with only the reviewers whose documents changed.
