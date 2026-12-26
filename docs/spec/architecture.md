# Architecture

Summary: the module map and who owns which data, the path of a request and of an event, how to add a module and how to take one out, the repository layout, the Make targets, the configuration and the pinned versions.
Read this when: you create a package, table, route or event and need to know where it belongs, you need something from another module, or you change how the platform is started or built.

The decisions and their proof are in [docs/adr](../adr/README.md); the situations they answer in [scenarios.md](scenarios.md). The short form for daily work is `.claude/rules/backend.md` and `.claude/rules/frontend.md`.

## The system

```mermaid
flowchart LR
  B[Browser: Vue] -- HTTPS --> P[Caddy: interface as files, proxy]
  P -- "/api/v1/&lt;module&gt;/" --> G
  subgraph G[server: one Go program]
    AC[accounts]
    ME[metering]
    IN[ingestion]
    PE[periods]
    JO[journals]
    PL[platform: web, call, event, db, scope, fault]
  end
  G -- "one role per module" --> D[(PostgreSQL: one schema per module, and platform)]
```

One program, one database, one proxy. `platform` is the technical base: it knows no module and no word of the business.

## Modules

| Module | Tables, at least | Offers to others | Publishes |
| --- | --- | --- | --- |
| `accounts` | customer, organisation, building, member, session, subscription, unit | who is asking; buildings by ids; claim and release a unit of the subscription | building moved or archived |
| `metering` | metering point, meter, replacement, quantity, reading | the meter with a serial number; accept readings; the days of a point; the list of quantities | readings accepted; meter replaced |
| `ingestion` | profile, import, file, connection | nothing | its own background work |
| `periods` | period, closing day, statement, correction | close a period and get its statement | period closed; correction found |
| `journals` | heat supplier, supplier's requisites of a building, template, journal, document | nothing | journal sent, returned, accepted |

