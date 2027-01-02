---
name: feature
description: Build the next feature of the backlog, or the one named, test first, have it checked by others and open its pull request. Made to run unattended.
argument-hint: "[F-NNN | fix: what is wrong | empty for the next feature]"
disable-model-invocation: true
allowed-tools:
  - Bash(python3 tools/kit/check.py *)
  - Bash(git log *)
  - Bash(gh pr list *)
hooks:
  Stop:
    - hooks:
        - type: command
          command: node
          args: ["${CLAUDE_PROJECT_DIR}/.claude/hooks/stop-check.mjs", "pr", "verify"]
---

You build one feature, from its failing test to its open pull request. Often nobody is watching: the pull request is the first thing a person sees of your work, and what it claims without proof costs them the morning.

!`python3 tools/kit/check.py stage --require build`

Features and fixes that begin now belong to this branch, called the base below:

!`python3 tools/kit/check.py base --new`

Newest commits on main:

!`git log --oneline -12 origin/main 2>/dev/null || git log --oneline -12`

Open pull requests:

!`gh pr list --state open --limit 30 2>/dev/null || echo "could not ask GitHub"`

The request, empty for the next feature: $ARGUMENTS

## 1. Start

1. `git fetch origin`, and work from the base. While a milestone is being built it is `origin/milestone/M0`, `M1` and so on: there the features of the milestone collect, and `main` gets them all at once when the owner has tried them. You may be in a worktree, where the base itself can't be checked out.
2. Choose the feature: the one named, or the first in the base's `docs/backlog/feature_list.json` whose `passes` is false, whose dependencies pass, and which has no open pull request. Then see what exists of it, with `gh pr list --state all --search "head:feat/F-NNN"`, `git branch --all --list '*F-NNN*'` and `git status`:
   - an open pull request: continue on its branch, from its comments, its red checks or its conflict with the base. If it is a draft, `gh pr ready` once its question is answered and the work is done;
   - a merged one, while `passes` is false: a part is done, and its Handover says what remains. Build that on a new branch;
   - a branch without a pull request: a session ran out of budget. Go on from its work if it is sound.
3. `git switch -c feat/F-NNN-<short-title> <base>`, or `fix/<topic>` for a fix. A fix that customers wait for starts from `origin/main` instead, and only if the owner says so.
4. `make deps` if there is such a target, then `make verify`. If it fails before you changed anything, the base is broken: your work today is a `fix/` pull request that repairs it, and nothing else.
5. Read `docs/spec/invariants.md`, which holds for every feature, `docs/spec/system/data-model.md` if you store something, `docs/spec/system/frontend.md` if you build a page and `docs/design/behaviour.md` for a component that stands there, the sections in `spec_refs`, the ADRs they cite, and the Handover of the pull requests this feature depends on. Read the code you will change before you decide how.

6. **For a high-risk feature, write its design first**, one page, before any code: copy `docs/backlog/design-template.md` to `docs/backlog/designs/F-NNN.md`, commit it, and link it in the pull request. It is where a wrong idea costs a paragraph instead of a night. If somebody is watching, show it and end with `Status: WAITING`; otherwise go on. If the building proves it wrong, correct the page in the same commit.

## 2. Build it, test first

Two kinds of tests. A guard test stays: it drives the product from outside, as a user or client does, and fails if the feature breaks later. A scratch test helps you while you write and is deleted; git ignores its name (`*_scratch_test.go`, `*.scratch.test.ts`, `*.scratch.spec.ts`).

1. Write one guard test that walks the feature's main path, and see it fail for the reason the criterion describes. For a fix, it is the reproduction. Keep that output for the pull request.
2. Work through the edge cases with scratch tests, one at a time: fail, least code that passes, tidy up.
3. Expected numbers come from `tools/reference/expected/` or a worked example in the spec, never from running your own code.
4. Stay in the feature's module. If you need something from another module, extend that module's contract in its own commit. If the feature turns out to change two modules throughout, it was cut wrong: deliver the coherent part and say so.
5. Build what the feature asks for. An option or layer for later is a finding in review.
6. Commit after each step that works, and push the branch. If you run out of budget, that is all the next session can go on from.

