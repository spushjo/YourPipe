# Journal platform

A web platform that turns meter archives into the monthly heat journal a building's managing company hands to its heat supplier. Claude Code and Claude Design specify, design and build it, mostly without anyone watching; you decide and merge.

`python3 tools/kit/check.py stage` shows which stage is next, and [Where progress stands](docs/spec/development/git-and-ci.md#where-progress-stands) how to see the rest.

## How work moves

Work moves through seven stages. Each is a command in Claude Code and ends in a pull request. **Merging into `main` is your approval**: the next stage checks that the earlier work is on `main` and refuses to start if it isn't.

| Type | What happens | Needs you | What you judge |
| --- | --- | --- | --- |
| `/discover` | Asks you about the rules the journals hide and records decisions. Run it again whenever the customer has answered something. | yes | whether the decisions say what you meant |
| `/architect` | Settles one question about the architecture, by a scenario or a measurement, and records it. The architecture itself is done. | to approve changed rules in `.claude/` | what decided the question |
| `/spec` | Changes the specification where a decision, such as `/spec D-16`, a comment or a gap touches it. It is written; numbers are computed from your real files first. | no | the points the pull request names |
| `/screens` | Changes or extends the product's own design: your comments, a new page, a part that is missing. | to say what looks wrong | whether it looks right |
| `/backlog` | Cuts the specification into features that can be built in parallel, a topic or two in each session. | to type `/clear` and `/backlog` again until it says DONE | the order, and what was left out |
| `/feature` | Builds one feature, test first, checked by agents that did not build it. The [night runner](#building-without-you) starts it for you, one after the other. | no | the milestone, by trying it |
| `/retro` | Every week or two: turns what went wrong into at most five changes to the prompts, checks and models. | for a question or two | whether the changes make sense |

An answer always goes through `/discover` first, whether it is yours or the customer's; `/spec` then carries it into the documents. `docs/discovery/decisions.md` says which document waits for which decision.

## Which model does what

[`.claude/models.toml`](.claude/models.toml) decides it: model and effort for every stage, for features by risk, and for each reviewer, plus the limits of a run. To change something:

1. On a branch `kit/<topic>`, edit the file and run `make models`. It copies the choices to where Claude Code reads them and shows the result.
2. Commit and merge. `make verify` fails while the copies differ from the file.
3. After ten runs or more, compare with `make usage`: cost per finished feature, by model, and where the money went.

To try a model for one run without changing anything: `python3 tools/kit/night_run.py --model sonnet`.

Start longer stages with `make start RUN=spec`. That opens Claude Code with the right model and effort for the whole session. If you type `/spec` in a session that is already open, Claude Code uses the stage's choice for the first turn only, then goes back to `[default]`, or to what you picked with `/model` and `/effort` in that session.

## Commands

| Command | Does |
| --- | --- |
| `make deps` | once in a fresh clone: installs the packages and switches on the commit hooks |
| `make verify` | the gate before every pull request; CI runs the same |
| `make models`, `make usage` | apply the model settings; show what they cost |
| `make start RUN=spec` | open a stage with its model |
| `make night` | show what the night runner would do now, and change nothing |
| `make github-check` | show whether GitHub protects `main` and keeps the repository private |
| `make help` | list the rest |

## Building without you

The night runner builds the features of a milestone one after the other and collects them on a branch of their own, `milestone/M0`. You try the finished milestone and merge it: about ten merges instead of 400. [How it decides what goes in](docs/spec/development/git-and-ci.md#the-path-of-a-change).

**Once, before the first run:** `make github-check` has to find nothing. [What GitHub enforces](docs/spec/development/git-and-ci.md#what-github-enforces) says what to click.

**Start it** in a terminal, in this folder, on a machine that stays awake. Close nothing and use the machine as usual; each session works in a copy of its own.

```sh
make night                                        # changes nothing: what would start, and whether it is safe
python3 tools/kit/night_run.py                    # as .claude/models.toml sets it: one feature
python3 tools/kit/night_run.py --max 20 --parallel 3 --total 150 --until 07:00    # a real night
```

| Option | Means |
| --- | --- |
| `--max 20` | start at most 20 features. What a finished one makes ready follows in the same run |
| `--parallel 3` | three sessions at once, never two in one module |
| `--budget 10`, `--total 150` | most dollars for one session and for the run, by Claude Code's own estimate. On a subscription they only bound the usage |
| `--until 07:00` | start nothing new after this time; what runs is finished |
| `F-012 F-015` | only these |
| `--deliver` | build nothing, and open the milestone's pull request with what is finished |

**Stop it** with Ctrl+C. Nothing is lost that a session has pushed, and the same command goes on from there. It also stops by itself: when the milestone is finished, after three features in a row that didn't get in, or when your plan's limit is reached.

**In the morning** read `runs/<date and time>/report.md`:

- *Try it, and merge*: the milestone is finished. Its pull request lists what to try. Merge it with **"Create a merge commit"**, then start the runner again for the next one.
- *Needs a decision or a look*: a feature was set aside. Write your answer into its pull request and run `python3 tools/kit/night_run.py F-012`. If the answer changes a rule, `/discover` and `/spec` come first.
- Something in the milestone is wrong: `/feature fix: what is wrong`. Merge the pull request it opens; it goes into the milestone too.

Begin with `--max 1`, then 3, and look at `make usage` before a large night: nobody knows yet what a feature costs. The first runs belong on a machine that holds nothing else of value.

## On another machine

Claude Code 2.1.353 or newer, Node 26, Go 1.27, Python 3.12 or newer, GNU make, shellcheck and the GitHub CLI, signed in with `gh auth login`; on Windows, Git Bash. Open `claude` once in the folder and accept that you trust it, or it ignores the permissions set here. `/screens` and features with a page need the claude.ai account that can open [the product's design](docs/design/README.md). The account's connectors, such as Google Drive and Figma, are off in this repository (`disableClaudeAiConnectors` in `.claude/settings.json`): no session has used one, and an unattended one has no business in your Drive. `make verify` should pass.

## Where things are

| Path | Holds |
| --- | --- |
| `.claude/` | what Claude works by: `CLAUDE.md` (told to every session), `models.toml`, `skills/` (the stages), `agents/` (the reviewers), `rules/`, `hooks/`, `evals/` (prompt tests) |
| `docs/discovery/` | evidence from the customer's files, decisions, open questions, names |
| `docs/research/` | what sources outside this project say, and how our specification is written |
| `docs/spec/` | the specification, a folder for each topic; [its contents page](docs/spec/README.md) says where to begin |
| `docs/adr/` | architecture decisions |
| `docs/design/` | the approved pictures, sizes and components; [its map](docs/design/README.md) says where to look |
| `docs/backlog/` | the list of features and its format |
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
