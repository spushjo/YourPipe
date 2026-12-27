# The specification, in writing order

Fifteen documents, beside `architecture.md` and `scenarios.md`, which exist. Each says what it must settle, not what the answer is.

A module has the document of its name: `accounts`, `metering`, `ingestion`, `periods`, `journals`. Whoever builds in a module finds its rules there. The other ten are about the whole product. A document that outgrows 400 lines is split by topic into `<document>-<topic>.md`, linked from the first.

| What | Has its home in | The others |
| --- | --- | --- |
| Why a thing exists and for whom | `product` | name the capability, `C-NN` |
| An entity, its fields, types and units | `data-model` | use the names |
| A rule, its limits and its error codes | the module's document | link to the heading |
| A request, and what its errors hold | `api` | name the action |
| An event, a consumer, a call between modules | `contracts` | name it |
| How the interface fetches, fails and keeps what was typed | `frontend` | link to the heading |
| A Russian text | `screens`; for the printed form, `journals` | name the error code or the element |

## product

The page the owner reads in full, and every later choice is measured against. In plain words, at most 150 lines, without tables of the database or names of endpoints.

- The problem, told with October 2026: what one person does today, where the numbers go wrong, and what that costs whom.
- Who uses it, what each wants to be finished with, and what they fear: the person who keeps the journals, the one who signs, who runs an organisation, the platform administrator. And the supplier, who only receives.
- The promise in one sentence, and three to five principles that settle a dispute between two good answers, such as "an estimate is always recognisable, even if the journal looks worse". Each names what it costs.
- Three to five journeys, step by step, with the real files: a month from the export to the sent journal; readings that arrive after sending; an organisation from sign-up to its first journal, contract data and opening readings included; a new meter model. Later documents are checked against them.
- The capabilities of the first version, numbered `C-01` onwards, one line each: who can do what, and how one would see that it works. The backlog covers these.
- What it deliberately does not do, and for each whether it is only not built or also not prevented. The owner wants a general solution, so say which generality is built now.
- Three to six measures of success, each with today's value and how the product measures it. The evidence gives some: 19 unmarked copies of days in 13 sheets, 7.0 % of the reported heat in them. Time per journal and the share the supplier returns must come from the owner.

## data-model

- Every entity, its fields with type and unit, its owner module, and its place under organisation and building.
- The difference between the place where heat is measured and the device that measures it. The device is replaced or reset, the place stays, and running totals restart.
- What is stored as received, what is derived, and what is frozen when a period is closed and when a journal is sent.
- The list of quantities for heat, water and electricity, each with its unit and how it adds up.
- Units and precision for volume, mass, heat, temperature and hours, and where rounding is allowed.
- What a "day" is: time zone, the meter's report hour, and which day a reading stamped 0:00 belongs to.
- The states of everything that has states, in one place: who or what moves it from one to the next, and what can't be undone.
- Unique keys and indexes, the shape of every `jsonb` field, and what happens when two requests, or a request and background work, change the same thing at once.
- The invariants, numbered `I-01` onwards, each with the test that would break it. Isolation between organisations is the first.

## accounts

- User, organisation, membership, building: who creates each, how one is changed, archived or removed.
- Roles, and one table of who may do what, down to each action the other documents name.
- Invitations, sign-in, a forgotten password, sessions, leaving staff, and access for the platform's support with a trace of its use.
- Subscriptions by building or by meter: when units are counted, what the limit stops and what it never stops, how a payment becomes known, what happens when it lapses, and what an organisation can always take out.
- Which facts are kept as an audit log, by which module, and for how long.
- Personal data: what is stored about users and signers, and what remains when one asks to be removed. What people agree to, where, and how it is proved.

## metering

- Metering points and meters: adding one, replacing or resetting the device, and where the first opening readings come from when there is no journal before.
- Which value counts when the same day arrives again with other values, how the change is traced, and what a person may enter or correct by hand.
- The checks on readings, each with its limit, its severity, its code and an example: continuity, impossible or negative values, return above supply, heat that does not match volume and temperatures, totals that restart. And one that must stay quiet: the change of mode in November 2026.
- What each severity stops, and who may go on in spite of it.
- Where each value came from: file, line, person, time.

## ingestion

- What a device profile can describe (columns, units, header lines, encoding, decimal sign, date order, channels, status codes) and where it ends and a driver begins. The profile of the sample's Эльф-03, complete.
- How a platform administrator creates a profile and tries it on a sample file before anyone relies on it. What a new version of a profile does to earlier imports.
- The steps of an import from file to accepted readings, and what the person sees and decides at each. The states beside `received`, `waiting` and `accepted`.
- The same file twice; overlapping files; several files at once; a file for an unknown meter; two profiles that both read it; one bad line among good ones; dates that could be either order.
- The contract a polling driver will have to meet later. Nothing else about polling.

## periods

