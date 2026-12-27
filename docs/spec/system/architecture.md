# Architecture

Summary: the module map and who owns which data, the path of a request and of an event, how to add a module, and how to take one out.
Read this when: you create a package, table, route or event and need to know where it belongs, or you need something from another module.

The decisions and their proof are in [docs/adr](../../adr/README.md); the situations they answer in [Architecture scenarios](scenarios.md). The short form for daily work is `.claude/rules/backend.md` and `.claude/rules/frontend.md`.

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
    PL[platform: web, call, event, timer, db, scope, fault]
  end
  G -- "one role per module" --> D[(PostgreSQL: one schema per module, and platform)]
  JO -- "Excel in, PDF out" --> F[pdf: LibreOffice in a container]
  AC -- HTTPS --> T[card payment, mail server]
```

One program, one database, one proxy. `platform` is the technical base: it knows no module and no word of the business.

## Modules

| Module | Tables, at least | Offers to others | Publishes |
| --- | --- | --- | --- |
| `accounts` | `user_account`, `session`, `organisation`, `membership`, `building`, `subscription`, `term`, `unit`, `payment`, `support_access`, `notification`, `mail`, `export` | who is asking; an organisation the user belongs to; buildings by ids; whether something may be changed; claim and release a unit of the subscription ([how](../../adr/0007-users-and-organisations.md#decision)); messages to members; files for the full download | building archived, restored; units locked or unlocked; news of the subscription; organisation closed; a day started; full download requested |
| `metering` | `metering_point`, `meter`, `meter_replacement`, `quantity`, `reading`, `check_answer` | the meters with a serial number; accept readings; the days of a point; replace a meter; check days that are not stored; the list of quantities | meter added, changed, replaced; metering point archived, restored; readings accepted |
| `ingestion` | `device_model`, `device_profile`, `import`, `import_file`; later `meter_connection` | nothing | its own background work |
| `periods` | `period`, `closing_day`, `lost_hours_cause`, `supplier_heat`, `statement`, `correction` | close a period and get its statement; the periods of a month; the points of a building, as `metering` names them | period closed; correction found, settled |
| `journals` | `supplier`, `supplier_requisite`, `journal_template`, `journal`, `journal_mark`, `journal_file`, `old_journal` | nothing | a journal was marked; its own background work |

A table is called what the [glossary](../../discovery/glossary.md) calls the thing, in the singular. Two modules may not give a table the same name. The one exception is `user_account`: `user` is a reserved word in PostgreSQL ([ADR-0007](../../adr/0007-users-and-organisations.md#decision)).

The table above is the overview; every event and operation, with its fields and who uses it, is in [Events and operations](events.md). Every table and field is in the `data.md` of its module. A new table may be added there; moving one to another owner takes a new ADR. Each module also keeps its own [record of changes](../modules/accounts/record-of-changes.md#fields). Who may call whom is in [ADR-0001](../../adr/0001-one-program-made-of-modules.md#decision).

Points that are easy to put in the wrong place:

- An **estimate** exists only in `periods`. `metering` holds what a meter said and nothing else, so an estimate can't be taken for a reading.
- **Whether a value is plausible** is judged in `metering`, because it takes the days before. **Whether a line can be read** is judged in `ingestion`.
- The **status codes** of a model are translated by its profile in `ingestion`. What downtime means for the figures is decided in `periods`.
- **Work at a set time**, such as reminders and renewals, begins with a timer in `accounts`; the others listen to `accounts.day_started.v1` ([ADR-0008](../../adr/0008-work-at-a-set-time.md)).
- **Replacing a meter** is a request to `periods`, which knows the closed periods and then calls `metering`.
- A **file belongs to an organisation from the start.** Whoever uploads it names one, and it must be theirs. The meter is looked for in that organisation only. Two organisations may have the same serial number, or send the same file, and neither learns of the other.
- A **statement** is the frozen result of a period: every day with its source, its values and the id of the reading they came from, which never changes and names file and line; the totals; and the version of the rules. `periods` stores it once, when the period is closed. A **journal** is the document made from a statement.
- **Closing and sending** are two steps in two modules. `journals` calls `periods.close`, then stores the rendered file and its own state. If the process dies in between, the period is closed, no journal is sent, and the same request finishes the work.

## The path of a request

`GET /api/v1/periods/periods/{id}`:

1. Caddy forwards `/api/v1/…` to the process that runs the module named next in the path. `/internal/` is never forwarded.
2. `platform/web` finds the route, which `periods` declared itself, and asks `accounts.authenticate` who holds the session. The answer is the scope: the user, and their role in each of their organisations. If the route names roles, the scope keeps only the organisations where the user has one of them; if none is left, the answer is `forbidden`.
3. The request type is filled from path, query and body, and the handler runs with the scope in its context.
4. The handler reads its own tables in `Store.Tx`, then calls `metering.days`, then computes in `periods/calc`. Calls to other modules stand before or between transactions, never inside.
5. The result type becomes JSON. A `fault` becomes a status and a body `{"error": {"kind", "code", "message", "data"}}` ([fields](api.md#conventions)); the interface translates `code`, for example `periods.period`. Any other error is logged and answered as `internal`.

| Kind | Status | Kind | Status |
| --- | --- | --- | --- |
| `sign_in` | 401 | `conflict` | 409 |
| `forbidden` | 403 | `limit` | 409 |
| `not_found` | 404 | `invalid` | 422 |
| `unavailable` | 503 | `internal` | 500 |

`unavailable` means that another process of the installation can't be reached. The interface says so and offers to try again.

A path begins with the module, so its name in the address is how the proxy finds the process. Work that takes longer than a page may wait, such as reading a file or making an Excel sheet, is answered at once with a record in the state `received` and done by an event.

## The path of an event

The two real days of 22 and 23 October 2026, whose readings came after the journal (E-02):

1. A file is uploaded for an organisation. `ingestion` asks `accounts.organisation` whether the user belongs to it; if not, the answer is "not found". In one transaction it then stores the import, the file and the event `ingestion.import_received.v1`. The same bytes sent again for the same organisation return the import that exists.
2. A worker takes the event and acts for that organisation alone. It finds the profile from the file: the one that can read it, finds a serial number in it, and has the model of the meter that `metering.find_meter` knows under this number ([all cases](../modules/ingestion/files.md#how-a-file-finds-its-profile-and-its-meter)). Nobody chooses a model when uploading.
3. The worker calls `metering.accept` with the import's id. This is one transaction in `metering`: a new revision for each day about which this import says something it hasn't said before, also if another file said the same ([why](../modules/metering/readings.md#which-value-counts)), and the event `metering.readings_accepted.v1` with the point and the first and last day.
4. `Finish` marks the import `accepted`. If something only a person can settle is missing, it marks it `waiting`, with a reason code and the serial number if one was found.
5. The consumer `periods.settle` finds the closed periods of the point that contain those days, asks `metering.days` for the values of now, and records a correction for each day whose value differs from the one in the statement, whether that was an estimate or a reading (D-25; [all kinds](../modules/periods/closing.md#changes-after-closing)). A day corrected by hand arrives the same way. The statement and the sent file stay as they are.

A waiting import is taken up again in two ways, both by publishing its event once more:

- **By itself, when what it waited for has changed.** The consumer `ingestion.import` also listens to `metering.meter_added.v1`, which carries the meter's id and serial number, and takes up the imports of that organisation that wait for this serial number. It is the same consumer as for new files, so a meter added while its file is being read is not missed. A replacement that brings a new device publishes this event too, beside `metering.meter_replaced.v1`. The other events are a corrected serial number or model, a restored point or building, and unlocked units ([list](../modules/ingestion/files.md#how-a-file-finds-its-profile-and-its-meter)).
- **By a person,** with `POST /api/v1/ingestion/imports/{id}/retry`, which also reads an accepted import again. That is the way after a new profile: a profile serves everybody, and background work never crosses from one organisation to the next.

If reading a file fails for a reason of our own eight times, the import is not left in `received`: the last attempt ends it with the code `ingestion.failed`: `waiting`, or `accepted` as before if it had brought readings already; and the cause is in the log.

If the process dies between two steps, the event is delivered again and the step repeats without a second effect. [ADR-0002](../../adr/0002-contracts-and-events.md) has the rules.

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

First ask whether it is one. A module has tables and rules of its own that change for their own reasons. A new kind of meter, format, protocol or form is not a module: [ADR-0004](../../adr/0004-configuration-and-drivers.md) says what it takes.

1. An ADR: what the module owns, whom it may call, what it publishes. Update both module tables.
2. `backend/internal/modules/<name>/` as above. The first migration needs no schema or role; the migration run makes both from the name.
3. One line in the list in `backend/internal/app/app.go`. Its place in the list is the order of migrations and nothing else.
4. `frontend/src/shared/i18n/ru/<name>.json`, and `make gen` for the API description and types.
5. Tests in `backend/tests/<name>/`, among them the module's routes asked by a user of another organisation.

Nothing else under `backend/` changes. If something does, the module reaches into another one. Once a module runs in a process of its own, `-run` in `deploy/compose.yaml` lists the modules by name, and the new one is added there.

### Example: water meters

"Add water meters" adds no module. A water meter is a meter, its readings are readings, and its report is a journal.

| Step | Where | Kind |
| --- | --- | --- |
| The quantities, such as `cold_water_volume` | they are there: the first migration of `metering` lists those for heat, water and electricity, and the texts are in `metering.json` | nothing |
| A profile for each model, made from a real export. We have none, so none is shipped | `device_profile`, through the interface | data |
| Totals and averages | `periods/calc` works by how a quantity adds up, so nothing changes | - |
| How a missing day of water is estimated, if it differs from heat | a rule in `periods/calc`, chosen by quantity | a feature in `periods` |
| The water supplier and its form | `supplier`, which is not only for heat, and `journal_template` | data |
| A test that sends a small made-up file of a water meter and reads its total. A script in `tools/reference/` holds the file and writes the total to `expected/` | `backend/tests/periods/` | test |

Rules for heat alone, such as the temperature difference or the correction for lost hours, name heat quantities and are skipped when a point has none. Water would become a module if it brought tables and rules that heat has no use for, for example norms per resident.

## Taking a module out

Which modules a process runs is a start-up setting. For `ingestion`:

1. In `deploy/compose.yaml`, give the existing service `server` the flag `-run accounts,metering,periods,journals`. Add a service `ingestion` from the same image with `-run ingestion -peers accounts=http://server:8080,metering=http://server:8080`. Both listen on `:8080` in the same internal network as Caddy and the database, and have the same `CALL_SECRET` and `DATABASE_URL`. `-peers` names the modules this process calls and does not run itself; `server` calls nothing in `ingestion` and needs none.
2. In `deploy/Caddyfile`, send `/api/v1/ingestion/*` to `ingestion:8080`, above the rule for the rest.
3. `server -migrate` still runs once, before both services start. It migrates every module, whatever `-run` says.
4. Keep `-pool` and `-workers` as they are at first, and set limits when there is a measurement to set them by.

