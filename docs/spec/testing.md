# Testing

Summary: the kinds of tests and what each must catch, where expected numbers come from, the sample as a customer of the tests, the isolation suite, the cases every release must pass, how a session proves a screen, and which test holds each invariant and capability.
Read this when: you write a test, look for an expected number, add a route, a table, an event or a page, or have to show that something works.

How a feature is built test first, and which of its tests stay, is in the `/feature` skill. The rules for test code are in `.claude/rules/backend.md` and `frontend.md`. Choices without a source are mine.

## Kinds of tests

| Kind | Must catch | Where | Runs in |
| --- | --- | --- | --- |
| Reference | a rule that no longer gives the numbers of the customer's files | `tools/reference/`, `make reference-check` | 5 s |
| Module | a request, rule or event that does something else than its document says | `backend/tests/<module>/`, over HTTP against PostgreSQL, `make test-go` | 2 min, in both layouts |
| Isolation | anything of an organisation that reaches somebody else | `backend/tests/isolation/`, the same target | within these 2 min |
| Contract | an event or operation that has other fields than [contracts.md](contracts.md), a consumer that nobody declared, an effect that comes twice | `backend/tests/contracts/`, from the declarations in the code; each event is delivered twice | the same |
| Concurrent | two requests that undo each other ([list](data-model-storage.md#two-people-at-once)) | the module's folder: twenty at once, a hundred rounds | the same |
| Crash | half a step after the process died, a second effect of news that came twice | the module's folder; `world` stops the program between two steps | the same |
| Form | a cell, line or format of the printed journal that is not the expected one | `backend/tests/journals/`, with the real `pdf` | the same |
| Generated files | description, types, texts and code that disagree | `make gen-check` | 10 s |
| Story | a component that is broken, unreadable or unreachable in one of its states | `*.stories.ts`, in a browser, `make test-fe` | 2 min |
| Public page | a page that is empty without a script, too heavy, or not found by a search engine ([list](public-site.md#tests)) | `tests/e2e/site/`, against the web image, `make e2e` | 1 min |
| Journey | parts that work alone and not together | `tests/e2e/`, a browser against both images, `make e2e` | 3 min |
| Upgrade | a migration that breaks the version still serving (S-11) | `make upgrade-test` | 3 min |
| Load | one organisation that slows down the others (S-09) | `make load-test`, not part of `verify` | 10 min |

- `make verify` runs independent targets at the same time (`make -j5 verify`) and should stay under 10 minutes on a machine with 4 cores. A test that needs more than 5 seconds has to say why.
- **Tests set the clock.** `world` moves "now"; no test waits for time to pass, and none depends on today's date. For journeys, see [below](#the-clock-of-the-journeys).
- **Outside services are stand-ins** written after their documentation: T-Bank, the mail server. They can answer late, twice, wrongly and not at all, and record what they got. The PDF converter is the real one.
- A test makes what it needs through requests, never by writing into tables. Only the isolation and crash tests and that of I-02 look into the database.
- A test is worth keeping if somebody would be harmed by its loss. Each is seen failing once, by breaking the code it guards; a feature names in its pull request what no test guards.
- A test that fails now and then is repaired or deleted the same day. Nothing is run a second time to make it pass.

### The clock of the journeys

A journey runs against finished images, so nothing inside the program can be moved from the test. Therefore `server.Dockerfile` has a second target `test`: the same program built with the Go tag `testclock`. It adds one request, `PUT /api/v1/test/clock` with a moment, and nothing else. `make e2e` uses this image. Two tests keep it out of production: the image that is released answers 404 to this address, and one short journey (sign in, upload the sample CSV, open the day) runs on that image with the real clock.

## Where expected numbers come from

`tools/reference/` computes them from the customer's files, with its own code. `expected/*.json` is written by `make reference` only, and a hook refuses any other change.

- A test about a figure of a journal reads the expected value from there and never contains a number of its own. If the number isn't there, a case is added to `cases.py` first.
- Everything is compared exactly, as decimal numbers, not within a tolerance.
- If the product and the reference differ, one of the two misreads the spec. Find out which; the reference is changed only together with the sentence of the spec that was read wrongly, and the pull request says so.
- Money is computed there too (`money.json`), and so are the density (`density.json`) and the limits of the checks (`heat_check.json`, which holds on how many days each check asks).

| File | Holds |
| --- | --- |
| `readings_export.json` | the 34 days of the sample CSV as they must be read |
| `history.csv` | the 313 real days of the workbook, as a file of the meter, to be uploaded |
| `journals.json` | the 13 periods of the workbook as the platform makes them |
| `october_corrected.json`, `november.json`, `june_heat_off.json`, `june_meter_failed.json`, `june_corrected.json`, `exactly_15_days.json`, `over_15_days.json`, `failed_15_days.json`, `failed_16_days.json` | further periods, day by day |
| `form_*.json` | what stands in the cells and on the second sheet ([which journal](journals.md#what-stands-in-each-cell)) |
| `comparison.json`, `estimate_error.json`, `volume_as_mass.json` | what the documents quote; no test needs them |
| `water.json` | the made-up water meter of S-10 |

### A reference file against the program

The files were written before the [statement](data-model.md#the-statement) had its names, and a hook keeps them as they are. A test compares through one function, `world.SameStatement`, which knows these differences and no others:

| In the file | In the statement |
| --- | --- |
| `status` of a day | `status_codes`; a code marked `normal` is in neither |
| `correction`, one number | `correction.heat`. `measured_heat`, `hours_worked` and `failed_hours` are checked by the line on the [second sheet](journals.md#the-second-sheet) |
| `supplier_heat`, a number or nothing | `supplier_heat.heat` |
| no `month`, `meter_id`, `reading_id`, `opening_source`, `moved_end`, `splits`, `means.days`, `reason` | the test checks them against what it did itself |

Every other key has the same name, and a key that only one of the two has is a failure. Numbers are compared by their value: `121.950` in a file equals `121.95`.

### The sample as a customer

`world.Sample` brings the sample in the way a customer would, over HTTP, with made-up names: organisation "ООО Пример", building "ул. Примерная, 1", time zone Asia/Vladivostok, closing day 23, and on the clock 24 October 2026, 10:00. Reasons and texts that are printed are those of the reference (`build.py`): the split "начало отопления", the moved ends "по просьбе поставщика", the opening readings "табло прибора", the supplier's document "расчёт № 7 от 30.10.2026".

1. Add the meter Эльф-03, 19503113, with opening day 23 September 2025 and the `opening` of `10.25` in `journals.json`.
2. Record the reset: last day 23 March 2026, opening day 25 May 2026, `opening` of `06.26`.
3. Move the ends of June and July 2026 to the 22nd. Split October 2025 on the 30 September and October 2026 on the 6 October.
4. Upload `history.csv`. All its days are taken and no check asks.
5. Name `heat_off` for every day that needs a cause, and close the 13 periods in their order. The statements equal `journals.json`.

`world.October` stops before the last period, so that a test can close it itself. Then come `docs/discovery/sources/one_input_example1.csv` on 23 November, the correction of October, sent on 24 November, and November.

## The isolation suite

The one mistake that can't be taken back (S-03). It has two worlds with the same content, organisations A and B with one user each, a viewer of A who belongs to nothing else, a person who is viewer in A and keeper in B, and a platform administrator.

- **Every route.** The suite reads the list of routes that the program declares. For each it has one line that says how to call it with ids of A. The user of B calls it: the answer is `not_found`, byte for byte that for an id that never existed, and in lists nothing of A appears. A route without a line fails the suite, so a new one can't be forgotten. For routes with roles, the viewer of A asks as well and gets `platform.forbidden`; the person who has the role only in B gets `not_found`. Routes for platform administrators answer `platform.forbidden` to all others.
- **Every id in a body,** not only in the address: a point of A in a request for a building of B.
- **Every event.** An event that names organisation B and an id of A changes nothing in A.
- **Every link sent by mail:** the token of an invitation to A opens nothing of B, and a used one opens nothing.
- **Every file:** uploads, journals in both formats, old journals, exports. The ZIP of B is searched for a word that stands in each text field of A.
- **Every table** has row security, or stands on the list of open tables with the reason of [data-model.md](data-model.md#how-to-read-the-tables). A table with `organisation_id` that is on neither fails.
- **Support:** without an open access, with one, after its end, and from a second session of the same person.
- **Counts.** What a payer sees of organisations they don't belong to is their name and the number of units.

**The suite proves itself.** Each of the two protections must hold alone, and the suite must notice when both are gone ([ADR-0007](../adr/0007-users-and-organisations.md#decision)):

1. as the program is: everything passes;
2. with a database role that row security doesn't bind: everything still passes, so the filters in the queries are complete;
3. as the program's role and without any filter, table by table: `select`, `insert`, `update` and `delete` with the scope of B reach no row of A. The test finds the tables in the database, so it needs no line for a new one;
4. with that free role and a route that exists only in the test and has no filter: the suite must fail.

## Cases from the real files

Every release passes them. Files are those of the table above.

| Case | Expected |
| --- | --- |
| The sample CSV is uploaded | 34 days as in `readings_export.json`, 20 October to 22 November, month before day |
| It is uploaded again, and twice at the same moment | the same import, no new row |
| October 2026 is closed with readings up to the 21st | `journals.json`, `10.26 2`; 22 and 23 October repeat the 20th and 21st; mean t1 75.91 °C over 16 days, not 42.70 (E-03) |
| Then the sample CSV arrives | corrections for 22 and 23 October, none for 20 and 21; `october_corrected.json` |
| The corrected journal is sent, November closed | `november.json`; it opens with 194.311 Gcal; 23 November repeats the 22nd |
| The change of mode, 9 to 11 November | no check asks |
| June 2026 with each cause | `june_heat_off.json`, `june_meter_failed.json`; seven idle days are in no mean, none is ever repeated |
| June sent with the wrong cause, then the causes and one day corrected by hand | `june_corrected.json`, `form_june_corrected.json` |
| 15 and 16 days without readings | `exactly_15_days.json`, `over_15_days.json` |
| 15 and 16 days of a failed meter | `failed_15_days.json`, `failed_16_days.json` |
| 23 February 2026 | repeats the 22nd, not the 21st as the old sheet did (E-01) |
| All 13 periods | `journals.json`, every value of every day |
| The printed forms | `form_*.json`; and no number 0 where nothing was measured |
| Heat in GJ, t1 and t2 exchanged, V1 and V2 exchanged in a profile | the number of days on which each check asks, from `heat_check.json` |
| A water meter with running totals | `water.json` |
| The closing day changes from 23 to 28 while nothing is closed and October is split | the [example](periods.md#making-periods-anew): the first part keeps its id, the second is void, its messages are gone, and no mail goes twice for the same day |
| The page offers a consent or offer that was replaced meanwhile | `accounts.text_changed`, nothing stored, and the right version after the second try |
| `SIGN_UP` holds addresses | another address gets `accounts.not_open` and no mail, an invited one gets in; with `open` and a draft in production the program doesn't start |

## Files made to do harm

Beside the real files, `backend/tests/ingestion/` makes these and expects a reason and never a crash, a full memory or a wrong number: a workbook of 1 MB that unpacks to 2 GB, one with 100 000 parts, one with external entities, a CSV of one line of 20 MB, a file that ends in the middle, a wrong ending, zero bytes in a text. And a reason that begins with `=`, which has to come out of the full download as a text ([limits](operations-environments.md#files-from-outside)).

## How a session proves that a screen works

Nobody looks at the screen while it is built, so the proof has to be in the pull request.

1. **Stories** for each state of [States of a page](screens.md#states-of-a-page) that the part can have, with the longest real texts and numbers: an address of 300 characters, 34 days, `28 835,54`. They run in both themes with axe.
2. **A journey** in `tests/e2e/` that does what the capability says, as a person would: by roles and labels as they are read aloud, not by selectors. It ends where the user would see the result, and checks the stored effect through a second page or a download.
3. **By keyboard alone,** once for each page.
4. **Pictures:** `make screens` runs the journeys at 1280 and, for the pages of [On a phone](screens.md#on-a-phone), at 360 px, in both themes, with fonts loaded and a fixed clock, and writes them to `runs/shots/`, which git ignores. The session opens each one and looks at it before `design-reviewer` compares it with the approved picture.
5. **The month with 300 buildings:** the numbers of the groups and the first 50 rows are visible within 2 seconds on the CI machine, and each group's number equals the count of its rows.
6. **Motion,** where the page has any: see below.

### Motion

A still picture shows none of [screens-motion.md](screens-motion.md), so it is tested by what the browser reports. Journeys run with motion switched on, as most users have it; pictures are taken with Playwright's `animations: 'disabled'`, which puts every motion at its end.

- **Names and times:** a story `Motion` shows each entry of [the table](screens-motion.md#the-motions). Its test reads the table from the document, plays each entry and compares duration and curve: of keyframes and of script by the name `getAnimations()` gives, of a transition by its property on the entry's part; of a loop the time of one round. The same story runs with `reducedMotion: 'reduce'`: then nothing changes place, size or turn, except `spin`. A time or a curve outside `tokens.css` fails the linters: Stylelint in styles, ESLint for Tailwind's `duration-` and `ease-` classes.
- **The row stays:** the journey of C-07 opens and closes a day with the page scrolled to its middle; the row stands at the same pixel before and after. With the page at its very top, a `move` runs on the table whose first frame shows the row at its old place.
- **Nobody waits:** the same journey opens a day and presses the arrow down five times without a pause; the day five rows further down is open. It closes a dialog that is still coming.
- **Numbers don't run:** while a figure changes, its cell never holds a text other than the old and the new one.
- **Several at once:** the journey of C-17 presses Esc while periods are being closed, and all ticked ones are closed; after a search no row is ticked.
- **For the eye:** the session takes five pictures over the length of each motion of [opening a day](screens-motion.md#opening-a-day) and [from the last obstacle to the journal](screens-motion.md#from-the-last-obstacle-to-the-journal), and looks at them. The longest pause between two frames, at full speed and with the processor slowed down four times, is noted in the pull request that builds it, not tested in CI, because it depends on the machine.

## Which test holds each invariant

The tests are named after the invariant (`TestI04_ClosingCarriesOver`), so that a search finds them. What each does is in [data-model.md](data-model.md#invariants).

| Invariant | Test |
| --- | --- |
| I-01, I-15 | the isolation suite |
| I-02 | `journals`: compare bytes after everything that could change them; `update` and `delete` as the program's role |
| I-03 | `journals`: a period with all four sources, marks of the sheet against the statement |
| I-04 | `periods`: the 13 periods and the corrected October |
| I-05 | `periods`: 1 000 random orders of the changes to a point's days, with a fixed seed that is printed |
| I-06, I-10, I-11, I-16 | `periods`, one test each with a row for every condition |
| I-07 | `metering`: every row of the table in [Which value counts](metering.md#which-value-counts), and the origin of each value |
| I-08 | `accounts`: 200 additions at once in two organisations of one subscription |
| I-09 | `periods` and `journals`: each consumer gets each event twice, and dies after each step |
| I-12 | `ingestion`: the process dies in a file of 1 000 days |
| I-13 | `accounts`: `server -remove-closed` a day early, on the day, and with a stop in between |
| I-14 | `accounts`: notification twice, late, for an abandoned payment; the timer twice; another administrator |
| I-17 | `accounts`: a sign-up and an accepted invitation without the consent, a payment without the offer; the stored versions |

## Which test holds each capability

One journey in `tests/e2e/` for each row; the modules' own tests stand behind it.

| Capability | Journey ends when |
| --- | --- |
| C-01, C-03, C-04 | a stranger has signed up, created an organisation, a building and a meter, has signed in again with a new password, has replaced the meter, and has archived the building and brought it back |
| C-02 | an invited keeper has uploaded a file, is removed, and their next click asks them to sign in or shows nothing of the organisation |
| C-05, C-06 | five files are dropped: two accepted, one repeated, one of an unknown meter that is solved by adding it, one unreadable |
| C-07, C-08, C-16 | a day is corrected by hand, a file disagrees, the keeper chooses, and the day's panel names every origin |
| C-09, C-11, C-12 | June 2026 from the reset to its journal, once with each cause; October with 16 missing days and the supplier's heat |
| C-10, C-13, C-14 | October 2026 is closed, both files are downloaded, and the journal is marked as sent |
| C-15 | November's file arrives, October is corrected and sent, November is closed |
| C-17 | 300 buildings: the groups, the search, closing three at once |
| C-18 | an old journal is uploaded and comes back byte for byte |
| C-19 | the clock is set to two days before the due day, and the mail names the right buildings, once |
| C-20 | trial, payment, more units, renewal by the timer, fewer units, a failed charge, 14 days, lapse, payment |
| C-21 | the full download holds each kind of file; the organisation is closed, and its administrator still reads it |
| C-22 | an access is opened, support looks at two pages, both are listed, the access ends in mid-visit |
| C-23 | a made-up second format gets a profile in the interface, and a waiting file is read with it |
| C-24 | a second form is uploaded, tried, published, and a journal comes out in it |
| C-25 | prices are set, an invoice is entered for a customer, a refund is noted |
| C-26 | a visitor without an account opens an article, goes from it to the prices, sees the ones that were set, reads the offer, signs up with the consent, and is counted under that article |