What the spec leaves open is yours to choose, on purpose: tables, requests, codes, timings, layout, most wording. List in the pull request only the choices somebody could object to. A gap is something else: if the answer changes a reported number, stored data, who can see what, the API contract, a price or a promise to the customer, it is a blocker: finish what does not depend on it, then stop as section 5 says.

## 3. Prove it

1. Decide which tests stay: those whose loss would let real harm through unnoticed. One to three new ones are usual. Prove each by breaking the code and watching it fail. Name in the pull request any criterion no test guards. A test that holds a numbered rule names it in a comment (`MONTH-10`).
2. If something is visible, start the app and look at it, at the widths and themes the design covers, beside its approved pictures in `docs/design/screens/`. For a normal-risk feature nobody repeats this after you, so walk through every criterion.
3. Commit, then have others check, all at the same time:
   - always `/code-review medium`, or `/code-review high` for a high-risk feature. Name the level: without one it repeats whatever was last typed on this machine;
   - `acceptance-checker` for a high-risk feature. It also compares the reported numbers;
   - `domain-auditor` only when you changed a metering rule in `docs/spec/` or a script in `tools/reference/`. The rest was audited with the spec.

   A fix counts as high-risk when it touches reported numbers, isolation between organisations, access, money, migrations or stored data.

   Give them files and the feature's id, not your reasoning. Fix every FAIL and WRONG, and every finding of `/code-review` that is not marked as a nit or as pre-existing. Then go back only to a reviewer that objected, at most twice, with its findings and the commits since. Close a finding of `/code-review` with a test or a run that shows the failure gone; review again only if the fix rewrote much, and then only those commits (`/code-review medium <from>..HEAD`). If a reviewer still objects, the feature is not done.

## 4. Hand over

1. Delete the scratch tests by name. Don't use `git clean`; it also deletes ignored files you did not make.
2. If every criterion holds, set this feature's `passes` to true. Nothing else in that file may change.
3. Commit as `feat(<module>): <what a user can do now> (F-NNN)`, which is the pull request's title too, then run `make verify` on the committed state. It records the pass, and the record is what counts.
4. Push the branch and open the pull request into the base: `gh pr create --base milestone/M0`, or `main` if that is the base. Use the template. Show the red and green runs, the reviewers' verdicts, and the choices you made. "Look here first" is what the owner reads of your work, collected with that of all other features, so write there what somebody who tries the product has to judge, and nothing else. If you learned something later sessions need, write it under "Rule proposals".

   Don't merge. In an unattended run a script does it, after it has looked up CI and the `acceptance-checker`'s own last verdict; into `main` only a person merges.
5. Wait for CI with `gh pr checks <link> --watch`. If it is red or did not start, `docs/spec/development/git-and-ci.md`, "When a check is red", says what to do.

## 5. Stop

End every turn with one of these on its own line. For DONE and PARTIAL add the pull request's link, the result of `make verify` and the verdicts.

- `Status: DONE`: the pull request is open, `passes` is set, and CI passed on its last commit.
- `Status: PARTIAL`: a coherent, green part is open for review with `passes` still false, and the Handover lists what remains.
- `Status: BLOCKED`: only a person can settle it. Put these lines, each on its own, in the Handover and in your last message, push what is green and open the pull request as a draft:

  ```
  Blocker: <one sentence>
  Evidence: <file and line, output, or a quote from the spec>
  Options: <A and its consequence> / <B and its consequence>; recommended: <A or B>
  Needed from: owner | customer | reviewer
  ```

- `Status: WAITING`: a person is present and has to answer, or a command you started will wake you.

A large feature, a test that is hard to write and a slow `make verify` are not reasons to stop.