Nothing under `backend/` changes. What still works while one of the two is down:

| Down | Works | Doesn't |
| --- | --- | --- |
| `ingestion` | everything in the other modules | uploading and looking at imports. The `Caddyfile` answers 503 with the usual body, kind `unavailable` and code `platform.unavailable`, whose text is in `common.json` |
| `server` | drivers go on fetching, and what they fetch is stored | every page. The `Caddyfile` gives the same 503 for every address under `/api/` whose process is down, and `ingestion` can't recognise a user without `accounts` and answers `unavailable`. Sessions are not cached, so that a revoked one ends at once |

Events wait as long as it takes. An unreachable process is not a failed attempt ([ADR-0002](../../adr/0002-contracts-and-events.md#decision)), so an outage parks nothing. All of `backend/tests` runs in this layout in every `make verify`, so it can't rot.

Two later steps are possible, and neither is prepared further than this:

- **Its own release rhythm.** Two versions then meet at the contract, for which [its rules for changes](../../adr/0002-contracts-and-events.md#decision) are made. Until then, both services get the same version in one deployment.
- **Its own database.** Its schema has no references to others and can be moved. Its events then need a relay between two sets of `platform` tables, a change in `platform/event`.

## Where the rest is settled

- Units, precision, and what a day is: [Data](data.md). Tables and fields: the `data.md` of each module. The checks on readings: [Checks on readings](../modules/metering/readings.md#checks-on-readings). The fields of a profile: [Device profiles](../modules/ingestion/device-profiles.md). The states of an import: [Files](../modules/ingestion/files.md#states-of-an-import).
- How a missing day is estimated and a difference settled: [Calculation](../modules/periods/calculation.md), [Closing and correcting](../modules/periods/closing.md). The spike copied days as the old journal does, only to have a number.
- How the PDF is made: [ADR-0009](../../adr/0009-pdf-from-the-excel-file.md).
- Addresses, and why they keep the module's name: [API](api.md).
- What the subscription counts and what its limit stops: [Subscription](../modules/accounts/subscription.md). Which facts are recorded: [What is recorded](../modules/accounts/record-of-changes.md#what-is-recorded).
- Deployment: [Releasing](../operations/releasing.md). Backups, and how long done events are kept: [Data, backups and mail](../operations/data-and-backups.md).
- Which event carries what: [Events and operations](events.md). Keys, locks and shapes: [Storage](storage.md). How the interface works: [How the interface works](../interface/frontend.md).
- Which test proves what, and where expected numbers come from: [Test cases](../development/test-cases.md).
- Branches, pull requests, which CI job runs which target, and what GitHub enforces: [Git and CI](../development/git-and-ci.md).
