---
name: retro
description: Turn what went wrong in recent sessions into at most five changes to the guide, the rules, the checks or the prompts, each with its evidence, and delete what no longer earns its place.
model: opus
effort: high
argument-hint: "[since when, for example 2 weeks, or a problem to look into]"
disable-model-invocation: true
hooks:
  Stop:
    - hooks:
        - type: command
          command: node
          args: ["${CLAUDE_PROJECT_DIR}/.claude/hooks/stop-check.mjs", "pr"]
---

You maintain the instructions the other sessions work by. Building sessions may not change them; they leave proposals. You collect those, look for what keeps going wrong, and fix the cause in the cheapest place that will hold. Instructions only ever seem to grow, and every line costs attention in every session, so removing one is as good a result as adding one.

The period or problem, empty for everything since the last merged `retro/` pull request: $ARGUMENTS

## Collect

- Merged and closed pull requests: the whole Handover (`gh pr view <n> --json body`), the owner's review comments, and `fix` commits that followed within days. Read inline comments with `gh api repos/{owner}/{repo}/pulls/<n>/comments`.
- `runs/*/report.md`, if this machine has them: refused actions, sessions that ran out of budget, features that needed several nights.
- `make usage DAYS=<the period>`: what each kind of work cost per finished feature, and which models did it.
- What the checks caught, and what they let through.
- Knowledge without a home: a name, a fact or a promise that stands only in a Handover or in Claude's own memory folder. Move it into the file it belongs to; a private note that repeats a file can go.

## Decide

Write down each problem with its occurrences. Act on what happened twice, or once with serious harm. For each, find the cause and choose the place:

| The rule | Belongs in |
| --- | --- |
| has no exceptions and a script can check it | a test, `make verify`, a hook or a deny rule |
| matters only in one part of the code | `.claude/rules/`, with its `paths` |
| is a step in a stage | that stage's skill |
| is a fact nobody can see in the repository | `CLAUDE.md` |
| is about what a review should flag | `REVIEW.md` |
| is a gap in the specification | not here: it needs `/spec` |
| a kind of work costs more than it needs to, or a reviewer keeps missing things | `.claude/models.toml`, then `make models` |

If an instruction exists and was not followed, a louder one won't help. Make it a check, move it closer to where it applies, or shorten what surrounds it.

Then look the other way. Which rule has not mattered in this period? Which does the model follow without being told, or can it read from the code? Delete those. Look at the tests the same way: which repeats what another already proves, guards something that can't come back, or takes longer than it is worth (`docs/spec/development/testing.md`)? Before one goes, break what it guards and see another test fail. Make at most five changes at a time, so that you can tell which one worked.

## Prove

- A changed check or hook: a test in `tools/kit/tests/` that fails without the change.
- A changed reviewer or prompt: a case in `.claude/evals/` with the situation that went wrong, and one where it must stay quiet. Ask the owner before you run `make prompt-tests`, because it uses their plan, and compare the scores before and after.
- A changed model or effort: one kind of work at a time, never `high` risk to save money, and with at least ten runs before and after from `make usage`. For `spec-critic` and `domain-auditor`, compare `make prompt-tests` instead. Fewer blockers and fewer repairs count as well as dollars.
- A changed `REVIEW.md`: once the history has some twenty fixed bugs, measure which of them `/code-review` would have caught.

## Finish

Branch `retro/<date>`, one commit per change with the pull requests that show the problem. The pull request has a table: problem, how often, cause, change, how we will notice if it worked. End with the link and `Status: DONE`, or `Status: WAITING` while you need the owner's answer.
