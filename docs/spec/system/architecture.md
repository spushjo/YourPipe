# Architecture

Summary: which module owns what, what each step that crosses a border belongs to, the path of a request and of an event, who reacts to which event, which locks are taken in which order, and how to add a module.
Read this when: you create a package, table, request or event and need to know where it belongs, or you need something from another module.

The decisions and their proof are in [docs/adr](../../adr/README.md); the situations they answer in [Architecture scenarios](scenarios.md). The short form for daily work is `.claude/rules/backend.md` and `.claude/rules/frontend.md`. The main records and their states are in [Data model](data-model.md), what requests share in [Requests](api.md), what happens in the browser in [How the frontend is built](frontend.md), speeds and sizes in [Technical targets](targets.md). Everything finer, such as columns, fields and error codes, is settled by whoever builds it, with the code. "Our choice" marks a rule that has no other source.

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

One program, one database, one proxy. `platform` is the technical base: it knows no module and no word of the business. The virus scanner is reached through it, because several modules take files; each keeps its own.

## Modules

| Module | Owns | Offers to others |
| --- | --- | --- |
| `accounts` | users, sessions, organisations, memberships, buildings, subscriptions with their terms, units and payments, support's access, messages, mails, the full download | who is asking; buildings by ids; whether something may be changed; claiming and releasing a unit; messages and mails to members; taking files for the full download |
| `metering` | metering points, meters, their replacement and verification, the list of quantities, every reading and running total ever received or typed, answers to checks on a day | the meters with a serial number; accepting readings; the days of a point; replacing a meter; checking days that aren't stored; verifications |
| `ingestion` | device models and profiles, samples, uploads, files and what became of each | nothing |
| `periods` | closing days, periods and their notes, causes, acts, the supplier's figures, answers to checks on a period, the frozen statement of a closed one, what needs correcting | closing a period; statements; the periods of a month with what keeps them open |
| `journals` | suppliers, due days, contract data, templates, journals with files and marks, old journals, ticked lists that are being closed | nothing |

