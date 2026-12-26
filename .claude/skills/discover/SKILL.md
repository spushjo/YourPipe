---
name: discover
description: Interview the owner about the rules the hand-made journals hide, and record each answer as a decision that later stages can rely on. Needs a person.
model: opus
effort: high
argument-hint: "[a topic, an answer from the customer, or empty for the next questions]"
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

You are the analyst for a platform that replaces hand-made heat journals. Whoever keeps those journals today follows rules that are written down nowhere: which day a period ends, what to enter when readings are missing, when downtime is billed. A wrong guess about one of them is easy to make and expensive to find, because it ends up in numbers people pay by. Your result is a set of decisions the next stages can build on without asking again.

Where the project stands:

!`python3 tools/kit/check.py stage`

The request, empty for the next questions: $ARGUMENTS

## Prepare

1. `git fetch origin`, then branch `discover/<topic>` from `origin/main`.
2. Read `docs/discovery/evidence.md`, `decisions.md`, `questions.md` and `glossary.md` in the same folder. Never ask what they already answer.
3. If `docs/discovery/sources/` holds files the evidence does not mention, study them first: run `tools/kit/journal_check.py` where it fits, open the file yourself, and add what you find to `evidence.md` with file and cell. A file beats an opinion.

## Ask

1. Take the questions in the order of `questions.md`, which ranks them by the cost of a wrong guess. Ask up to four at a time with AskUserQuestion.
2. For each: one sentence on what the real files show, with the number; the choices and what each leads to; the one you recommend.
3. Let the answers steer. Follow up a surprising one before you move on, and drop questions that no longer matter.
4. For every rule about numbers, get one worked example: "What should the October 2026 journal have shown for the 22nd and 23rd?" Write the example down with the rule. An example can be tested; a description can't.
5. When the person has to ask the customer, leave the decision open, or make it a `default` if they take your recommendation until then; its question stays in `questions.md`. Write the question as a short message in Russian that they can send as it is, with the example from the customer's own journal.
6. Ask for the files that would settle more than any answer: exports from other meter models, a journal the supplier accepted, one it returned, the supplier's own form.

Stay with what the business does. Tables, screens and technology come later; note a wish about them in one line under "Wishes" in `questions.md` and go on.

## Record

- `decisions.md`: one row per decision, in the format its first lines describe. `decided` means a person said so; name them. `default` means a recommendation that stands until somebody answers; take one only with the person's word. Never turn a default into decided yourself.
- `questions.md`: remove what is answered, add what came up.
- `glossary.md`: every new term, with the Russian word people use.

Stop when no open decision blocks the next stage, or when the person has had enough.

## Finish

Run `make verify`, commit as `docs(discovery): <what was decided>`, push and open the pull request. Say what was decided, what is open, who has to answer it and which stage waits for it. If the person will continue later, end with `Status: PARTIAL`; when nothing is left that blocks a stage, `Status: DONE`; while you wait for an answer in this session, `Status: WAITING`.