`01-domain-model` settles entities and fields and may add tables. It may not move one to another owner without a new ADR. Who may call whom is in [ADR-0001](../adr/0001-one-program-made-of-modules.md#decision).

Points that are easy to put in the wrong place:

- An **estimate** exists only in `periods`. `metering` holds what a meter said and nothing else, so an estimate can't be taken for a reading.
- **Whether a value is plausible** is judged in `metering`, because it takes the days before. **Whether a line can be read** is judged in `ingestion`.
- The **status codes** of a model are translated by its profile in `ingestion`. What downtime means for the figures is decided in `periods`.
- A **statement** is the frozen result of a period: every day with source, values, revision, import and line, the totals, and the version of the rules. `periods` stores it once, when the period is closed. A **journal** is the document made from a statement.
- **Closing and sending** are two steps in two modules. `journals` calls `periods.close`, then stores the rendered file and its own state. If the process dies in between, the period is closed, no journal is sent, and the same request finishes the work.

## The path of a request

`GET /api/v1/periods/periods/{id}`:

1. Caddy forwards `/api/v1/…` to the process that runs the module named next in the path. `/internal/` is never forwarded.
2. `platform/web` finds the route, which `periods` declared itself, and asks `accounts.authenticate` who holds the session. The answer is the scope: customer, organisations, user, role. If the route names roles, others get `forbidden`.
3. The request type is filled from path, query and body, and the handler runs with the scope in its context.
4. The handler reads its own tables in `Store.Tx`, then calls `metering.days`, then computes in `periods/calc`. Calls to other modules stand before or between transactions, never inside.
5. The result type becomes JSON. A `fault` becomes a status and a body `{"error": {"kind", "code", "message"}}`; the interface translates `code`, for example `periods.period`. Any other error is logged and answered as `internal`.

| Kind | Status | Kind | Status |
| --- | --- | --- | --- |
| `sign_in` | 401 | `conflict` | 409 |
| `forbidden` | 403 | `limit` | 409 |
| `not_found` | 404 | `invalid` | 422 |

A path begins with the module, so its name in the address is how the proxy finds the process. Work that takes longer than a page may wait, such as reading a file or making an Excel sheet, is answered at once with a record in the state `received` and done by an event.

## The path of an event

The two real days of 22 and 23 October 2026, whose readings came after the journal (E-02):

1. A file is uploaded. In one transaction `ingestion` stores the import, the file and the event `ingestion.import_received.v1`. The same bytes again return the import that exists.
2. A worker takes the event, reads the file with the profile of the meter's model and calls `metering.accept` with the import's id. This is one transaction in `metering`: new revisions for days that are new or differ, and the event `metering.readings_accepted.v1` with the point and the first and last day.
3. `Finish` marks the import `accepted`. If something only a person can settle is missing, such as a meter with this number, the import is `waiting` with its reason. It is taken up again by publishing the same event, for example when the meter has been added.
4. The consumer `periods.settle` finds the closed periods of the point that contain those days, asks `metering.days` for the values of now, and records a correction for each day that was an estimate. The statement and the sent file stay as they are.

If the process dies between two steps, the event is delivered again and the step repeats without a second effect. [ADR-0002](../adr/0002-contracts-and-events.md) has the rules.

## Inside a module

```text
backend/internal/modules/periods/
├── module.go          New: contract handlers, routes, subscriptions
├── <topic>.go         one file per topic: handler, rule and SQL together
├── calc/              pure rules: no clock, no database, no other module's implementation
├── contract/          what others may use
└── migrations/        0001_<what>.sql, numbered within the module
```

`New` takes a `module.Kit` (database, calls) and returns a `module.Module` (name, migrations, routes, subscriptions). There are no layers inside a module and no interface with only one implementation. Split a topic file when it is hard to read, not by kind of code.

## Adding a module

First ask whether it is one. A module has tables and rules of its own that change for their own reasons. A new kind of meter, format, protocol or form is not a module: [ADR-0004](../adr/0004-configuration-and-drivers.md) says what it takes.

1. An ADR: what the module owns, whom it may call, what it publishes. Update both module tables.
2. `backend/internal/modules/<name>/` as above. The first migration needs no schema or role; the migration run makes both from the name.
3. One line in the list in `backend/internal/app/app.go`. Its place in the list is the order of migrations and nothing else.
4. `frontend/src/shared/i18n/ru/<name>.json`, and `make gen` for the API description and types.
5. Tests in `backend/tests/<name>/`, among them the module's routes asked by another customer.

Nothing else in the repository changes. If something does, the module reaches into another one.

### Example: water meters

"Add water meters" adds no module. A water meter is a meter, its readings are readings, and its report is a journal.

| Step | Where | Kind |
| --- | --- | --- |
| Quantities `cold_water_volume` and `hot_water_volume`, unit m³, adding up over days | `metering.quantity` | data |
| A profile for each model | `ingestion.profile` | data |
| Totals and averages | `periods/calc` works by how a quantity adds up, so nothing changes | - |
| How a missing day of water is estimated, if it differs from heat | a rule in `periods/calc`, chosen by quantity | a feature in `periods` |
| The supplier's form | `journals.template` | data |

Rules for heat alone, such as the temperature difference or the correction for lost hours, name heat quantities and are skipped when a point has none. Water would become a module if it brought tables and rules that heat has no use for, for example norms per resident.

## Taking a module out

Which modules a process runs is a start-up setting. For `ingestion`:

1. In `deploy/compose.yaml`, give the existing service `-run accounts,metering,periods,journals` and add a second one from the same image with `-run ingestion -peers accounts=http://server:8080,metering=http://server:8080`. Both have the same `CALL_SECRET` and `DATABASE_URL`. `-peers` names the modules this process calls and does not run itself.
2. In `deploy/Caddyfile`, send `/api/v1/ingestion/*` to the new service.
3. Set its own number of workers, limits and network.

Nothing under `backend/` changes. While one of the two is down, the other serves its own pages; events wait and are taken up afterwards. The tests run in this layout in every `make verify`, so it can't rot.

Two later steps are possible, and neither is prepared further than this:

- **Its own release rhythm.** Two versions then meet at the contract, for which [its rules for changes](../adr/0002-contracts-and-events.md#decision) are made. Until then, both services get the same version in one deployment.
- **Its own database.** Its schema has no references to others and can be moved. Its events then need a relay between two sets of `platform` tables, a change in `platform/event`.

## Repository layout

| Path | Holds |
| --- | --- |
| `backend/go.mod` | module `github.com/spushjo/yourpipe/backend` |
| `backend/cmd/server/` | the program: flags and environment |
| `backend/cmd/apigen/` | writes the API descriptions and what the interface derives from them |
| `backend/internal/app/` | start-up: the list of modules |
| `backend/internal/platform/` | `web`, `call`, `event`, `db`, `scope`, `fault`, `module` |
| `backend/internal/modules/<name>/` | the modules |
| `backend/api/<module>.json` | generated OpenAPI 3.1 description |
| `backend/tests/<module>/` | black-box tests of a module over HTTP; `backend/tests/world/` starts the program for them |
| `frontend/src/` | the interface, in the layers of Feature-Sliced Design |
| `frontend/src/shared/api/generated/<module>/` | generated types and Zod schemas |
| `frontend/src/shared/i18n/ru/<module>.json` | texts, also for the error codes of the module |
| `deploy/` | `compose.yaml`, `compose.dev.yaml` (only PostgreSQL), `Caddyfile`, `server.Dockerfile`, `web.Dockerfile` |
| `tests/e2e/` | journeys through the whole product in a browser |
| `tools/reference/` | the answer key for numbers |

`MODULES` and `PUBLIC` in `tools/kit/kit.mk` already have these names.

## Make targets

The kit's targets exist. The first features add these; those marked * become part of `verify`.

| Target | Does |
| --- | --- |
| `deps` | downloads Go modules and frontend packages |
| `db` | starts PostgreSQL from `deploy/compose.dev.yaml` and waits until it answers; `test-go` and `e2e` need it |
| `dev` | migrates, then runs the program and Vite, which forwards `/api` to it |
| `gen`, `gen-check` * | writes the generated files; fails if they are stale |
| `lint` *, `format` | golangci-lint, ESLint, Stylelint, shellcheck, actionlint |
| `typecheck` * | `vue-tsc` |
| `test-go` * | Go tests; those of scenarios run in both layouts, one process and `ingestion` apart |
| `test-fe` * | every story in a browser, with accessibility checks |
| `upgrade-test` * | the tests of `origin/main` on the schema of this branch |
| `reference-check` * | the answer key matches its scripts |
| `build` *, `e2e` * | both images; the journeys against them |
| `load-test` | S-09: one heavy customer against another; before a change to `platform/event`, not in `verify` |

## Configuration

| Name | Meaning |
| --- | --- |
| `DATABASE_URL` | the database, as `yp_app` |
| `DATABASE_OWNER_URL` | the same as its owner; only for `server -migrate` |
| `CALL_SECRET` | signs calls between processes; at least 32 random bytes, the same in all of them |
| `-run`, `-peers`, `-listen`, `-migrate` | modules of this process, where the others are, address, migrate and stop |
| `-pool`, `-workers` | connections, and workers for each consumer; start with 20 and 3, as measured |

A process with a missing or empty setting it needs does not start, and says which. This includes a module it calls that neither runs here nor has an address.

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
| golangci-lint, govulncheck, actionlint | 2.16.0, 1.11.0, 1.7.12 |
| `typescript`, `vue-tsc`, `typescript-eslint` | 6.0.3, 3.4.5, 8.77.0; not TypeScript 7, see [ADR-0006](../adr/0006-what-comes-from-wtrain.md#decision-kept) |
| `vue`, `vue-router`, `pinia`, `vue-i18n` | 3.5.48, 5.7.7, 4.1.1, 11.6.0 |
| `@tanstack/vue-query`, `reka-ui`, `zod` | 5.108.10, 2.13.0, 4.6.7 |
| `vite`, `@vitejs/plugin-vue`, `tailwindcss`, `@tailwindcss/vite` | 8.4.6, 6.1.2, 4.3.5, 4.3.5 |
| `storybook`, `@storybook/vue3-vite`, `-addon-a11y`, `-addon-vitest` | 11.1.0 |
| `vitest`, `@vitest/browser-playwright`, `@playwright/test`, `@axe-core/playwright` | 5.1.2, 5.1.2, 1.66.1, 4.14.1 |
| `eslint`, `eslint-plugin-vue`, `eslint-plugin-vuejs-accessibility`, `stylelint` | 10.17.0, 10.14.0, 2.6.3, 18.3.0 |
| `husky`, `lint-staged`, `@commitlint/cli` | 9.1.7, 17.7.1, 21.3.0 |
| `@types/node`, `@fontsource/roboto` | 26.6.12, 6.0.0 |

## Left to later documents

- Fields, precision, and what a day is: `01-domain-model`. The fields of a profile, the checks, and which import states exist beside `received`, `waiting` and `accepted`: `02-readings`.
- How a missing day is estimated and a difference settled: `03-periods`. The spike copied days as the old journal does, only to have a number.
- How the PDF is made: `04-journals`. It happens in `journals`, in the background, and the result is stored as bytes.
- What the subscription counts and what its limit stops: `05-accounts`. The architecture only makes the count exact.
- The audit log: `05-accounts` says which facts, and names the owner in the module table.
- Deployment, backups, and how long done events are kept: `09-operations`.