- How a period's first and last day are set. The sample has periods of 28 to 32 days ending on the 22nd or 23rd, two of them split when heating started.
- How a missing day is estimated, how it is marked, and until when it may stay an estimate.
- What happens when the real reading arrives after the journal was sent, shown with 22 and 23 October 2026.
- A meter replaced or reset inside a period or between two. Days that no period covers, as in spring 2026.
- Downtime: which status codes count, how hours are summed, when the correction of point 61 of the methodology applies, when the 15-day limit of point 62 does, and what a planned shutdown is. Use June 2026.
- Totals, averages and the carry-over from one period to the next. Averages over days with readings only.
- Volume and mass: which one each column holds, and the density formula if mass is computed (point 22).
- What closing a period checks, and what it freezes.
- The reference scripts and their comparison with all 13 sheets, every difference explained.

## journals

- What a journal template can express as data, how the sample form is expressed in it, and how a platform administrator makes and tries a new one.
- Template versions, and how a journal sent years ago is produced again unchanged.
- The fields a supplier requires, who enters them and when, and what stops a journal that lacks one. In the sample the contract number, the identifier and all device settings are empty.
- The exact Excel and PDF output for the sample form, how the PDF is made, and the test that compares the Excel file with the original cell by cell.
- How estimates, corrections and downtime appear on the form in a way the supplier accepts.
- How a journal is checked, signed, sent, accepted or returned, and what a correction after sending looks like.
- What happens to the journals an organisation already has: kept as files, read in, or left where they are.

## contracts

- Every event with its fields, who publishes it when, and every consumer that gets it.
- Every consumer: what it does for each event, in which order, the key that makes a repeat harmless, and what it leaves behind when it fails for good.
- Every operation between modules: fields, answer, faults, callers, and what a repeat does.

## api

- Conventions: addresses, and whether they keep the module's name as in `/api/v1/periods/periods/{id}`; names of fields and error codes; paging, time, units, versions, limits.
- For each error code, the data its text needs.
- Every request in a table for each module: method, path written out, who may, what it does, the entity or fields it takes and gives, its error codes. The exact types are not repeated here: `data-model` has the fields, and once a module is built, its generated description in `backend/api/` is exact.
- What an id of another organisation returns.
- Which requests may be repeated safely, and how. Imports and exports as jobs: how a client follows one.
- How the routes are declared once per module, and how the OpenAPI document and the frontend types are generated from that.

## screens

- The monthly round: how a person with 50 buildings sees which periods need them, problems first.
- A map of the screens, then each with its purpose, its journey and capability, content, states (loading, empty, error, no access) and exact Russian text, the text for every error code included.
- The month view: up to 32 days by the 18 columns of the form, ten of which the sample fills, with estimated, corrected and problem days recognisable without colour.
- The first day of a new organisation, when everything is empty.
- The import with problems, the settling of estimates, and the creation of a device profile.
- What the product tells people unasked, how and when: a period that ends without readings, a returned journal, a subscription about to lapse.
- Which tasks work on a phone, and at what width. The rest are designed for 1280 px and wider. Whether there is a dark theme.
- For each part of a screen, the DTF component it uses. DTF has no table, file upload or date picker: name the DTF parts each of these is made from.
- Keyboard use and accessibility.
- What moves, why, how long and in which order, and what happens for people who want less motion.

## frontend

- Every address with its page and who may open it, where one lands after signing in, and what a mailed link opens.
- How data is fetched, what is fetched again after an action and after background work, and what is never shown before the server has said so.
- A session that ends, a connection that breaks, a new version, an error in the browser itself.
- Forms, files, numbers, days, time zones, plurals.
- Supported browsers, and how heavy a page may be.

## public-site

- Whom the pages for people without an account have to convince, and what may be claimed.
- Every page with address, title, description and content; the legal texts and who writes them.
- What search engines need, and how it is proved. How the pages are built so that they stand without a script.
- What has to impress, and its limits in weight and motion.
- What is measured without following anybody.

## testing

- The kinds of tests, what each must catch, where it runs and how long it may take. WTrain's guard and scratch tests are the starting point.
- The reference files as the only source of expected numbers.
- The isolation suite: every request, job and export, asked with an id of another organisation.
- The cases from the real files that every release must pass, in a table.
- How an unattended session proves a screen works.
- A map from each invariant and each capability to its test.

## operations

- Environments, one for the owner to look at among them, with their stand-ins and data; deployment, and migrations while the previous version is still serving.
- What the proxy answers, the headers for security, and limits for files made to do harm.
- What has to be true before the first customer, and who sees to it.
- Where data lives and any legal limits on that, personal data included; backups, and how a restore is rehearsed.
- How the product sends mail, and what still works while it can't.
- What is logged and measured, the measures of success among them, and what must never be.
- Secrets, limits per organisation, and what one heavy organisation can't do to the others.
- What wakes a person up, and what they do then.

## git-and-ci

How the sessions work together, not what the product does. `operations` begins where this ends, with the merged commit.

- Names of branches, commits and scopes; what a pull request holds; how it is merged, and how a merged change is taken back.
- What happens to an open branch when `main` moves on, with and without a conflict.
- What GitHub itself enforces, setting by setting, and how one sees that it does.
- The jobs of CI, what each runs and when it is left out, and how it stays at least as strict as `make verify`.
- What a session does when a check is red, red only in CI, red now and then, or never ran.
- What CI may cost in a month.
