# Technical targets

Summary: every speed, size and time the program and its operation are held to, on one page, with the place that explains each and what measures it.
Read this when: you choose between two ways to build something, a page feels slow, or you want to know what "fast enough" and "safe enough" mean here.

A target's home is the heading it links to: the reason and the conditions stand there, and it is changed there first. `make spec-check` refuses a number on this page that its home doesn't have.

"Measured by" is what the feature that first needs a target brings with it (our choice).

## Speed

| What | Target | Home | Measured by |
| --- | --- | --- | --- |
| The page of the month with 300 buildings | groups and first rows within 2 seconds | [Working pages](../pages/working-pages.md#speed-and-browsers) | the end-to-end test, on the CI machine |
| Somebody imports years of history: another user's upload | accepted within 5 seconds | [S-09](scenarios.md#architecture-scenarios) | `make load-test` |
| The same: another user's page | at most twice as long as on an idle system | [S-09](scenarios.md#architecture-scenarios) | `make load-test` |
| A public page on a slow phone | largest part drawn within 2.5 s, an answer to a touch within 200 ms, layout shift at most 0.05 | [Public site](../pages/public-site.md#look-and-weight) | CI |

## Size

| What | At most | Home | Measured by |
| --- | --- | --- | --- |
| First working page, compressed | 260 KB | [Working pages](../pages/working-pages.md#speed-and-browsers) | CI |
| Script of a public page, compressed | 60 KB on `/`, 25 KB elsewhere | [Public site](../pages/public-site.md#look-and-weight) | CI |
| All of a public page before one scrolls | 300 KB on `/`, 200 KB elsewhere | [Public site](../pages/public-site.md#look-and-weight) | CI |
| An uploaded file | 20 MB, 400 000 rows, read within 60 s | [Files from outside](../operations/installation.md#files-from-outside) | a test at each limit |
| A request, an upload, one question to the database | 30 s, 5 min, 10 s | [Limits](../operations/installation.md#limits) | a test at each limit |

From nine tenths of a limit for a page on, the build warns, so that the one who meets the limit isn't the one who pays for all before ([rule](../pages/working-pages.md#speed-and-browsers)).

## Being there

| What | Target | Home | Measured by |
| --- | --- | --- | --- |
| Keepers kept from working, 23rd to 26th | at most 1 hour | [Service targets](../operations/running.md#service-targets) | the service outside |
| The same on other days | at most half a day | [Service targets](../operations/running.md#service-targets) | the service outside |
| Until a dead site or a stuck file rings a phone | 3 minutes; 15 minutes | [Alarms](../operations/running.md#alarms) | the test of each alarm |
| Back after the server is lost for good | 4 hours | [Service targets](../operations/running.md#service-targets) | the rehearsal every month |
| Work lost with it | at most 5 minutes | [Backups](../operations/recovery.md#backups) | the rehearsal every month |
| Age of the oldest backup | at most 30 days | [Backups](../operations/recovery.md#backups) | the list of the morning |

## Safe and correct

These have no "at most": one case is a fault.

| What | Home | Measured by |
| --- | --- | --- |
| Figures that differ from the reference | [Test cases](../development/test-cases.md#where-expected-numbers-come-from) | every test about a figure, exact |
| A user who sees another organisation's data | [I-01](../invariants.md#invariants) | the isolation suite |
| A sent journal that changed by one byte | [I-02](../invariants.md#invariants) | a test, and [the daily check](../operations/running.md#the-daily-check-of-the-real-data) |
| A card charged twice | [I-14](../invariants.md#invariants) | a test with every message sent twice |
