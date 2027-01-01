# Testing

Summary: the kinds of tests and what each must catch, the isolation suite, files made to do harm, and how a session proves a screen.
Read this when: you write a test, add a route, a table, an event or a page, or have to show that something works.

How a feature is built test first, and which of its tests stay, is in the `/feature` skill. The rules for test code are in `.claude/rules/backend.md` and `frontend.md`. Choices without a source are mine.

## Kinds of tests

| Kind | Must catch | Where | Runs in |
| --- | --- | --- | --- |
| Reference | a rule that no longer gives the numbers of the customer's files | `tools/reference/`, `make reference-check` | 5 s |
| Module | a request, rule or event that does something else than its document says | `backend/tests/<module>/`, over HTTP against PostgreSQL, `make test-go` | 2 min |
| Isolation | anything of an organisation that reaches somebody else | `backend/tests/isolation/`, the same target | within these 2 min |
| Contract | an event without a row under [Events](../system/architecture.md#events), a consumer that nobody declared, an effect that comes twice | `backend/tests/contracts/`, from the declarations in the code; each event is delivered twice | the same |
| Concurrent | two requests that undo each other ([list](../invariants.md#two-at-once), [the last administrator](../customers/access.md#members-and-invitations)) | the module's folder: twenty at once, a hundred rounds | the same |
| Crash | half a step after the process died, a second effect of news that came twice | the module's folder; `world` stops the program between two steps | the same |
| Form | a cell, line or format of the printed journal that is not the expected one | `backend/tests/journals/`, with the real `pdf` | the same |
| Generated files | description, types, texts and code that disagree | `make gen-check` | 10 s |
| Story | a component that is broken, unreadable or unreachable in one of its states | `*.stories.ts`, in a browser, `make test-fe` | 2 min |
| Public page | a page that is empty without a script, too heavy, or not found by a search engine ([list](../pages/public-site.md#good-when)) | `tests/e2e/site/`, against the web image, `make e2e` | 1 min |
| Journey | parts that work alone and not together | `tests/e2e/`, a browser against both images, `make e2e` | 3 min |
| Upgrade | a migration that breaks the version still serving (S-11) | `make upgrade-test` | 3 min |
| Load | one organisation that slows down the others (S-09) | `make load-test`, not part of `verify` | 10 min |

- `make verify` runs independent targets at the same time (`make -j5 verify`) and should stay under 10 minutes on a machine with 4 cores. A test that needs more than 5 seconds has to say why.
- **Tests set the clock.** `world` moves "now"; no test waits for time to pass, and none depends on today's date. For journeys, see [below](#the-clock-of-the-journeys).
- **Outside services are stand-ins** written after their documentation: T-Bank, the mail server, the state register. They can answer late, twice, wrongly and not at all, and record what they got. The PDF converter is the real one.
- **Whatever the program needs is made to fail once:** database, converter, mail, bank, scanner and disk each refuse, hang, answer nonsense and come back. After each the data is whole, the person has read a true sentence, and the work goes on by itself. [Most of the worst failures](../../research/running-it.md#which-tests-find-what-hurts) come from code that handles an error.
- A test makes what it needs through requests, never by writing into tables. Only the isolation and crash tests and that of I-02 look into the database.
- A test is worth keeping if somebody would be harmed by its loss. Each is seen failing once, by breaking the code it guards; a feature names in its pull request what no test guards.
- A test that fails now and then is repaired or deleted the same day. Nothing is run a second time to make it pass.

### The clock of the journeys

A journey runs against finished images, so nothing inside the program can be moved from the test. Therefore `server.Dockerfile` has a second target `test`: the same program built with the Go tag `testclock`. It adds one request, `PUT /api/v1/test/clock` with a moment, and nothing else. `make e2e` uses this image. Two tests keep it out of production: the image that is released answers 404 to this address, and one short journey (sign in, upload the sample CSV, open the day) runs on that image with the real clock.

## The isolation suite

The one mistake that can't be taken back (S-03). It has two worlds with the same content, organisations A and B with one user each, a viewer of A who belongs to nothing else, a person who is viewer in A and keeper in B, and a platform administrator.

- **Every route.** The suite reads the list of routes that the program declares. For each it has one line that says how to call it with ids of A. The user of B calls it: the answer is `not_found`, byte for byte that for an id that never existed, and in lists nothing of A appears. A route without a line fails the suite, so a new one can't be forgotten. For routes with roles, the viewer of A asks as well and gets `platform.forbidden`; the person who has the role only in B gets `not_found`. Routes for platform administrators answer `platform.forbidden` to all others.
- **Every id in a body,** not only in the address: a point of A in a request for a building of B.
- **Every event.** An event that names organisation B and an id of A changes nothing in A.
- **Every link sent by mail:** the token of an invitation to A opens nothing of B, and a used one opens nothing.
- **Every file:** uploads, journals in both formats, old journals, exports. The ZIP of B is searched for a word that stands in each text field of A.
- **Every table** has row security, or stands on the list of open tables with the reason ([ADR-0007](../../adr/0007-users-and-organisations.md#decision)). A table with `organisation_id` that is on neither fails.
- **Support:** without an open access, with one, after its end, and from a second session of the same person.
- **Counts.** What a payer sees of organisations they don't belong to is their name and the number of units.

**The suite proves itself.** Each of the two protections must hold alone, and the suite must notice when both are gone ([ADR-0007](../../adr/0007-users-and-organisations.md#decision)):

1. as the program is: everything passes;
2. with a database role that row security doesn't bind: everything still passes, so the filters in the queries are complete;
3. as the program's role and without any filter, table by table: `select`, `insert`, `update` and `delete` with the scope of B reach no row of A. The test finds the tables in the database, so it needs no line for a new one;
4. with that free role and a route that exists only in the test and has no filter: the suite must fail.

## Files made to do harm

Beside the real files, `backend/tests/ingestion/` makes these and expects a reason and never a crash, a full memory or a wrong number: a workbook of 1 MB that unpacks to 2 GB, one with 100 000 parts, one with external entities, a CSV of one line of 20 MB, a file that ends in the middle, a wrong ending, zero bytes in a text. And a reason that begins with `=`, which has to come out of the full download as a text ([limits](../operations/installation.md#files-from-outside)).

## How a session proves that a screen works

Nobody looks at the screen while it is built, so the proof has to be in the pull request.

1. **Stories** for each state the part can have, for the difficult ones each state of [its picture](../../design/behaviour.md): loading, empty, failed, refused, and [no value](../pages/working-pages.md#what-every-page-shows), with the longest real texts and numbers: an address of 300 characters, 34 days, `28 835,54`. They run in both themes with axe.
2. **A journey** in `tests/e2e/` that goes a row of [the journeys](test-cases.md#the-journeys), as a person would: by roles and labels as they are read aloud, not by selectors. It ends where the user would see the result, and checks the stored effect through a second page or a download.
3. **By keyboard alone,** once for each page, and once at a width of 320 px. What [Working pages](../pages/working-pages.md#good-when) lists for a session is checked with the first page that has it, and again when it changes.
4. **Pictures:** `make screens` runs the journeys at 1280 px wide, in the owner's window of 1100 by 530 ([PAGE-01](../pages/working-pages.md#what-every-page-shows)) and, for what is done [on a phone](../pages/working-pages.md#on-a-phone), at 360 px, in both themes, with fonts loaded and a fixed clock, and writes them to `runs/shots/`, which git ignores. The session opens each one beside the approved picture and names every difference in the pull request. In the owner's window it checks without a scroll: address, month, state and the next step are there.
5. **The month with 300 buildings:** the numbers of the groups and the first 50 rows are visible within 2 seconds on the CI machine, and each group's number equals the count of its rows.
6. **Motion,** where the page has any, [as follows](#motion).

### Motion

A still picture shows none of [it](../pages/working-pages.md#motion). Journeys run with motion switched on, as most people have it; pictures are taken with Playwright's `animations: 'disabled'`.

- Times and curves are those of [the table](../../design/motion.md#the-motions), and stand in `tokens.css` alone; the linters refuse one anywhere else.
- In the stories of all components, what changes under the pointer has a transition, and what vanishes leaves with a motion. With less motion wished for, nothing changes place, size or turn, except the sign of work in progress.
- A journey opens a day with the page scrolled to its middle: the row stands at the same pixel before and after. It then presses the arrow five times without a pause, and the day five rows on is open.
- While a figure changes, its cell never holds a text other than the old and the new one.
