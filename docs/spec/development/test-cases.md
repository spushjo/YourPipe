# Test cases

Summary: where expected numbers come from, the sample as a customer, the cases every release must pass, and which test holds each invariant and capability.
Read this when: you look for an expected number, or for the test that a rule or a capability needs.

Choices without a source are mine.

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
| `export_messy.csv` | the same 34 days, written untidily (made up); to be uploaded, and read as `readings_export.json` |
| `journals.json` | the 13 periods of the workbook as the platform makes them, each with the readings of its time |
| `october.json`, `november.json` | [the journey](../month.md#the-journey): October with two estimated days, November with the line for them |
| `october_remade.json`, `november_after_remade.json` | the same if October was not handed over and is closed anew |
| `october_corrected.json`, `november_after_corrected.json` | the same if the later file has another value for 21 October (made up) |
| `october_gap_inside.json` | a gap with full days on both sides |
| `june_heat_off.json`, `june_meter_failed.json`, `june_corrected.json`, `exactly_15_days.json`, `over_15_days.json`, `failed_15_days.json`, `failed_16_days.json` | further periods, day by day |
| `form_*.json` | what stands in the cells and on the second sheet ([which journal](../printed-journal.md#the-form)) |
| `comparison.json`, `estimate_error.json`, `volume_as_mass.json` | what the documents quote; no test needs them |
| `screen.json` | [figures and dates](../working-pages.md#figures-and-dates): what a field makes of what is typed, and how a page writes a value (made up) |
| `water.json` | the made-up water meter of S-10 |

### A reference file against the program

The names inside the files are the reference's own. A test compares through one function that knows how the program calls each thing; a figure that only one of the two has is a failure. Numbers are compared by their value: `121.950` equals `121.95`.

### The sample as a customer

`world.Sample` brings the sample in the way a customer would, over HTTP, with made-up names: organisation "ООО Пример", building "ул. Примерная, 1", time zone Asia/Vladivostok, closing day 23, and on the clock 24 October 2026, 10:00. Reasons and texts that are printed are those of the reference (`build.py`): the split "начало отопления", the moved ends "по просьбе поставщика", the opening readings "табло прибора", the supplier's document "расчёт № 7 от 30.10.2026".

1. Add the meter Эльф-03, 19503113, with opening day 23 September 2025 and the `opening` of `10.25` in `journals.json`.
2. Record the reset: last day 23 March 2026, opening day 25 May 2026, `opening` of `06.26`.
3. Move the ends of June and July 2026 to the 22nd. Split October 2025 on the 30 September and October 2026 on the 6 October.
4. Upload `history.csv`. All its days are taken and no check asks.
5. Name `heat_off` for every day that needs a cause, and close the 13 periods in their order. The figures equal `journals.json`.

That needs `hard-months`. Until then, and for every test of the month, `world.October` starts as [the journey](../month.md#the-journey) does: opening readings of 5 October 2026, then `history.csv` on 24 October. Then comes `docs/discovery/sources/one_input_example1.csv` on 23 November.

## Cases from the real files

Every release passes them. Files are those of [Where expected numbers come from](#where-expected-numbers-come-from).

| Case | Expected |
| --- | --- |
| The sample CSV is uploaded | 34 days as in `readings_export.json`, 20 October to 22 November, month before day |
| It is uploaded again, and twice at the same moment | the same import, no new row |
| October 2026 is closed with readings up to the 21st | `october.json`; 22 and 23 October are each the mean of the 19th to the 21st; mean t1 75.91 °C over 16 days, not 42.70 (E-03) |
| It is sent, then the sample CSV arrives, and November is closed | no correction; the line for 22 and 23 October; `november.json` |
| The same, but October was not handed over and is closed anew | `october_remade.json`, `november_after_remade.json`; no line, no number used up |
| The same file with 2.79 Gcal on 21 October, after sending | October needs a corrected journal, November can't be closed before it is sent; `october_corrected.json`, `form_october_corrected.json`, `november_after_corrected.json` |
| The same, but November had been sent already | both are corrected, October first; `form_november_corrected.json` |
| 12 and 13 October are missing as well | `october_gap_inside.json` |
| The change of mode, 9 to 11 November | no check asks |
| June 2026 with each cause | `june_heat_off.json`, `june_meter_failed.json`; seven idle days are in no mean, and none feeds an estimate |
| June sent with the wrong cause, then the causes and one day corrected by hand | `june_corrected.json`, `form_june_corrected.json` |
| 15 and 16 days without readings | `exactly_15_days.json`, `over_15_days.json` |
| 15 and 16 days of a failed meter | `failed_15_days.json`, `failed_16_days.json` |
| All 13 periods | `journals.json`, every value of every day |
| The printed forms | `form_*.json`; and no number 0 where nothing was measured |
| Heat in GJ, t1 and t2 exchanged, V1 and V2 exchanged in a profile | the number of days on which each check asks, from `heat_check.json` |
| A water meter with running totals | `screen.json` | [figures and dates](../working-pages.md#figures-and-dates): what a field makes of what is typed, and how a page writes a value (made up) |
| `water.json` |
| The closing day changes from 23 to 28 while nothing is closed and October is split | the [example](../modules/periods/dates.md#making-periods-anew): the first part keeps its id, the second is void, its messages are gone, and no mail goes twice for the same day |
| The page offers a consent or offer that was replaced meanwhile | `accounts.text_changed`, nothing stored, and the right version after the second try |
| `SIGN_UP` holds addresses | another address gets `accounts.not_open` and no mail, an invited one gets in; with `open` and a draft in production the program doesn't start |

## Which test holds each invariant

The tests are named after the invariant (`TestI04_ClosingCarriesOver`), so that a search finds them. What each does is in [Invariants](../invariants.md#invariants).

| Invariant | Test |
| --- | --- |
| I-01, I-15 | the isolation suite |
| I-02 | `journals`: compare bytes after everything that could change them; `update` and `delete` as the program's role |
| I-03 | `journals`: a period with all four sources, marks of the sheet against the statement |
| I-04 | `periods`: the 13 periods, and October with November in all three ways |
| I-05 | `periods`: 1 000 random orders of the changes to a point's days, with a fixed seed that is printed |
| I-06, I-10, I-11, I-16 | `periods`, one test each with a row for every condition |
| I-07 | `metering`: every row of the table in [Which value counts](../numbers.md#which-value-counts), and the origin of each value |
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
| [letting in and out](../access.md#letting-a-colleague-in-and-out) | an invited keeper has uploaded a file, is removed, and their next click asks them to sign in or shows nothing of the organisation |
| C-05, C-06 | five files are dropped: two accepted, one repeated, one of an unknown meter that is solved by adding it, one unreadable |
| typing and origins ([a day](../month.md#a-day)) | a day is corrected by hand, a file disagrees, the keeper chooses, and the day's panel names every origin |
| C-09, C-11, C-12 | June 2026 from the reset to its journal, once with each cause; October with 16 missing days and the supplier's heat |
| October ([the journey](../month.md#the-journey)) | October 2026 is closed, both files are downloaded, and the journal is marked as sent |
| November | its file arrives, October stays as it is, November is closed with the line; and once with a corrected October |
| C-17 | 300 buildings: the groups, the search, closing three at once |
| C-18 | an old journal is uploaded and comes back byte for byte |
| C-19 | the clock is set to two days before the due day, and the mail names the right buildings, once |
| C-20 | trial, payment, more units, renewal by the timer, fewer units, a failed charge, 14 days, lapse, payment |
| C-21 | the full download holds each kind of file; the organisation is closed, and its administrator still reads it |
| [support](../access.md#support-looks-into-an-organisation) | an access is opened, support looks at two pages, both are listed, the access ends in mid-visit |
| C-23 | a made-up second format gets a profile in the interface, and a waiting file is read with it |
| C-24 | a second form is uploaded, tried, published, and a journal comes out in it |
| C-25 | prices are set, an invoice is entered for a customer, a refund is noted |
| C-26 | a visitor without an account opens an article, goes from it to the prices, sees the ones that were set, reads the offer, signs up with the consent, and is counted under that article |