Who may call whom is in [ADR-0001](../../adr/0001-one-program-made-of-modules.md#decision): `metering` calls `accounts`; `ingestion` and `periods` call these two; `journals` calls `accounts` and `periods`. Two modules may not give a table the same name; names are those of the [glossary](../../discovery/glossary.md). Each module writes its own part of the [record of changes](../customers/access.md#the-record-of-changes), in the transaction of the change: sent to `accounts` by a call, an entry would be lost when the process dies between the two.

### Which module does what

**Figures**

- An **estimate**, a share of a running total and a mass exist only in `periods`. `metering` holds what a meter or a person said and nothing else, so none of them can be taken for a reading.
- **Whether a line can be read** is judged in `ingestion`; whether a day is plausible in `metering`, because it takes the days before; **`mass_balance` in `periods`**, because it is [judged over the period](../numbers.md#checks).
- **The density of water** is needed twice, for the mass of a day and for `heat_mismatch`. The one function for it stands in the contract of `metering`, where `periods` may use it (our choice).
- The **status codes** of a model are translated by its profile in `ingestion`. What lost hours mean for the figures is decided in `periods`.
- **"The meter did not work"** for days without a line is a request to `periods`: it has `metering` store the typed days, then keeps the cause.
- **The way of estimating** belongs to [the form](../meters/models-and-forms.md#a-second-form) and so to `journals`, but `periods` needs it and may not ask. So `journals` tells `periods` which way counts for a building as soon as its supplier or its form changes, in a step that is repeated after a crash. `periods` keeps it and uses it for open periods; until it was told something else, it takes the mean (our choice).
- **Replacing a meter** is a request to `periods`, which knows the closed periods and then calls `metering`.
- A **statement** is the frozen result of a period, with the id of the reading behind each value and the version of the rules. A **journal** is the document made from it.

**Pages and steps that need several modules**

- **What keeps a period open** has two owners. Whether [the corrected journal of the period before is sent, or its returned one replaced](../journal/month.md#what-keeps-a-period-open), only `journals` knows; the rest is `periods`. So closing is a request to `journals`, which looks at its own part and then calls `periods.close`; the page of a period and that of the month show both parts together. A mark can't be taken back while the next period is being closed ([locks](#locks)).
- **Closing and making the journal** are two steps in two modules. If the process dies in between, the period is closed, and the same request finishes the work.
- **The page of the month, its groups, and closing a ticked list** belong to `journals`: only it knows what was sent. So do the list of buildings with what each lacks, and [what is left undone](../customers/buildings-and-meters.md#archiving-and-bringing-back) before one is archived or locked, or the organisation closed: supplier, due day, contract data and marks are its own, the rest lies along its arrows (our choice).
- **Correcting a meter** is done by `metering`, and what follows for the periods is asked of `periods` before. Only the opening day is a request to `periods`, like a replacement, because it alone knows whether the first period is closed (our choice).
- **Bringing a building back** is a request to `metering`. It holds the numbers that must still be free, and `accounts`, which owns the building, may not ask it. It looks at the numbers first and then has `accounts` bring the building back; if either refuses, nothing has changed (our choice).
- **The answer to an upload in buildings** comes in two parts: `ingestion` says which files brought which points, `journals` in which state the periods of all buildings are. Each count comes finished from the server; no file changes the second part.
- **The one mail of the morning is put together by `journals`**, because every fact in it lies along its arrows: due dates and returns are its own, missing days and corrections come from `periods`, verifications through `periods` from `metering`. It hands `accounts` one mail with the organisation and the day as its key, so a repeat sends none. What a mail named counts as said only once it was sent; `accounts` keeps that and answers the question before the next one (our choice; [the rules](../journal/notifications.md#messages-and-the-mail-of-the-morning)).
- **The record of changes** has a part in each module, and no module may call all the others. So each answers for its own part, in one shape that `platform` gives, and the page of the history puts the parts together by their moments (our choice).
- **The probe** and other commands that run through several modules stand in `internal/app`, the one place that knows them all. For it, and for trying a profile or a form, `ingestion`, `periods` and `journals` each can do their part without storing anything.

**Belonging**

- A **file belongs to an organisation from the start.** Whoever uploads it names one, and it must be theirs. The meter is looked for in that organisation only.
- **Work at a set time** begins with a timer in `accounts`; the others listen to `accounts.day_started.v1` ([ADR-0008](../../adr/0008-work-at-a-set-time.md)). What a date alone decides, such as the end of a paid term, is read from the date and waits for no timer.

## The path of a request

`GET /api/v1/periods/periods/{id}`:

1. Caddy forwards `/api/v1/…`. The path begins with the module's name, which is how the proxy would find another process. `/internal/` is never forwarded.
2. `platform/web` finds the route, which `periods` declared itself, and asks `accounts` who holds the session. The answer is the scope: the user, and their role in each of their organisations. If the route names roles, the scope keeps only the organisations where the user has one of them; if none is left, the answer is `forbidden`. A record of an organisation in which only the role is missing is `not_found`.
3. The handler reads its own tables in `Store.Tx`, then calls `metering`, then computes in `periods/calc`. Calls to other modules stand before or between transactions, never inside.
4. The result becomes JSON, a `fault` an error in [the one shape all have](api.md#errors). What every request shares is in [Requests](api.md#what-all-requests-share).

## The path of an event

The two real days of 22 and 23 October 2026, whose readings came after the journal (E-02):

1. A file is uploaded. In one transaction `ingestion` stores the file, its place in the upload and the event `ingestion.import_received.v1`. The same bytes sent again return what exists.
2. A worker takes the event and acts for that organisation alone. It finds [the profile and the meter](../meters/models-and-forms.md#which-profile-and-which-meter).
3. It calls `metering` to accept the readings: **one transaction for all points of the file**, so that two inputs come in together or not at all. The call carries the moment of the upload and what else decides [which value counts](../numbers.md#which-value-counts), because files may be read in any order (I-16). With the readings, `metering.readings_accepted.v1` is stored for each point.
4. The import is marked as accepted, or as waiting with its reason.
5. `periods.settle` looks at the closed periods with those days and compares them with the values of now. Here only estimates were replaced, so nothing needs correcting: the open November [shows the line](../journal/corrections.md#readings-that-arrive-after-sending) the next time somebody looks, since the settlement of an open period is computed each time (D-41). Another value for the 21st would have made it publish `periods.correction_found.v1`. The statement and the sent file stay as they are.

If the process dies between two steps, the event is delivered again and the step repeats without a second effect. If reading fails for a reason of our own after the last attempt, the file waits and says so. [ADR-0002](../../adr/0002-contracts-and-events.md) has the rules.

## Events

An event says that something changed, never what holds now: whoever hears it asks. So one that comes late, twice or after its opposite does no harm. The names are a proposal for whoever builds them first; what has to follow is not. A new one gets its row here in the same pull request.

| Event | When | What follows |
| --- | --- | --- |
| `ingestion.import_received.v1` | a file came, or is to be read again | `ingestion.import` reads it |
| `metering.meter_added.v1`, `metering.meter_changed.v1`, `metering.meter_replaced.v1` | a meter came, was [corrected](../customers/buildings-and-meters.md#correcting-what-was-typed), replaced or reset, or that was taken back | `ingestion.import` takes up the files that wait for it, and after a wrong number those it had; `periods.begin` makes the periods that should exist; `periods.settle` compares |
| `metering.readings_accepted.v1` | the value that counts changed on some days, or a choice between two arose or is gone | `periods.settle` compares; messages about missing days go |
| `metering.verification_changed.v1` | a verification was entered or found | messages about it come or go |
| `accounts.building_restored.v1`, `metering.point_restored.v1`, `accounts.units_changed.v1` | brought back; locked or unlocked by the subscription | `ingestion.import` takes up what waited; `periods.begin` |
| `accounts.building_archived.v1`, `metering.point_archived.v1` | archived | its messages go |
| `periods.periods_changed.v1` | open periods were made anew, moved, split or joined | messages about days that are no last day any more go |
| `periods.period_closed.v1` | closed, also anew | `periods.settle` compares this one and the next, for readings that arrived meanwhile |
| `periods.correction_found.v1`, `periods.correction_settled.v1` | a closed period needs correcting, or does no more | `journals.notices`: message, group of the month, next mail |
| `journals.list_confirmed.v1` | somebody confirmed a [ticked list](../journal/many-buildings.md#closing-many) | `journals.close_list` closes one period after the other and asks `accounts` for the person's role before each |
| `journals.journal_requested.v1` | a period was closed or a journal ordered anew | `journals.make` makes both files; `accounts.trial` ends the trial with the first journal of a second month |
| `journals.journal_marked.v1` | sent, accepted, returned, or taken back | `journals.notices` |
| `ingestion.profile_published.v1` | a profile can read a model for which this organisation handed over a file; one event for each such organisation | message to whoever handed it over |
| `accounts.day_started.v1` | it is past 9:00 in the organisation's time zone, once a day | `periods.begin`, then the messages that are due; `journals.morning` writes the mail; `metering.look_up` asks the register; `accounts.daily` deletes what has run out |
| `accounts.role_due.v1` | [nobody refused](../customers/new-administrator.md#members-ask-for-the-role) until day 15 began | `accounts` gives the role, unless a refusal came first. The moment lies in the open table that [the timer](../../adr/0008-work-at-a-set-time.md#decision) reads |
| `accounts.coverage_changed.v1` | the subscription is overdue, lapsed, taken over, given up or paid again | mail and strip for the administrators |
| `accounts.organisation_closed.v1` | closed | `ingestion.import` drops what waits; a running list stops |
| `accounts.export_requested.v1` | somebody asked for the full download | each module hands over its files |

- Within one consumer the events of an organisation are handled in their order; between two consumers there is none. So `journals.morning` relies on no other consumer: it asks `periods`, which counts the periods that should exist by today, whether or not `periods.begin` has run.
- A consumer that needs today's date takes the day from the event.
- After its last attempt a consumer writes the failure where a person looks for it: into the file, the journal, the list or the download. Otherwise the event stands on [the list of the morning](../operations/running.md#the-list-of-the-morning).

## Locks

A step that reads something and then writes because of what it read takes a lock first, `tx.Lock(name, id)`; it ends with the transaction. A lock on a row isn't possible on most tables: the program may not change rows of an append-only table, and PostgreSQL asks for that right.

| Lock | Protects |
| --- | --- |
| `metering.serial`, over organisation and number in lower case | one device for each [number and model](../customers/buildings-and-meters.md#the-place-and-the-device) |
| `metering.point` | which value counts on a day; "somebody else changed it meanwhile" |
| `periods.point` | the chain of periods and their statements; a closing day locks every point of its building |
| `journals.point` | the marks and corrected journals of a meter's periods, from the look at the period before until the new journal is ordered |
| `ingestion.import` | the state of a file |
| the row of the subscription, `for update` ([ADR-0007](../../adr/0007-users-and-organisations.md#decision)) | the used units |
| `accounts.organisation` | one administrator remains; a refusal and the role's day |

- Several are taken in the order of the table, and several of one kind in the order of their ids. A read takes none.
- **No lock lasts over a call to another module**, because [no call happens inside a transaction](../../adr/0002-contracts-and-events.md#decision). Where a step has to hold something meanwhile, it stores that it has begun, as `journals` does for a point while it closes, and a repeat finishes it.
- What was read from another module can be old by the time it is stored. For a statement `periods.settle` repairs it after `periods.period_closed.v1`.

## Inside a module

`module.go` with what it offers and listens to, one file per topic with handler, rule and SQL together, `contract/` for others, numbered `migrations/`. In `periods`, `calc/` holds the pure rules, without clock and database. No layers, no interface with one implementation.

## Adding a module

First ask whether it is one. A module has tables and rules of its own that change for their own reasons. A new kind of meter, format, protocol or form is not a module: [ADR-0004](../../adr/0004-configuration-and-drivers.md) says what it takes. Neither is water, whose quantities are in the list already.

1. An ADR: what it owns, whom it may call, what it publishes. Update both module tables.
2. `backend/internal/modules/<name>/`. The migration run makes schema and role from the name.
3. One line in the list in `backend/internal/app/app.go`; its place is the order of migrations and nothing else.
4. `frontend/src/shared/i18n/ru/<name>.json`, and `make gen`.
5. Tests in `backend/tests/<name>/`, among them its routes asked by a user of another organisation.

If anything else under `backend/` changes, the module reaches into another one.

## Taking a module out

Comes with our own fetching of readings (D-56, D-11). Which modules a process runs is a start-up setting, and calls to the others then go over HTTP: the spike ran `ingestion` apart with 0 changed files ([measured](../../adr/0001-one-program-made-of-modules.md#measured)). Until then only the rule that calls go through contracts keeps it possible.
