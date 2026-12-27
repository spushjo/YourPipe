# Journal platform

A web platform that turns meter archives into the monthly heat journal a building's managing company hands to its heat supplier. Claude Code and Claude Design specify, design and build it, mostly without anyone watching; you decide and merge.

There is no product code yet. New here? [Set up once](docs/setup/first-steps.md). The architecture is settled; next comes `/spec`.

## How work moves

Work moves through seven stages. Each is a command in Claude Code and ends in a pull request. **Merging is your approval**: the next stage checks that the earlier work is on `main` and refuses to start if it isn't.

| Type | What happens | Needs you | What you judge |
| --- | --- | --- | --- |
| `/discover` | Asks you about the rules the journals hide and records decisions. Run it again whenever the customer has answered something. | yes | whether the decisions say what you meant |
| `/architect` | Settles one question about the architecture, by a scenario or a measurement, and records it. The architecture itself is done. | to approve changed rules in `.claude/` | what decided the question |
| `/spec` | Asks you everything that is still open and shows you one page on the product. Then it writes all twelve documents in the same session and has them reviewed. Numbers are computed from your real files first. Run it again with a decision, such as `/spec D-16`, when an answer changes. | at the start | the page on the product, and the points the pull request names |
| `/screens` | Designs two screens on DTF, waits for you, then designs the rest. | between the rounds | whether the two screens look right |
| `/backlog` | Cuts the specification into features that can be built in parallel. | no | the order, and what was left out |
| `/feature` | Builds one feature, test first, checked by agents that did not build it. | no | the pull request |
| `/retro` | Every week or two: turns what went wrong into at most five changes to the prompts, checks and models. | for a question or two | whether the changes make sense |

`/spec` asks what is open itself; use `/discover` when the customer has answered something or sent new files. `docs/discovery/decisions.md` says which document waits for which decision. `python3 tools/kit/check.py stage` shows where you are.

## Which model does what

[`.claude/models.toml`](.claude/models.toml) decides it: model and effort for every stage, for features by risk, and for each reviewer, plus the limits of a night. To change something:

1. On a branch `kit/<topic>`, edit the file and run `make models`. It copies the choices to where Claude Code reads them and shows the result.
2. Commit and merge. `make verify` fails while the copies differ from the file.
3. After ten runs or more, compare with `make usage`: cost per finished feature, by model, and where the money went.

To try a model for one night without changing anything: `python3 tools/kit/night_run.py --model sonnet`.

Start longer stages with `make start RUN=spec`. That opens Claude Code with the right model and effort for the whole session. If you type `/spec` in a session that is already open, Claude Code uses the stage's choice for the first turn only, then goes back to `[default]`, or to what you picked with `/model` and `/effort` in that session.

## Commands

| Command | Does |
| --- | --- |
| `make verify` | the gate before every pull request; CI runs the same |
| `make models`, `make usage` | apply the model settings; show what they cost |
| `make start RUN=spec` | open a stage with its model |
| `make night` | show what an unattended run would do now |
| `make github-check` | show whether GitHub protects `main` and keeps the repository private |
| `make help` | list the rest |

## Where things are

| Path | Holds |
| --- | --- |
| `.claude/` | what Claude works by: `CLAUDE.md` (told to every session), `models.toml`, `skills/` (the stages), `agents/` (the reviewers), `rules/`, `hooks/`, `evals/` (prompt tests) |
| `docs/discovery/` | evidence from the customer's files, decisions, open questions, names |
| `docs/spec/`, `docs/adr/`, `docs/design/` | specification, architecture decisions, approved screens; written by the stages |
| `docs/backlog/` | the list of features and its format |
| `docs/setup/` | first steps, how the prompts were made, what comes from WTrain |
| `tools/kit/` | the checks, the night runner, the model settings tool |
| `backend/`, `frontend/`, `deploy/`, `tests/` | the product, once it is being built |
| `REVIEW.md` | what a code review must catch. Claude's review looks for it in the root only. |

Nothing else belongs in the root. `make verify` and a hook refuse new entries; the list is in `tools/kit/protected.json`.

## When something goes wrong

| What you see | What to do |
| --- | --- |
| `GATE CLOSED` | It names what is missing. Merge that pull request, or answer the open decision with `/discover`. |
| `Status: BLOCKED` | Answer the line "Needed from" in the pull request, then start the same stage again with its name. |
| A session goes the wrong way | Press Esc and correct it. After the second time, type `/clear` and start again with a better sentence. |
| A check is red, or never ran | [Git and CI](docs/spec/git-and-ci.md#when-a-check-is-red) says what to do. Don't merge without it. |
| A pull request conflicts with `main` | Start its stage again with its name, such as `/feature F-012`. |
| The same mistake twice | Leave a comment on the pull request. `/retro` turns it into a check. |
| "can't change on branch" | The kit protects that file (`tools/kit/protected.json`). To change the kit by hand, use a branch named `kit/<topic>`. |
| "differs from .claude/models.toml" | Run `make models` on a `kit/` branch and commit. |
| A question about writing to `.claude/` | Claude Code guards that folder itself, whatever the settings say. `/architect` and `/retro` need to write there; other sessions don't. |
