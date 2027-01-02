# Repository

Summary: the layout of the repository, the Make targets, what the first features copy from WTrain, and the pinned versions.
Read this when: you create a file, add a target, or change how the platform is built.

## Repository layout

| Path | Holds |
| --- | --- |
| `backend/go.mod` | module `github.com/spushjo/yourpipe/backend` |
| `backend/cmd/server/` | the program: flags and environment |
| `backend/cmd/standins/` | the [stand-ins](../operations/installation.md#stand-ins) for mail and card payment |
| `backend/cmd/apigen/` | writes the API descriptions and what the interface derives from them |
| `backend/internal/app/` | start-up: the list of modules |
| `backend/internal/platform/` | `web`, `call`, `event`, `timer`, `db`, `scope`, `fault`, `module` |
| `backend/internal/modules/<name>/` | the modules |
| `backend/api/<module>.json` | generated OpenAPI 3.1 description |
| `backend/tests/<module>/` | black-box tests of a module over HTTP; `backend/tests/world/` starts the program for them |
| `frontend/src/` | the interface, in the layers of Feature-Sliced Design; [How the frontend is built](../system/frontend.md) says what belongs where, [Working pages](../pages/working-pages.md) what holds on every page |
| `frontend/src/site/` | the [public pages](../pages/public-site.md#addresses), a second entry beside the app that imports only `shared`; `frontend/build/site.ts` makes the files |
| `frontend/src/shared/api/generated/<module>/` | generated types and Zod schemas |
| `frontend/src/shared/i18n/ru/<module>.json` | texts, also for the error codes of the module |
| `deploy/` | `compose.yaml`, `compose.dev.yaml` (only PostgreSQL and `pdf`), `compose.test.yaml` ([test server](../operations/installation.md#the-test-server)), `Caddyfile`, `server.Dockerfile` with a second target `test` ([why](testing.md#the-clock-of-the-journeys)), `web.Dockerfile` with its start script, `release.sh`, `rehearse.sh`, `ready.sh`, `reset-test.sh` |
| `tests/e2e/` | journeys through the whole product in a browser |
| `tests/hooks/` | what the commit hooks refuse, repair and let through |
| `tools/reference/` | the answer key for numbers |

`MODULES` and `PUBLIC` in `tools/kit/kit.mk` already have these names.

## Make targets

The kit's targets exist. The first features add these; those marked * become part of `verify`.

| Target | Does |
| --- | --- |
| `deps` | downloads Go modules and frontend packages, and switches on the [commit hooks](git-and-ci.md#commits) |
| `db` | starts PostgreSQL and `pdf` from `deploy/compose.dev.yaml` and waits until they answer; `test-go` and `e2e` need them |
| `dev` | migrates, then runs the program, the stand-ins and Vite, which forwards `/api` to the program and draws the public pages on request |
| `sample` | fills the running `dev` with the [sample](test-cases.md#the-sample-as-a-customer), or with `URL=` the [test server](../operations/installation.md#the-test-server) |
| `site-pictures` | makes the [pictures for links](../../adr/0011-public-pages-as-finished-html.md#decision) of the public pages |
| `gen`, `gen-check` * | writes the generated files; fails if they are stale |
| `lint` *, `format` | golangci-lint, ESLint, Stylelint, shellcheck, actionlint |
| `typecheck` * | `vue-tsc` |
| `commit-check` * | the commit hooks do what [Commits](git-and-ci.md#commits) says |
| `title-check` | the title of the pull request is a good commit title. It asks GitHub, so only CI runs it beside `verify` |
| `test-go` * | all of `backend/tests`; `ingestion` in a process of its own is tested once it runs in one (D-56) |
| `test-fe` * | every story in a browser, with accessibility checks |
| `upgrade-test` * | the tests of `origin/main` on the schema of this branch, and the tests of this branch on a database made by `origin/main` and upgraded |
| `reference-check` * | the answer key matches its scripts |
| `build` *, `e2e` * | both images, and fails when a page is [too heavy](../pages/working-pages.md#speed-and-browsers); the journeys against them |
| `screens` | the journeys again, with pictures of each page in `runs/shots/` ([why](testing.md#how-a-session-proves-that-a-screen-works)) |
| `load-test` | S-09: heavy organisations against another one; before a change to `platform/event` or `-workers`, and once on the real server. Not in `verify`, because its result depends on the machine |

## What the first features take from WTrain

WTrain is the studio's earlier product, https://github.com/spushjo/WTrain. Everything is taken from commit `7c264c8b29730dfbf0558f67934ac9550f19ae42` of 25 December 2026. What was changed or left behind, and why, is in [ADR-0006](../../adr/0006-what-comes-from-wtrain.md). `/backlog` plans this as part of milestone M0:

| From WTrain | Take | Change on the way |
| --- | --- | --- |
| `Makefile`, `.github/workflows/`, `.golangci.yml`, `frontend/.husky/` | targets, jobs, linters, commit hooks | what belongs to the Go program goes into `backend/`, Docker and installation into `deploy/`. The new targets join `verify` beside the kit's own, which `check.py stamp` insists on. The jobs are those of [Git and CI](git-and-ci.md). Claude Code protects `.husky` like `.claude/`, so this feature is built with a person present |
| `tools/openapigen/`, `internal/web/routes.go` | the generator and the idea of declared routes | routes are declared in each module and joined at start-up |
| `frontend/` configuration, `src/shared/`, `src/widgets/app-shell/`, `src/features/switch-theme/` | the 24 components of the kit, the API client, formatting, the frame | texts in Russian; no outbox; the table needs fixed headers, wide layouts and marks for days. Behaviour and structure are WTrain's, the look is ours: values and states of each component come from [our design's parts](../../design/parts.md) |
| `docs/design/`, `tools/dtfmeasure/` | the map of DTF's parts and the measuring script | measured on DTF's version `1798130632-5d3d`; ours is the newer one in [Approved design](../../design/README.md), and where the two differ [its sizes](../../design/sizes.md) count |

## Pinned versions

Looked up on 26 December 2026 in the registries of Go, npm and Docker and on endoflife.date. The frontend set was resolved together by npm without a conflict.

| For | Version |
| --- | --- |
| Go | 1.27.5 |
| PostgreSQL | 18.7, image `postgres:18.7-trixie` |
| Caddy | 2.11.9, image `caddy:2.11.9-alpine` |
| Images to build and run Go | `golang:1.27.5-trixie`, `gcr.io/distroless/static-debian13:nonroot` |
| Node | 26.15.1 |
| `github.com/jackc/pgx/v5` | 5.14.0 |
| `github.com/shopspring/decimal` | 1.6.0, with `github.com/jackc/pgx-shopspring-decimal` 0.0.0-20220624020537-1d36b5a1853e |
| `github.com/xuri/excelize/v2` | 2.11.1 |
| The reader for XLS | to be chosen by the feature that builds it, by the [test in Other meters](../meters/models-and-forms.md#files-as-programs-write-them) |
| PDF | `gotenberg/gotenberg:9.8.0-libreoffice` ([ADR-0009](../../adr/0009-pdf-from-the-excel-file.md)) |
| golangci-lint, govulncheck, actionlint | 2.16.0, 1.11.0, 1.7.12 |
| `typescript`, `vue-tsc`, `typescript-eslint` | 6.0.3, 3.4.5, 8.77.0; not TypeScript 7, see [ADR-0006](../../adr/0006-what-comes-from-wtrain.md#decision-kept) |
| `vue`, `vue-router`, `pinia`, `vue-i18n` | 3.5.48, 5.7.7, 4.1.1, 11.6.0 |
| `@tanstack/vue-query`, `reka-ui`, `zod` | 5.108.10, 2.13.0, 4.6.7 |
| `vite`, `@vitejs/plugin-vue`, `tailwindcss`, `@tailwindcss/vite` | 8.4.6, 6.1.2, 4.3.5, 4.3.5 |
| `storybook`, `@storybook/vue3-vite`, `-addon-a11y`, `-addon-vitest` | 11.1.0 |
| `vitest`, `@vitest/browser-playwright`, `@playwright/test`, `@axe-core/playwright` | 5.1.2, 5.1.2, 1.66.1, 4.14.1 |
| `eslint`, `eslint-plugin-vue`, `eslint-plugin-vuejs-accessibility`, `stylelint` | 10.17.0, 10.14.0, 2.6.3, 18.3.0 |
| `husky`, `lint-staged`, `@commitlint/cli` | 9.1.7, 17.7.1, 21.3.0 |
| `@types/node`, `@fontsource/roboto` | 26.6.12, 6.0.0 |
| `markdown-it`, for the legal texts, only while building; looked up on 27 December 2026 | 15.2.2 |
