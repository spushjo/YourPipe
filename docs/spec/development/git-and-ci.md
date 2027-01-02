# Git and CI

Summary: how a change travels from a branch to `main`, a feature by way of its milestone; where progress stands; names of branches and commits; what a pull request holds, what GitHub enforces, which checks CI runs and when, what a red one asks of a session, and what CI may cost.
Read this when: you want to know how far the work is, you open or repair a pull request, a check is red or never ran, you add a Make target or a CI job, or something that is merged has to be taken back.

The steps of a session are in its skill, the Make targets in [Make targets](repository.md#make-targets), what each test must catch in [Kinds of tests](testing.md#kinds-of-tests), and everything after the merge in [Releasing](../operations/running.md#releasing). A rule without a source is my own choice.

Most of it answers one finding. In [WTrain](../../adr/0006-what-comes-from-wtrain.md), 15 of 59 merged pull requests went in while CI was red, 14 of them for one cause: on 18 December 2026 its jobs had used the 2 000 billed minutes of GitHub's free plan. No job started any more, and 14 pull requests were merged without any check. One broke `main`. It happened here too.

## The path of a change

1. A session branches from `origin/main`, or a milestone, and commits there. Nobody pushes to `main`.
2. `make verify` passes on the last commit, and leaves a record of it.
3. The session pushes, opens the pull request and waits for CI. It reports DONE only when CI has passed on exactly this commit: CI runs on Linux from a clean copy, and finds what a session's own machine hides. A hook looks this up (`check.py ci`).
4. A feature goes into the branch of its milestone, and a script merges it there. Anything else goes into `main`.
5. A person merges into `main` (D-06): a finished milestone after trying it, other work after reading it.
6. The merge builds the images. A person [releases](../operations/running.md#releasing) them.

**A milestone's branch.** One by one, 400 features would wait for the owner, and whatever depends on them too. So they collect on `milestone/M0`, `M1` and so on, and the owner judges the milestone. `tools/kit/night_run.py` does it; no session pushes there.

- It begins as a copy of `main`, and each run first brings in what came to `main` since.
- **A feature goes in when the script has found** that its pull request holds the milestone's newest commit, that `verify` passed on its last one and, for high risk, that the last verdict of the `acceptance-checker` is PASS. A hook keeps that verdict as the checker gave it. The one on `/code-review` is the session's own word.
- A conflict or a red check gets one more session. Then the feature is set aside: its pull request stays open with the reason, what needs it waits, the rest goes on.
- **When all are in, one pull request goes into `main`,** with what to try; `--deliver` sends a part earlier. What the owner finds wrong becomes a `fix/` pull request into the milestone, which the owner merges.

The price: a wrong idea can spread through a milestone before a person sees it.

## Where progress stands

There is no progress file, on purpose: one that every session has to keep is wrong after the first that forgets.

| Question | Where the answer is |
| --- | --- |
| Which stage is next | `python3 tools/kit/check.py stage`. It counts what is on `main` |
| Which features are finished, and which can start | `make backlog-check`, from `passes` in `docs/backlog/feature_list.json`. The pull request that builds a feature also sets its `passes`, so it becomes true with the merge that brings the code, first in the milestone |
| How far the milestone is | `make night`, which also says what would start next |
| What is waiting for the owner | `gh pr list`. A draft waits for an answer, one into `main` for a review |
| What became of one feature | `gh pr list --state all --search "head:feat/F-NNN"`, also after its branch is gone |
| How far a session came that broke off | the commits on its branch |
| What was done, and why | `git log --no-merges origin/main`: one commit for each pull request, with its description |

**Squashing hides the single steps, not the progress.** They stay with the pull request on GitHub, also after its branch is deleted: `gh pr view <number> --json commits`. But git doesn't recognise a squashed branch as merged, and work that goes on there conflicts with its own earlier part. So nobody continues on a merged branch; ask GitHub, not git, whether it was merged.

This holds as long as sessions do three things:

- **Commit after each step that works, and push.** Until then the work exists on one machine only, and whoever goes on after a session that ran out of budget sees nothing of it. A push without a pull request starts no CI.
- **Say in the Handover what remains.** A large feature may take several pull requests. After a part is merged, `passes` is still false and no pull request is open, so the feature looks new. The next session finds the earlier parts as the table says, reads what remains, and goes on in a new branch.
- **Put what lasts into a file.** Only what is unfinished belongs into the Handover.

## Branches

- One branch for one piece of work, however many sessions it takes, from `origin/main`, or for a feature or a fix from the milestone that is being built (`python3 tools/kit/check.py base --new`), never from another open branch. A feature that needs an unmerged one is not ready, and the backlog doesn't offer it.
- The name is `<stage or type>/<topic>`, for a feature `feat/F-NNN-<topic>`. The part before the slash decides which files may change (`tools/kit/protected.json`).
- `spike/` branches are for measuring and are never merged. An ADR that quotes one names its commit.
- GitHub deletes a branch when it is merged.

## Commits

Conventional Commits: `type(scope): what is different now`, at most 72 characters, no full stop. The body says why, if the title doesn't.

- **Types:** `feat`, `fix`, `perf`, `refactor`, `test`, `docs`, `build`, `ci`, `chore`, `revert`.
- **Scopes:** a module's name, or `platform`, `frontend`, `deploy`, `reference`, `spec`, `adr`, `discovery`, `design`, `backlog`, `kit`, `deps`.
- A feature's title ends with its number: `feat(periods): close a period (F-012)`, or `(F-012, part 2)` when it takes several pull requests. After the squash, the title is all that `git log --oneline` shows.

On the branch, commits are a session's own notes, and one in the middle may be red. What stays is one commit for each pull request, so **the pull request's title has to be a good commit title**, and that is what CI checks.

Hooks on the session's machine: `pre-commit` formats and lints the staged files, `commit-msg` checks the title. There is no `pre-push` hook: the record of `make verify` does that job, and a push of unfinished work, to keep it safe, should cost nothing.

## Pull requests

- One feature, one fix or one stage. About 600 changed lines without generated files; a larger feature was cut wrong, and its coherent part comes first.
- The template asks for the evidence, the choices to judge and the Handover. A draft means that a person has to settle something first.
- **Squash, except a milestone.** Each pull request becomes one commit, which passed `make verify`; a milestone brings those of its features along in a merge commit. So `git bisect` works, and one `git revert` takes a feature back. The description becomes the commit's text, and `git log` shows the evidence without GitHub.
- Sessions don't merge, approve or change GitHub's settings. `.claude/settings.json` denies the commands.

## When main has moved

`main` accepts only a branch that contains its newest commit, and so does a milestone; below, `main` stands for both. Two features can each be right and wrong together, for example when one tightens a rule the other relies on, and here such a mistake would end up in what people pay.

- **Merge `origin/main` into the branch; never rebase one that is pushed.** A rebase needs a forced push, which is denied, because it can destroy work that exists nowhere else. The extra merge commit disappears in the squash.
- **No conflict:** whoever merges presses "Update branch" on GitHub and waits for CI. No session is needed.
- **A conflict:** GitHub runs no CI at all while there is one. Start the same stage again with its name, for example `/feature F-012`. The session merges `origin/main`, settles the conflict so that both changes keep their meaning, and runs `make verify`. A generated file is never merged by hand: take either side, then run `make gen`.
- In a milestone the night runner does all this. Each update costs one run of CI. Different modules rarely conflict ([S-07](../system/scenarios.md): none of 14 pairs).

## Taking a merged change back

GitHub's button "Revert" makes a branch that may not change the backlog, so a feature is taken back on a branch `backlog/revert-F-NNN`: `git revert <commit>`, which also sets `passes` to false again. **A migration stays**, even if its code goes. `main` may already have been released, and [migrations only go forward](../../adr/0005-storage-and-migrations.md#decision). A later one removes what nobody uses.

If customers are affected, first [release the older commit](../operations/running.md#releasing), then repair `main`.

## What GitHub enforces

A rule in a prompt holds until a session overlooks it. These hold always. The first five are in `.github/main-ruleset.json`, which the owner imports once.

| Setting | Value | Without it |
| --- | --- | --- |
| Changes to `main` | through a pull request only, administrators included | agents use an account that could push |
| Required check | `verify`, and only if it comes from GitHub Actions | a red pull request can be merged, as 15 were |
| Branch up to date before merging | yes | two good changes break `main` together |
| Merge methods | squash, and a merge commit for a milestone | red commits from the middle of the work reach `main`, or a milestone becomes one commit nobody can take apart |
| Forced push, deleting `main` | refused | history can be lost |
| Text of a squash commit | title and description of the pull request | a list of notes instead of the evidence |
| Delete merged branches | yes | |
| Visibility | private (D-15) | a customer's files are public |

**How to set it,** as the owner, in the settings of the repository on GitHub:

1. General, Danger Zone: make the repository private.
2. Rules, Rulesets, New ruleset, Import a ruleset: take `.github/main-ruleset.json`.
3. General, Pull Requests: allow merge commits and squash merging, both with "Pull request title and description" as the text, not rebase merging, and switch on "Automatically delete head branches".
4. Run `make github-check`. It has to find nothing.

`make github-check` asks GitHub whether `main` is locked, whether `verify` is required and whether the repository is private. The night runner asks the same and does not start otherwise.

**Approvals are set to 0 for now.** Agents work with the owner's account, and GitHub lets nobody approve their own pull request: with 1, nothing could be merged. Merging is the approval. Once the agents have an account of their own, with write access and not as administrator, set it to 1.

A private repository can have such rules only on a paid plan, GitHub Pro or higher ([source](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets)).

## What CI runs

One workflow, `.github/workflows/ci.yml`, for every pull request. A job runs Make targets and nothing else, so that whatever is red there can be repeated here.

| Job | Targets | Runs when the pull request changes |
| --- | --- | --- |
| `kit`, first | `protected-check`, `kit-check`, `spec-check`, `backlog-check`, `slice-check`, `reference-check`, and the title of the pull request | anything |
| `static` | `gen-check`, `lint`, `typecheck` | anything but `docs/` and `.claude/` |
| `backend` | `test-go`, `upgrade-test` | `backend/`, `deploy/`, `tools/reference/` |
| `frontend` | `test-fe` | `frontend/`, `backend/api/`, `tools/reference/` |
| `e2e` | `build`, `e2e` | `backend/`, `frontend/`, `deploy/`, `tests/`, `tools/reference/` |
| `verify` | none; it fails if any job above failed or was cancelled | always |

- **Few jobs, not one for each target.** GitHub rounds every job up to a full minute and each one prepares its machine again. WTrain's 19 jobs were billed 32 minutes for 21 minutes of work.
- **`verify` needs `if: always()` and all other jobs in `needs`.** Otherwise GitHub skips it when another job fails, and [a skipped job counts as passed](https://docs.github.com/en/actions/how-tos/write-workflows/choose-when-workflows-run/control-jobs-with-conditions).
- **The base is the branch the pull request goes into,** `main` or a milestone: `make verify BASE="origin/$GITHUB_BASE_REF"`. Compared with `main`, each feature would answer for all before it.
- **`kit` runs first, in about half a minute, and decides which of the others follow,** from the files that differ from the base. A job of its own for that would cost a minute each time. If it can't tell, everything runs. A change to `Makefile`, `tools/kit/kit.mk` or `.github/` runs everything.
- The title is asked from GitHub when the check runs, so that a corrected title needs only a second run and no commit.
- **CI may not do less than `make verify`.** The feature that splits the job adds a test to `make kit-check`: every target that `verify` depends on is run by a job, and every job is among those `verify` waits for.
- Nothing runs again after the merge except the images: the branch was up to date, so the same files have just passed.
- A new push cancels the run before it. Every job has `timeout-minutes`, 20 at most: a test that hangs would otherwise use up to 6 hours.
- `e2e` keeps pictures and traces of a failed journey for 7 days, so that a session can look at them.
- Jobs of a pull request may only read, the repository and the pull request, and have no secrets. Actions of others are pinned by commit.

Until there is product code there is one job, `verify`, which runs `make verify`.

Two workflows stand beside it. `images.yml` runs after a merge into `main` that changed `backend/`, `frontend/` or `deploy/`, and when a person starts it for a milestone's branch, so that the owner can try it on the test server before merging. It is the only one that may write packages. `weekly.yml` does [what Operations asks](../operations/running.md#releasing) and keeps its result in one issue, which it opens or updates.

## When a check is red

| What happened | What a session does |
| --- | --- |
| A test or check fails | read it with `gh run view <run> --log-failed`, repeat the target here, repair the cause, `make verify`, push |
| It fails only in CI | take CI's word. The usual causes are Linux, a clean copy, the name of the branch, or a test that depends on time or order. A test that is skipped on this system is run in a Linux container |
| It fails now and then | repair or delete the test the same day ([rule](testing.md#kinds-of-tests)), never run it until it passes |
| GitHub itself failed: the runner was lost, a download broke | `gh run rerun <run> --failed`, once, and say so in the pull request |
| The same check is red on `main` | nothing else is built until a `fix/` pull request has repaired it |
| GitHub did not start the job: "The job was not started because…" | stop with `Status: BLOCKED`, needed from the owner. A second run won't help |

**Nothing is merged without CI,** also when it is only the account that stands in the way. That is how WTrain's 14 were merged. The night runner stops at the first such job, so unchecked work doesn't pile up.

Never a way to green: skipping or loosening a test, removing a job or a target, a wider tolerance, `--no-verify`. `REVIEW.md` treats each as an important finding.

## What CI may cost

GitHub charges nothing for a public repository. A private one has [an allowance for each month](https://docs.github.com/en/billing/concepts/product-billing/github-actions), about 2 000 minutes on Linux with the free plan and 3 000 with Pro, looked up on 27 December 2026.

- **Limit: 15 billed minutes for a run of everything, 2 for one that changes only documents.** With three runs for each pull request, 3 000 minutes are enough for about 65 features a month. A private repository's machine has 2 cores instead of 4, so measure this when the jobs are split.
- When a run needs more, make it faster before splitting it: cached packages, tests side by side in one job.
- GitHub mails the owner at 90 % of the allowance, if that is switched on, so that the end of the minutes is a decision and not a surprise.

## What the first features build

`/backlog` takes these into M0, in this order. The first needs a person present, because Claude Code asks before it writes to `.husky/`.

1. The hooks and the check of titles, with the types and scopes from [above](#commits).
2. The jobs of `ci.yml`, each with the first target it runs, the choice by changed files, and the test that CI does no less than `make verify`. Proof: a pull request with one planted fault for each job is red, and one that changes only documents is billed 2 minutes at most.
3. `images.yml`, with the first image that can be released.
4. `weekly.yml`.
5. With the second migration: a check that refuses a change to a migration that is on `main`.
