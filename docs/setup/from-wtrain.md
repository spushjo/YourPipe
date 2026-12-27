# What comes from WTrain, and what changes

`/screens` and `/backlog` read this, and so do the first features. Once M0 is merged it has done its work, and `/retro` removes it with the lines that name it.

Source: https://github.com/spushjo/WTrain at commit `7c264c8b29730dfbf0558f67934ac9550f19ae42` (25 December 2026). Claude Code sessions finished 37 of its 39 features in under two weeks, so its way of working is the starting point. The owner's rule for this project: change anything, if you can show that the change is better. Each change below has its proof or the reason it is needed.

## The backend: why it changes

WTrain's backend is cut by technical layer: `controller`, `service`, `model`, `apitypes`, `routes.go`. Measured on its history and code:

| Measure | WTrain | Goal here | Repeat with |
| --- | --- | --- | --- |
| Packages one backend feature touches | median 5, most 12, over 19 features | at most 2: its module and start-up | `slice_check.py spread` |
| Features that had to edit the central route file | 15 of 19 | 0 | the same command, last line |
| Services that import the web layer | 7 of 8 | 0 | `slice_check.py imports` and the linter |
| Services that use another area's tables | user in 5, exercise in 4, workout in 3 services | each table used by one module | `slice_check.py tables` |
| Files outside a part that change when it becomes its own process | not possible without moving shared packages | 0, apart from start-up and deployment | the extraction drill in ADR-0001 |

The first number comes from a full clone at the commit above:

```sh
python3 tools/kit/slice_check.py spread --repo ../WTrain --root internal/ --unit 'internal/service/*' --unit 'internal/web/*' --unit 'internal/database/*' --unit 'internal/*'
```

This matters twice. A part that shares its types, errors and tables with the rest can't become a service. And two sessions working in one night collide in the files every feature edits.

## The workflow: what changes

| WTrain | Here | Why |
| --- | --- | --- |
| The specification was written in one unattended go, with defaults in place of the owner's answers (`docs/spec/PLAN.md`). | Stages with a gate between them. A gate opens when the earlier work is merged. `/spec` also writes everything in one go, but after the owner has answered every open decision and read one page on the product. | The look was rejected and redone in seven pull requests (F-056 and F-057). A wrong rule about estimates would cost more than a wrong look. |
| "Change only `passes` in the backlog" and similar rules stand in the guide. | A hook and a CI check enforce them (`tools/kit/protected.json`). | Claude's documentation: a written rule is followed nearly always, a hook always. Nobody is watching at night. |
| A session may report DONE when its message mentions `make verify`. | `make verify` records the commit it passed on, and the Stop hook looks for that record. | A message can be wrong. The hook's test shows that the claim alone is refused. |
| The session that builds a feature also proves it; only the look has a separate reviewer. | `/code-review` reads every feature, `acceptance-checker` uses the high-risk ones and compares their numbers. `domain-auditor` checks the rules once, in the spec. | Anthropic's work on long-running agents found that agents judge their own work too kindly. |
| `REVIEW.md` lies in `.claude/`, and every review has to be told to read it. | `REVIEW.md` lies at the root. | `/code-review` reads it there by itself since Claude Code 2.1.333. |
| A session starts with `git switch main`. | Sessions branch from `origin/main`. | The old command fails in a second worktree, which parallel sessions need. |
| Every session appends its defaults to `open-questions.md`, now 125 KB and the largest document. | Decisions are a short table that a script reads. Choices made while building go into the pull request. | Every session that opens the file pays for all of it. |
| Building sessions may edit the guide. | They propose; `/retro` collects, tests and prunes. | Instructions that every session may add to only grow. |
| The backlog lies in `.claude/`. | It lies in `docs/backlog/`. | Claude Code protects `.claude/`: every write there is judged separately, whatever the settings allow. An unattended session could fail on its last step, setting `passes`. |
| Every stage and reviewer runs on whatever model the session has. | `.claude/models.toml` names model and effort for each, a check keeps the copies in step, and `make usage` shows what a choice cost. | Without a record by model nobody can say whether a cheaper one was good enough. |
| The root holds 19 files and folders. | The Go program lives in `backend/`, deployment in `deploy/`, and the list of root entries is fixed. | Sessions add files where they stand, and nobody tidies up at night. |
| One CI job for each Make target, 19 in all. | Five jobs and `verify`, with a limit on what a run may cost. | GitHub bills every job by the full minute: 32 minutes for 21 of work. On 18 December 2026 the 2 000 free minutes were used up, no job started any more, and 14 pull requests were merged unchecked. |
| A session is done when its pull request is open. | It is done when CI has passed on the commit it pushed; the Stop hook asks GitHub. | F-046 was merged although its test job had failed in CI. Nothing asked the session to look. |
| Merging asks for permission. | Merging is denied to agents. | "Ask" means nothing when nobody is there to answer. |

## Keep

- One session, one feature, one pull request; git and the Handover section as memory; a person merges.
- Guard tests and scratch tests, and proving a test by breaking the code (`docs/spec/07-testing-strategy.md`).
- An answer key for numbers, written separately from the product (ADR-0012). It matters more here than it did there.
- Generating the OpenAPI document, the TypeScript types and the Zod schemas from declared routes (ADR-0015), with one declaration per module instead of one file for all.
- Feature-Sliced Design in the frontend (ADR-0019), component-scoped styles (ADR-0020), Storybook with accessibility checks.
- The DTF look measured rather than remembered (ADR-0023), and its `design-reviewer`.
- `make verify` as the one gate, pinned versions, squash merges.

## Leave behind

- SQLite, the single owner, the private base path and the one-file installer (ADR-0003, 0010, 0016): made for one person on one server.
- The offline queue and the service worker (ADR-0007): nobody keeps a journal without a connection. Requests that may be repeated safely are still needed, for imports.
- Everything about training.

## What the first features carry over

`/architect` adapts the rules, `/backlog` plans the rest as part of milestone M0.

| From WTrain | Take | Change on the way |
| --- | --- | --- |
| `Makefile`, `.github/workflows/`, `.golangci.yml`, `frontend/.husky/` | targets, jobs, linters, commit hooks | what belongs to the Go program goes into `backend/`, Docker and installation into `deploy/`. Add the targets to `verify` beside the kit's five, which `check.py stamp` insists on. The CI jobs are those of `docs/spec/development/git-and-ci.md`. `.husky` is protected like `.claude/`, so do this feature with a person present |
| `tools/openapigen/`, `internal/web/routes.go` | the generator and the idea of declared routes | routes are declared in each module and joined at start-up |
| `frontend/` configuration, `src/shared/`, `src/widgets/app-shell/`, `src/features/switch-theme/` | the 24 components of the kit, the API client, formatting, the frame | text in Russian; remove the outbox; the table needs fixed headers, wide layouts and marks for days |
| `.claude/rules/frontend.md` | the layers, styles and accessibility rules | remove the outbox and unit rules; numbers are formatted for Russian; the phone is not the main screen |
| `docs/design/`, `tools/dtfmeasure/` | the map and the measuring script | measured on DTF version `1798130632-5d3d`; on 26 December 2026 the design system was at `1798264816-71c6`, so measure again |
| `tools/speccheck/` | nothing now; `tools/kit/check.py` covers what is needed | its check that every endpoint appears in a feature is worth adding once the requests are specified; done in `make backlog-check` |
