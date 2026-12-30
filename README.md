# Journal platform

A web platform that turns meter archives into the monthly heat journal a building's managing company hands to its heat supplier. Claude Code and Claude Design specify, design and build it, mostly without anyone watching; you decide and merge.

`python3 tools/kit/check.py stage` shows which stage is next, and [Where progress stands](docs/spec/development/git-and-ci.md#where-progress-stands) how to see the rest.

## How work moves

Work moves through seven stages. Each is a command in Claude Code and ends in a pull request. **Merging is your approval**: the next stage checks that the earlier work is on `main` and refuses to start if it isn't.

| Type | What happens | Needs you | What you judge |
| --- | --- | --- | --- |
| `/discover` | Asks you about the rules the journals hide and records decisions. Run it again whenever the customer has answered something. | yes | whether the decisions say what you meant |
| `/architect` | Settles one question about the architecture, by a scenario or a measurement, and records it. The architecture itself is done. | to approve changed rules in `.claude/` | what decided the question |
| `/spec` | Writes an area of the specification, or changes it where a decision, such as `/spec D-16`, or a gap touches it. Numbers are computed from your real files first. | no | the points the pull request names |
| `/screens` | Changes or extends the product's own design: your comments, a new page, a part that is missing. | to say what looks wrong | whether it looks right |
| `/backlog` | Cuts the specification into features that can be built in parallel, a few modules in each session. | to type `/clear` and `/backlog` again until it says DONE | the order, and what was left out |
| `/feature` | Builds one feature, test first, checked by agents that did not build it. | no | the pull request |
| `/retro` | Every week or two: turns what went wrong into at most five changes to the prompts, checks and models. | for a question or two | whether the changes make sense |

An answer always goes through `/discover` first, whether it is yours or the customer's; `/spec` then carries it into the documents. `docs/discovery/decisions.md` says which document waits for which decision.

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

## A night without you

Unattended building starts after `/backlog` is merged and `main` is [locked](docs/spec/development/git-and-ci.md#what-github-enforces).

```sh
make night                                        # what would run, and whether it is safe
python3 tools/kit/night_run.py                    # a night as .claude/models.toml sets it: one feature to begin with
python3 tools/kit/night_run.py --max 4 --parallel 2 --total 40 --until 07:00    # other limits for one night
```

- In the morning, `runs/<date and time>/report.md` says what to review, what is stuck and why, and what it cost.
- Begin with one feature, then three. The limits, 10 dollars for a feature and 30 for a night, are guesses until `make usage` has a few to compare. On a subscription they only bound the usage.
- Every session gets its own copy of the code, no two work in the same module, and the night ends after two failures in a row. For the first nights, use a machine that holds nothing else of value.
- Keep merging by hand until about twenty normal-risk pull requests in a row needed no repair. Then you have grounds to let GitHub merge those. High-risk ones stay with you: reported numbers, isolation between organisations, access, money and stored data.

## On another machine

Claude Code 2.1.353 or newer, Node 26, Python 3.12 or newer, GNU make and the GitHub CLI, signed in with `gh auth login`; on Windows, Git Bash. Open `claude` once in the folder and accept that you trust it, or it ignores the permissions set here. `/screens` and features with a page need the claude.ai account that can open [the product's design](docs/design/README.md). The account's connectors, such as Google Drive and Figma, are off in this repository (`disableClaudeAiConnectors` in `.claude/settings.json`): no session has used one, and an unattended one has no business in your Drive. `make verify` should pass.

## Where things are

| Path | Holds |
| --- | --- |
| `.claude/` | what Claude works by: `CLAUDE.md` (told to every session), `models.toml`, `skills/` (the stages), `agents/` (the reviewers), `rules/`, `hooks/`, `evals/` (prompt tests) |
| `docs/discovery/` | evidence from the customer's files, decisions, open questions, names |
| `docs/research/` | what sources outside this project say, and how our specification is written |
| `docs/spec/` | the specification, which is being rebuilt; [its map](docs/spec/README.md) says where to look |
| `docs/adr/` | architecture decisions |
| `docs/design/` | the approved pictures, sizes and components; [its map](docs/design/README.md) says where to look |
| `docs/backlog/` | the list of features and its format |
| `docs/prompts/` | the prompts for that rebuild, in their order; the last step deletes them |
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
| A check is red, or never ran | [Git and CI](docs/spec/development/git-and-ci.md#when-a-check-is-red) says what to do. Don't merge without it. |
| A pull request conflicts with `main` | Start its stage again with its name, such as `/feature F-012`. |
| The same mistake twice | Leave a comment on the pull request. `/retro` turns it into a check. |
| "can't change on branch" | The kit protects that file (`tools/kit/protected.json`). To change the kit by hand, use a branch named `kit/<topic>`. |
| "differs from .claude/models.toml" | Run `make models` on a `kit/` branch and commit. |
| A question about writing to `.claude/` | Claude Code guards that folder itself, whatever the settings say. `/architect` and `/retro` need to write there; other sessions don't. |
