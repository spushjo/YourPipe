# Repository

Summary: the layout of the repository, the Make targets, and the pinned versions.
Read this when: you create a file, add a target, or change how the platform is built.

## Repository layout

| Path | Holds |
| --- | --- |
| `backend/go.mod` | module `github.com/spushjo/yourpipe/backend` |
| `backend/cmd/server/` | the program: flags and environment |
| `backend/cmd/standins/` | the [stand-ins](../operations/environments.md#stand-ins) for mail and card payment |
| `backend/cmd/apigen/` | writes the API descriptions and what the interface derives from them |
| `backend/internal/app/` | start-up: the list of modules |
| `backend/internal/platform/` | `web`, `call`, `event`, `timer`, `db`, `scope`, `fault`, `module` |
| `backend/internal/modules/<name>/` | the modules |
| `backend/api/<module>.json` | generated OpenAPI 3.1 description |
| `backend/tests/<module>/` | black-box tests of a module over HTTP; `backend/tests/world/` starts the program for them |
| `frontend/src/` | the interface, in the layers of Feature-Sliced Design; [How the interface works](../interface/frontend.md) says how it works |
| `frontend/src/site/` | the [public pages](../public-site/pages.md), a second entry beside the app that imports only `shared`; `frontend/build/site.ts` makes the files |
| `frontend/src/shared/api/generated/<module>/` | generated types and Zod schemas |
| `frontend/src/shared/i18n/ru/<module>.json` | texts, also for the error codes of the module |
| `deploy/` | `compose.yaml`, `compose.dev.yaml` (only PostgreSQL and `pdf`), `compose.test.yaml` ([test server](../operations/environments.md#the-test-server)), `Caddyfile`, `server.Dockerfile` with a second target `test` ([why](testing.md#the-clock-of-the-journeys)), `web.Dockerfile` with its start script, `release.sh`, `rehearse.sh`, `ready.sh`, `reset-test.sh` |
| `tests/e2e/` | journeys through the whole product in a browser |
| `tools/reference/` | the answer key for numbers |

`MODULES` and `PUBLIC` in `tools/kit/kit.mk` already have these names.

## Make targets

The kit's targets exist. The first features add these; those marked * become part of `verify`.

| Target | Does |
| --- | --- |
| `deps` | downloads Go modules and frontend packages |
| `db` | starts PostgreSQL and `pdf` from `deploy/compose.dev.yaml` and waits until they answer; `test-go` and `e2e` need them |
| `dev` | migrates, then runs the program, the stand-ins and Vite, which forwards `/api` to the program and draws the public pages on request |
| `sample` | fills the running `dev` with the [sample](../operations/environments.md#a-filled-product-on-ones-own-machine), or with `URL=` the [test server](../operations/environments.md#the-test-server) |
| `site-pictures` | makes the [pictures for links](../../adr/0011-public-pages-as-finished-html.md#decision) of the public pages |
| `gen`, `gen-check` * | writes the generated files; fails if they are stale |
| `lint` *, `format` | golangci-lint, ESLint, Stylelint, shellcheck, actionlint |
| `typecheck` * | `vue-tsc` |
| `test-go` * | all of `backend/tests` in both layouts, one process and `ingestion` apart |
| `test-fe` * | every story in a browser, with accessibility checks |
| `upgrade-test` * | the tests of `origin/main` on the schema of this branch, and the tests of this branch on a database made by `origin/main` and upgraded |
| `reference-check` * | the answer key matches its scripts |
| `build` *, `e2e` * | both images, and fails when a page is [too heavy](../interface/frontend.md#browsers-and-weight); the journeys against them |
| `screens` | the journeys again, with pictures of each page in `runs/shots/` ([why](testing.md#how-a-session-proves-that-a-screen-works)) |
| `load-test` | S-09: heavy organisations against another one; before a change to `platform/event` or `-workers`, and once on the real server. Not in `verify`, because its result depends on the machine |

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
| The reader for XLS | to be chosen by the feature that builds it, by the [test in ingestion.md](../modules/ingestion/files.md#formats) |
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
