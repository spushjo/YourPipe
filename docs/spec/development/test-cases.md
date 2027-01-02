# Test cases

Summary: where expected numbers come from, the sample as a customer, the cases every release must pass, which test holds each invariant, and the journeys through the whole product.
Read this when: you look for an expected number, or for the test that a rule or a step of a user needs.

Choices without a source are mine.

## Where expected numbers come from

`tools/reference/` computes them from the customer's files, with its own code. `expected/*.json` is written by `make reference` only, and a hook refuses any other change.

- A test about a figure of a journal reads the expected value from there and never contains a number of its own. If the number isn't there, a case is added to `cases.py` first.
- Everything is compared exactly, as decimal numbers, not within a tolerance.
- If the product and the reference differ, one of the two misreads the spec. Find out which; the reference is changed only together with the sentence of the spec that was read wrongly, and the pull request says so.
- Money is computed there too (`money.json`: [when a trial and a term end, what is charged and given back](../customers/paying.md)), and so are the density (`density.json`) and the limits of the checks (`heat_check.json`, which holds on how many days each check asks).

| File | Holds |
| --- | --- |
| `readings_export.json` | the 34 days of the sample CSV as they must be read |
| `history.csv` | the 313 real days of the workbook, as a file of the meter, to be uploaded |
| `export_messy.csv` | the same 34 days, written untidily (made up); to be uploaded, and read as `readings_export.json` |
| `journals.json` | the 13 periods of the workbook as the platform makes them, each with the readings of its time |
| `october.json`, `november.json` | [the journey](../journal/month.md#the-journey): October with two estimated days, November with the line for them |
| `october_remade.json`, `november_after_remade.json` | the same if October was not handed over and is closed anew |
| `october_corrected.json`, `november_after_corrected.json` | the same if the later file has another value for 21 October (made up) |
| `october_gap_inside.json` | a gap with full days on both sides |
| `june_*.json`, `september_*.json`, `failed_*.json`, `exactly_15_days.json`, `over_15_days.json`, `*_lost_hours.json` | [hard months](../journal/hard-months.md), day by day. `waits_for_supplier_heat` names the figure a period can't be closed without |
| `export_second_model.csv`, `second_model.json`, `read_by_hand.json`, `october_gap_with_totals.json`, `november_spread_over_end.json`, `october_repeated.json`, `open_system.json` | [other meters](../meters/models-and-forms.md#good-when), [counted otherwise](../meters/kinds-of-metering.md), mostly made up. A spread day has the source `spread` and, in `spread_over`, the days it was spread over |
| `heat_jumps.json` | the days on which the page [offers to split](../journal/period-days.md#the-days-a-period-has) |
| `form_*.json`, `second_form_*.json` | what stands in the cells and on the second sheet of the two forms ([which journal](../journal/printed-journal.md#what-a-test-compares)) |
| `comparison.json`, `estimate_error.json`, `volume_as_mass.json` | what the documents quote; no test needs them |
| `screen.json` | [figures and dates](../pages/working-pages.md#figures-and-dates): what a field makes of what is typed, and how a page writes a value (made up) |
| `month_round.json` | [many buildings](../journal/many-buildings.md): made-up periods with their groups, what an upload leaves missing, which of two files counts, and the mornings of the [reminder](../journal/notifications.md#the-reminder-before-the-date) |
| `site.json` | [the figures of the public pages](../pages/public-content.md#where-the-figures-come-from): a made-up building |
| `first_day.json` | [the first day](../customers/first-day.md#the-opening-day): first periods, opening readings as typed, what the last old sheet holds; [days without a valid verification](../customers/buildings-and-meters.md#verification) (partly made up) |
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

That needs [hard months](../journal/hard-months.md). Until then, and for every test of the month, `world.October` starts as [the journey](../journal/month.md#the-journey) does: opening readings of 5 October 2026, then `history.csv` on 24 October. Then comes `docs/discovery/sources/one_input_example1.csv` on 23 November.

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
| The meter fails for 360 and for 384 hours; for 192 hours on 16 days | `failed_15_days.json`, `failed_16_days.json`, which waits for the supplier's figure, `failed_16_half_days.json` |
| It fails on 14 October, with and without the supplier's figure; the file ends on the 21st and it ran again | `failed_10_days.json`, `failed_10_days_supplier.json`, `failed_then_unread.json` |
| An estimated day turns out to have lost 14 hours, with each cause | `november_lost_hours.json`; `october_lost_hours.json`, `november_after_lost_hours.json` |
| All 13 periods | `journals.json`, every value of every day |
| The printed forms | `form_*.json`, `second_form_*.json`; and no number 0 where nothing was measured |
| Heat in GJ, t1 and t2 exchanged, V1 and V2 exchanged in a profile | the number of days on which each check asks, from `heat_check.json` |
| A second meter model is set up in the interface and its file is read | `second_model.json`, `form_second_model.json`, `form_hot_water.json` |
| 12 and 13 October are missing, and the file has running totals; the same over the end of October | `october_gap_with_totals.json`, `november_spread_over_end.json` |
| A month read by hand, whole and split; with too many and too few hours, and no cause asked; the keeper says that the meter failed | `read_by_hand.json`, `form_read_by_hand.json`, `form_read_by_hand_failed.json` |
| An open system: the day of D-45, and the means weighted by mass | `open_system.json` |
| A supplier who wants days repeated | `october_repeated.json`, `form_october_repeated.json` |
| A water meter with running totals | `water.json` |
| The closing day changes from 23 to 28 while nothing is closed and October is split | opening readings of 23 September 2026, split on 6 October. The part from 24 September stays the same period and ends on the 28th; the other is gone with its messages; the next is 29 September to 28 October ([rule](../journal/period-days.md#the-days-a-period-has)). No mail goes twice for the same day |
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
| I-13 | `accounts`: the program's role can delete none of it; once the removal is built (D-56), it is tried a day early, on the day, and with a stop in between |
| I-14 | `accounts`: notification twice, late, for an abandoned payment; the timer twice; another administrator |
| I-17 | `accounts`: a sign-up and an accepted invitation without the consent, an organisation and a payment without the offer; the stored versions |

## The journeys

One journey in `tests/e2e/` for each row; the modules' own tests stand behind it. Which six matter most, and through which pages they lead, is in [Journeys and pages](../pages/journeys-and-pages.md#the-six-journeys-that-count). A feature names the row it makes work by the words of its first cell. Wrong passwords on the last evening ([Signing in](../customers/signing-in.md#good-when)) need several browsers and a clock, so the tests of `accounts` try them.

| Journey | Ends when |
| --- | --- |
| [the first day](../customers/first-day.md#good-when) | a stranger has signed up, dropped `history.csv`, added the building and the meter from it, and October is `form_october.json` |
| [buildings and meters](../customers/buildings-and-meters.md#good-when) | a serial number is corrected and its days have gone to the right meter; a verification runs out and is renewed; the building is archived and brought back |
| [letting in and out](../customers/access.md#members-and-invitations) | an invited keeper has uploaded a file, is removed, and their next click asks them to sign in or shows nothing of the organisation |
| [a new administrator](../customers/new-administrator.md#good-when) | the only administrator doesn't answer: the clock goes over days 1, 7, 13 and 15, and the keeper invites a colleague; once more, refused from the mail |
| [many files](../journal/many-buildings.md#many-files-at-once) | five files are dropped: two accepted, one repeated, one of an unknown meter that is solved by adding it, one unreadable |
| [typing a day](../journal/month.md#a-day) | a day is corrected by hand, a file disagrees, the keeper chooses, and the day's panel names every origin |
| [October](../journal/month.md#the-journey) | October 2026 is closed, both files are downloaded, and the journal is marked as sent |
| [November](../journal/corrections.md#readings-that-arrive-after-sending) | its file arrives, October stays as it is, November is closed with the line; and once with a corrected October |
| [hard months](../journal/hard-months.md#good-when) | June 2026 from the reset to its journal, once with each cause; October with a broken meter, and with 16 missing days and the supplier's figure |
| [many buildings](../journal/many-buildings.md#good-when) | 300 buildings: the groups, the search, closing three at once, one PDF of them, one date |
| [old journals](../customers/buildings-and-meters.md#old-journals) | one is uploaded and comes back byte for byte |
| [the mail of the morning](../journal/notifications.md#good-when) | the clock goes through the end of a month, and each mail names the right buildings, once |
| [paying](../customers/subscription.md#good-when) | trial, payment, more buildings, renewal by the timer, fewer of them, a failed charge, the days after, reading only, payment |
| [an invoice](../customers/paying.md#by-invoice), [money back](../customers/leaving.md#money-back) | a customer asks for an invoice, it is entered as paid, they leave, and the sum is noted |
| [leaving](../customers/leaving.md#good-when) | the full download holds each kind of file; the organisation is closed, and its administrator still reads it |
| [support](../customers/access.md#support-access) | an access is opened, support looks at two pages, both are listed, the access ends in mid-visit |
| [a second model](../meters/models-and-forms.md#an-unknown-meter-model) | `export_second_model.csv` waits, is handed over, gets a profile in the interface, and is read with it |
| [a meter read by hand](../meters/kinds-of-metering.md#a-meter-read-by-hand) | the two readings of October 2026 are typed, the month is split, and its second part is `form_read_by_hand.json` |
| [a second form](../meters/models-and-forms.md#a-second-form) | it is uploaded, tried, published, and a journal comes out in it |
| [the public pages](../pages/public-site.md#good-when) | a visitor without an account opens an article, goes from it to the prices, sees the ones that were set, reads the offer, signs up with the consent, and is counted under that article |

What no browser can go through is tried on servers and by scripts: [Running the platform](../operations/running.md#good-when), [Backups and recovery](../operations/recovery.md#good-when), [The installation](../operations/installation.md#good-when), [The launch](../operations/launch.md#good-when).

D-49 speaks of C-01 to C-26. That list is gone; the areas took all 26 over, and these journeys show them.
