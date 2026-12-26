# The specification, in writing order

Each entry says what the document must settle, not what the answer is. "Needs" are the documents that must be on `main` first; `02` and `05` can be written at the same time.

| Document | Needs | Reviewers |
| --- | --- | --- |
| [00-product](#00-product) | architecture | spec-critic |
| [01-domain-model](#01-domain-model) | 00 | spec-critic |
| [02-readings](#02-readings) | 01 | spec-critic, domain-auditor |
| [05-accounts](#05-accounts) | 01 | spec-critic |
| [03-periods](#03-periods) | 02 | spec-critic, domain-auditor |
| [04-journals](#04-journals) | 03 | spec-critic, domain-auditor |
| [06-api](#06-api) | 02, 04, 05 | spec-critic |
| [07-ux](#07-ux) | 04, 05, 06 | spec-critic |
| [08-testing](#08-testing) | 03, 06, 07 | spec-critic, domain-auditor |
| [09-operations](#09-operations) | architecture, 05 | spec-critic |

## 00-product

- Who uses it and for what: the person who keeps the journals, the one who signs, who runs an organisation, the platform's own support.
- What the first version does, and what it deliberately does not. The owner wants a general solution, so say which generality is built now and which is only not prevented.
- Three to six measures of success, each with today's value and how the product will measure it. The evidence gives some: 19 unmarked copies of days in 13 sheets, 7.0 % of the reported heat in them. Time per journal and the share the supplier returns must come from the owner.
- What happens to an organisation's existing journals.

## 01-domain-model

- Every entity, its fields with type and unit, its owner module, and its place under organisation and building.
- The difference between the place where heat is measured and the device that measures it. The device is replaced or reset, the place stays, and running totals restart.
- What is stored as received, what is derived, and what is frozen when a journal is sent.
- Units and precision for volume, mass, heat, temperature and hours, and where rounding is allowed.
- What a "day" is: time zone, the meter's report hour, and which day a reading stamped 0:00 belongs to.
- The invariants, numbered `I-01` onwards, each with the test that would break it. Isolation between organisations is the first.

## 02-readings

- The canonical quantities every meter is translated into, wide enough for water and electricity without a new table.
- What a device profile can describe (columns, units, header lines, encoding, decimal sign, date order, channels, status codes) and where it ends and a driver begins.
- How an administrator creates a profile and tries it on a sample file before anyone relies on it.
- The steps of an import from file to accepted readings, and what the person sees and decides at each.
- The same file twice; overlapping files; a later file with other values for a known day. Which value counts, and how the change is traced.
- The checks on readings, each with its limit, its severity and an example: continuity, date order, impossible or negative values, return above supply, heat that does not match volume and temperatures, totals that restart.
- Where each value came from: file, line, person, time.
- The contract a polling driver will have to meet later. Nothing else about polling.

## 03-periods

- How a period's first and last day are set. The sample has periods of 28 to 32 days ending on the 22nd or 23rd, two of them split when heating started.
- How a missing day is estimated, how it is marked, and until when it may stay an estimate.
- What happens when the real reading arrives after the journal was sent, shown with 22 and 23 October 2026.
- A meter replaced or reset inside a period or between two.
- Downtime: which status codes count, how hours are summed, when the correction of point 61 of the methodology applies, when the 15-day limit of point 62 does, and what a planned shutdown is. Use June 2026.
- Totals, averages and the carry-over from one period to the next. Averages over days with readings only.
- Volume and mass: which one each column holds, and the density formula if mass is computed (point 22).
- The states of a period and who may move it from one to the next.
- The reference script and its comparison with all 13 sheets, every difference explained.

## 04-journals

- What a journal template can express as data, and how the sample form is expressed in it.
- Template versions, and how a journal sent years ago is produced again unchanged.
- The fields a supplier requires, and what stops a journal that lacks one. In the sample the contract number, the identifier and all device settings are empty.
- The exact Excel and PDF output for the sample form, and the test that compares it with the original cell by cell.
- How estimates, corrections and downtime appear on the form in a way the supplier accepts.
- The states of a journal: draft, checked, sent, accepted, returned; signatures; what a correction after sending looks like.

## 05-accounts

- User, organisation, membership, building: who creates each, and what moving a building to another organisation does to its history.
- Roles, and one table of who may do what, down to each action the other documents name.
- Invitations, sign-in, sessions, leaving staff, and access for the platform's support with a trace of its use.
- Subscriptions by building or by meter: when units are counted, what the limit stops and what it never stops, what happens when payment lapses, and what an organisation can always take out.
- Which facts are kept as an audit log, and for how long.

## 06-api

- Conventions: addresses, errors, paging, time, units, versions, limits.
- Every endpoint: method, path, module, role, request, response, and what an id of another organisation returns.
- Which requests may be repeated safely, and how. Imports and exports as jobs: how a client follows one.
- How the routes are declared once per module, and how the OpenAPI document and the frontend types are generated from that.

## 07-ux

- The monthly round: how a person with 50 buildings sees which periods need them, problems first.
- Every screen with its purpose, content, states (loading, empty, error, no access) and exact Russian text.
- The month view: up to 32 days by the 18 columns of the form, ten of which the sample fills, with estimated, corrected and problem days recognisable without colour.
- The import with problems, the settling of estimates, and the creation of a device profile.
- Which tasks work on a phone. The rest are designed for 1280 px and wider.
- For each part of a screen, the DTF component it uses. DTF has no table, file upload or date picker: name the DTF parts each of these is made from.
- Keyboard use and accessibility.

## 08-testing

- The kinds of tests, what each must catch, where it runs and how long it may take. WTrain's guard and scratch tests are the starting point.
- The reference files as the only source of expected numbers.
- The isolation suite: every endpoint, job and export, asked with an id of another organisation.
- The cases from the real files that every release must pass, in a table.
- How an unattended session proves a screen works.
- A map from each invariant to its test.

## 09-operations

- Environments, deployment, and migrations while the previous version is still serving.
- Where data lives and any legal limits on that, backups, and how a restore is rehearsed.
- What is logged and measured, and what must never be.
- Secrets, limits per organisation, and what one heavy organisation can't do to the others.
- What wakes a person up, and what they do then.
