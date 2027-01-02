# Hard months

Summary: a month in which the meter stood still or failed, or more than 15 days were not read: causes of lost hours, the supplier's figure, and what follows if they become known late.
Read this when: you build or judge causes of lost hours or the supplier's figure.
Status: waiting for Q-01, Q-05, Q-25

## Purpose

**The problem.** The sample's meter stood still for 184 hours, and its old journal doesn't mention them (E-05). Whether the heat was off or the meter failed makes a difference of 8.82 Gcal in June 2026.

**Whose job.** The journal keeper's, a few times a year for each building. They know what happened in the basement; the platform knows only the file. It is done when the journal says what was measured, what wasn't, and why.

[A month](month.md) holds here too, and [Numbers](../numbers.md#lost-hours-and-the-suppliers-figure) has the formulas.

**One rule runs through all of it: what was measured stays, and whatever else counts stands beside it with its origin.**

## Out of scope

| What | Where it comes |
| --- | --- |
| Moving an end, splitting a month, another closing day; a meter that is replaced or reset | [The days of a period](period-days.md#the-days-a-period-has) |
| Constants for a failed sensor | [Kinds of metering](../meters/kinds-of-metering.md#substituted-values) |

## The cases at a glance

<!-- BEGIN GENERATED: hard-october -->
| 6 to 23 October 2026 | Measured | Estimated | Point 61 | Supplier's figure | Heat of the period | Closes at |
| --- | --- | --- | --- | --- | --- | --- |
| broken from the 14th, 240 lost hours | 22.36 |  | 27.95 |  | **50.31** | 168.58 |
| the same, with the supplier's figure | 22.36 |  |  | 26.40 | **48.76** | 168.58 |
| the file ends on the 21st, and the keeper says it ran again | 22.36 | 5.24 | 22.36 |  | **49.96** | 173.82 |
| broken on 15 whole days, 360 hours | 8.62 |  | 43.10 |  | **51.72** | 154.84 |
| broken on 16 whole days, 384 hours | 5.97 |  |  | asked for | not known yet | 152.19 |
| broken for half of each of 16 days, 192 hours | 27.08 |  | 21.66 |  | **48.74** | 173.30 |
| 15 days not read | 8.62 | 43.05 |  |  | **51.67** | 197.89 |
| 16 days not read | 5.97 |  |  | 40.00 | **45.97** | 152.19 |
| their readings come after all | 48.09 |  |  |  | **48.09** | 194.31 |
<!-- END GENERATED -->

Only the last row is real. The others are made from October's days, and the supplier's figures are invented.

## The cause of lost hours

D-18, a default until a supplier answers Q-05.

- `HARD-01` **Each day that lost more than 1 hour must have a cause**, for one day or several at once. Until a keeper has named it, the period stays open. A smaller loss is printed and adds nothing. A meter read by hand is [never asked about](../meters/kinds-of-metering.md#hours-that-dont-fit) (D-61).
- `HARD-02` There are two. **`heat_off`**: no heat came, for repair, in summer, or before the building was connected. Nothing is added. **`meter_failed`**: heat may have flowed and the meter didn't measure, because it was broken, without power or taken away. The formula applies to all hours these days lost.
- `HARD-03` **No cause may be proposed.** The status codes stand beside the days and decide nothing: 24 of the sample's 34 days with lost hours carry a code [that courts have argued about](../../research/metering-rules.md#lost-hours). Before saving, the keeper must see what each cause makes of the period's heat.
- `HARD-04` **The platform should ask for the signed act**, for either cause, as a file or a photo, and keeps it with the period. It may be added after sending too. A missing one is said and stops nothing.
- `HARD-05` A cause belongs to the day. If another value counts later and lost at most 1 hour, the cause does nothing.
- `HARD-06` **A failure has to be reported within a day**, to the supplier and the servicing firm, or [the heat is calculated instead of measured](../../research/metering-rules.md#a-meter-that-failed-or-whose-verification-expired). So the page of an uploaded file must say at once on which days the meter stood still, and what to do if it is broken.

<!-- BEGIN GENERATED: lost-hours -->
Of 313 days with real readings in the 13 sheets 34 have lost hours, and only 10 of them more than one hour. 24.09.2026 to 05.10.2026 lost 2.54 hours on 6 days. Only 30.09.2026 needs a cause, and "the meter failed" adds 0.06 Gcal to 15.50.
<!-- END GENERATED -->

<!-- BEGIN GENERATED: june -->
| June 2026, 26.05 to 22.06 | `heat_off` on all 8 days | `meter_failed` on all 8 days |
| --- | --- | --- |
| Hours worked, hours lost | 487.52, 184.48 | 487.52, 184.48 |
| Measured heat, Gcal | 23.30 | 23.30 |
| Correction, Gcal | 0.00 | 8.82 |
| Heat of the period, Gcal | 23.30 | 32.12 |
| Closing heat reading | 40.851 | 40.851 |
| Mean t1 over the 21 days the meter worked, °C | 72.71 | 72.71 |
<!-- END GENERATED -->

### Days without lines from a broken meter

An estimate would invent heat for its days. So (our choice, after D-42 and D-44):

- `HARD-07` For days without a reading the keeper may say **"the meter did not work"**, with the cause and a reason. Each then counts like a line with 0 hours, typed by a person: no heat, no volume, temperatures empty, 24 hours lost. It is no missing day. If a file brings something else later, [the keeper chooses](../numbers.md#which-value-counts).
- `HARD-08` **If a missing day lies next to one on which the meter stood still or no water flowed, the platform must ask** before the period can be closed: did it go on like that, or did it run again? "Like that" repeats that day's hours and cause, with no heat, no volume and no temperatures; such a day counts as typed by whoever answered, and the answer is its reason (our choice, because [every value names its person](../invariants.md#invariants)). "Ran again" leaves the estimate. The first and third row of the table are the two answers.

## The supplier's figure

It is added to what was measured. There are two kinds, and a period can have both:

| For | When | Without it |
| --- | --- | --- |
| **unread days** (D-16, a default until a supplier answers Q-01) | more than 15 days of the period have no reading, all gaps together; then none of them is estimated. Also if fewer can't be estimated and nobody can type them (our choice) | the period stays open |
| **days on which the meter failed** (D-42, a default until a supplier answers Q-25) | whenever the supplier has sent it, however many days they are | the formula of point 61 applies. Above 360 lost hours with this cause, or if the meter never worked in the period, it stays open |

- `HARD-09` **360 hours are hours, not 15 days**, as the table shows.
- `HARD-10` It is entered from the period's last day on, from 0 to 100 000 Gcal with at most 2 decimals, with the name of its document. Before, days are missing only because nobody has uploaded a file.
- `HARD-11` **It must take the place of the formula, and of nothing else.** If one of these days measured a part, that part stays. The page says how much that is, because a supplier may have calculated whole days (our choice).
- `HARD-12` **It must count only for exactly the days it was entered for.** If one of them gets a reading, another cause, or leaves the period, the figure stays on record, counts no more, and is asked for again where it is still needed.
- `HARD-13` If a document has one figure for both kinds, it is entered for one, and 0 for the other.
- `HARD-14` Missing days must stay empty, on the paper too, and the closing reading holds only what was measured (D-33).

## Causes and figures known after closing

D-25, with the steps of [Readings that arrive after sending](corrections.md#readings-that-arrive-after-sending). **A corrected journal** is also needed for:

- another cause, if it changes the heat; a supplier's figure that is new, different or gone;
- readings for days that had the supplier's figure (D-16), the last two rows of the table. They replace no estimate, so no line settles them;
- another opening reading, or a last day that moved because the meter had ended earlier;
- real readings of estimated days, if the meter has no next journal because it was replaced (D-41).

Another cause or figure changes no later period, because the closing reading stays.

`HARD-15` **An estimated day turns out to have lost hours.** The next period stays open until its cause is named. `heat_off`: the line settles it as always. `meter_failed`: the formula adds heat to a journal that was sent, so that one is corrected (follows from D-18 and D-25):

<!-- BEGIN GENERATED: late-lost-hours -->
| 22 October 2026: 10 hours worked, 1.18 Gcal | The heat was off | The meter failed |
| --- | --- | --- |
| October | stays as it was sent, 48.00 | corrected journal, 48.05, of it 1.56 by point 61 |
| Line in November | −1.51 | none |
| Heat of November | 91.53 | 93.04 |
| November closes at | 285.75 | 285.75 |
<!-- END GENERATED -->

## Must never happen

- `HARD-16` The same hours paid twice: by the formula and a figure, or by a figure and a reading.

## Pages

Where a picture differs, this text counts.

| Job | Must be visible | Pictures |
| --- | --- | --- |
| Name causes for many days | per day the lost hours, both temperatures, the codes in words; what each cause makes of the heat; the act | [June](../../design/screens/period/period-causes.png), [dialog](../../design/screens/period/cause-dialog.png), [explained](../../design/screens/period/period-failed.png), [too late](../../design/screens/period/late-cause.png); [no lines](../../design/screens/period/no-lines-dialog.png), [beside it](../../design/screens/period/period-stood.png), [the file](../../design/screens/files/import-stood.png) |
| Enter the supplier's figure | for which days it is; measured + figure = heat of the period; what these days measured themselves | [unread days](../../design/screens/period/period-unread.png), [their figure](../../design/screens/period/supplier-heat.png); [a failed meter](../../design/screens/period/supplier-failed.png) |

## Good when

| What a person can tell us | Until then, a session checks |
| --- | --- |
| The keeper explains the 8.82 Gcal of June to the supplier from the page alone | June 2026 from the reset to its journal, once with each cause: `form_june.json`, `june_heat_off.json` |
| Nobody pays for the guessed heat of a dead meter | October's file cut after 13 October: say that the meter did not work, and get `form_failed_10_days_supplier.json` |
| The keeper knows what to ask the supplier for, and for which days | 16 days missing; enter 40.00; then upload the readings: `form_supplier_heat.json`, `form_supplier_heat_corrected.json` |

## Build order

| Part | One sees | Must match |
| --- | --- | --- |
| 1. Causes | June can be closed with each cause | `june_*.json`, `september_*.json`, `form_june*.json` |
| 2. Failure and the supplier's figure | October with a broken meter, and with 16 days unread | `failed_*.json`, `over_15_days.json`, `exactly_15_days.json`, their forms |
| 3. Known too late | the 22nd lost hours | `november_lost_hours.json`, `october_lost_hours.json`, `november_after_lost_hours.json`, their forms |

Parts 4 and 5 stand in [The days of a period](period-days.md#the-days-a-period-has).

## Open questions

- What the supplier bills while a meter is broken, and whether their figure covers whole days or lost hours (Q-25).
- Which causes they accept without an act (Q-05).
