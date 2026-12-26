# First steps

## Set up once

1. Create a **private** GitHub repository; it will hold your customer's files. Unpack the kit and work in the folder it makes. Copying the files elsewhere by hand easily leaves the hidden ones behind, `.claude` and `.github` among them. Then:

   ```sh
   git init -b main && git add -A && git commit -m "chore: start from the kit"
   git remote add origin <address> && git push -u origin main
   ```

2. Give the agents their own GitHub account with write access, and sign in with it on the machine they run on (`gh auth login`). In WTrain they used the owner's account, so GitHub could not require your approval.
3. Protect `main` in the repository settings: pull requests only, one approval, the check `verify` required (GitHub offers it once the first pull request has run), no force pushes. The agents' account must not be an administrator. GitHub's free plan has offered this for public repositories only, so check that yours covers a private one. Don't skip it: in its automatic mode Claude Code may push to any branch, `main` included. The kit denies that, but only GitHub's lock can't be opened from inside a session, and unattended runs won't start without it. Claude's code review on GitHub also follows all of `REVIEW.md` only when the branch is protected.
4. Install Claude Code 2.1.353 or newer, Node 26, Python 3.12 or newer, GNU make and the GitHub CLI. On Windows, use Git Bash.
5. Open `claude` once in the folder and accept that you trust it. Until then it ignores the permissions this kit grants.
6. Look through `.claude/models.toml`: which model does which work, and what a night may cost. If you change it, run `make models` and commit.
7. Run `make verify`. It should pass.
8. Sign in to Claude Code (`/login`) with the claude.ai account that owns the DTF design system, or share DTF with the account you use. `/screens` needs it, and an API key can't open it.

## The first night

Unattended building starts after `/backlog` is merged.

```sh
make night                                        # what would run, and whether it is safe
python3 tools/kit/night_run.py                    # a night as .claude/models.toml sets it: one feature to begin with
python3 tools/kit/night_run.py --max 4 --parallel 2 --total 40 --until 07:00    # other limits for one night
```

In the morning, read `runs/<date and time>/report.md`: what to review, what is stuck and why, what it cost. Begin with one feature, then three. The cost of a feature is unknown until you have seen a few, so the limits in `models.toml` (10 dollars for a feature, 30 for a night) are guesses for you to correct with `make usage`. On a subscription they only bound the usage.

The runner refuses to start when `main` is unprotected or the settings are invalid, gives every session its own copy of the code, never runs two in the same module, and stops after two failures in a row. For the first nights, use a machine or virtual machine that holds nothing else of value.

The specification is not written this way, because it begins with your answers. Start it with `make start RUN=spec`, answer its questions, merge the decisions, say whether its page on the product is right, and then leave it alone until the pull request is ready.

Keep merging by hand until about twenty normal-risk pull requests in a row needed no repair afterwards. Then you have grounds to let GitHub merge those automatically. High-risk ones stay with you: reported numbers, isolation between organisations, access, money and stored data.

## What is tested, and what is not

- The checks, the hooks, the model settings and the night runner have tests, and those tests were themselves checked by breaking the code. `make kit-check` runs them.
- Claude Code 2.1.358 accepts the settings, skills, agents and prompt tests.
- `make prompt-tests` runs six cases with known answers against the two reviewers that matter most, three for each, on your account and plan. Each case runs once; `RUNS=2` is the most it accepts. One run can miss by chance, so look at the report before you change a prompt. On Windows the runs get no shell, because Claude Code can't confine one there, and `domain-auditor` calculates by hand.
- **The other prompts have not been tested.** The first real run of each stage is their test.
- `docs/discovery/evidence.md` rests on one building and one meter.
