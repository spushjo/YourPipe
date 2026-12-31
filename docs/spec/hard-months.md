# Hard months

Summary: a month that doesn't go by itself: the meter stood still or failed, more than 15 days were not read, the end was moved, the month was split, or the meter was replaced or reset.
Read this when: you build or judge causes of lost hours, the supplier's figure, the days of a period, or a changed meter.

**Whose job.** The journal keeper's, a few times a year for each building. They know what happened in the basement; the platform knows only the file. It is done when the journal says what was measured, what wasn't, and why.

[A month](month.md) holds here too, and [Numbers](numbers.md#lost-hours-and-the-suppliers-figure) has the formulas. "Our choice" marks a rule that has no other source.

**One rule runs through all of it: what was measured stays, and whatever else counts stands beside it with its origin.**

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

1. **Each day that lost more than 1 hour needs a cause**, for one day or several at once. Until a keeper has named it, the period stays open. A smaller loss is printed and adds nothing.
2. There are two. **`heat_off`**: no heat came, for repair, in summer, or before the building was connected. Nothing is added. **`meter_failed`**: heat may have flowed and the meter didn't measure, because it was broken, without power or taken away. The formula applies to all hours these days lost.
3. **No cause is proposed.** The status codes stand beside the days and decide nothing: 24 of the sample's 34 days with lost hours carry a code [that courts have argued about](../research/metering-rules.md#lost-hours). Before saving, the keeper sees what each cause makes of the period's heat.
4. **The platform asks for the signed act**, for either cause, as a file or a photo, and keeps it with the period. It can be added after sending too. A missing one is said and stops nothing.
5. A cause belongs to the day. If another value counts later and lost at most 1 hour, the cause does nothing.
6. **A failure has to be reported within a day**, to the supplier and the servicing firm, or [the heat is calculated instead of measured](../research/metering-rules.md#a-meter-that-failed-or-whose-verification-expired). So the page of an uploaded file says at once on which days the meter stood still, and what to do if it is broken.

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

### A broken meter often has no lines at all

An estimate would invent heat for its days. So (our choice, after D-42 and D-44):

- For days without a reading the keeper can say **"the meter did not work"**, with the cause and a reason. Each then counts like a line with 0 hours, typed by a person: no heat, no volume, temperatures empty, 24 hours lost. It is no missing day. If a file brings something else later, [the keeper chooses](numbers.md#which-value-counts).
- **If a missing day lies next to one on which the meter stood still or no water flowed, the platform asks** before the period can be closed: did it go on like that, or did it run again? "Like that" repeats that day's hours and cause, with no heat and no volume. "Ran again" leaves the estimate. The first and third row of the table are the two answers.

## The supplier's figure

It is added to what was measured. There are two kinds, and a period can have both:

| For | When | Without it |
| --- | --- | --- |
| **unread days** (D-16, a default until a supplier answers Q-01) | more than 15 days of the period have no reading, all gaps together; then none of them is estimated. Also if fewer can't be estimated and nobody can type them (our choice) | the period stays open |
| **days on which the meter failed** (D-42, a default until a supplier answers Q-25) | whenever the supplier has sent it, however many days they are | the formula of point 61 applies. Above 360 lost hours with this cause, or if the meter never worked in the period, it stays open |

- **360 hours are hours, not 15 days**, as the table shows.
- It is entered from the period's last day on, from 0 to 100 000 Gcal with at most 2 decimals, with the name of its document. Before, days are missing only because nobody has uploaded a file.
- **It takes the place of the formula, and of nothing else.** If one of these days measured a part, that part stays. The page says how much that is, because a supplier may have calculated whole days (our choice).
- **It counts only for exactly the days it was entered for.** If one of them gets a reading, another cause, or leaves the period, the figure stays on record, counts no more, and is asked for again where it is still needed.
- If a document has one figure for both kinds, it is entered for one, and 0 for the other.
- Missing days stay empty, on the paper too, and the closing reading holds only what was measured (D-33).

## When it becomes known after closing

D-25, with the steps of [Readings that arrive after sending](month.md#readings-that-arrive-after-sending). **A corrected journal** is also needed for:

- another cause, if it changes the heat; a supplier's figure that is new, different or gone;
- readings for days that had the supplier's figure (D-16), the last two rows of the table. They replace no estimate, so no line settles them;
- another opening reading, or a last day that moved because the meter had ended earlier;
- real readings of estimated days, if the meter has no next journal because it was replaced (D-41).

Another cause or figure changes no later period, because the closing reading stays.

**An estimated day turns out to have lost hours.** The next period stays open until its cause is named. `heat_off`: the line settles it as always. `meter_failed`: the formula adds heat to a journal that was sent, so that one is corrected (follows from D-18 and D-25):

<!-- BEGIN GENERATED: late-lost-hours -->
| 22 October 2026: 10 hours worked, 1.18 Gcal | The heat was off | The meter failed |
| --- | --- | --- |
| October | stays as it was sent, 48.00 | corrected journal, 48.05, of it 1.56 by point 61 |
| Line in November | −1.51 | none |
| Heat of November | 91.53 | 93.04 |
| November closes at | 285.75 | 285.75 |
<!-- END GENERATED -->

## Which days a period has

D-17, a default until the contract answers Q-03; D-35.

- A building has a **closing day**: 1 to 28, or the last day of the month. A new building is offered [the 23rd](../research/metering-rules.md#reading-window-deadline-and-missing-days). An administrator sets it.
- **The first period** of a meter starts the day after its opening readings and ends on the first closing day that leaves it [at least 4 days](first-day.md#the-opening-day).
- **Each further one** starts the day after the one before ended, and ends on the next closing day after that period's own, whether or not that end was moved, but never before its own first day. So a moved end changes one period and the start of the next. June 2026 ended on the 22nd instead of the 23rd; July began on 23 June and belongs to 23 July.
- **The last** ends with the meter.
- A period has the name of the month of its closing day, also after a move, and all parts of a split one have the same: `10.25` ends on 29 September and says October.
- **1 to 34 days**, the rows of the form. Whatever would leave a period or the next one outside of that is refused, with the days that would fit.

**Moving an end** of an open period needs a reason. A closed one keeps its days, except when its meter [ended earlier](#a-meter-that-is-replaced-or-reset).

**Splitting** an open period: the keeper names the first day of the second part and the reason. Each part is a period like any other, with its own journal, estimates, means and limits. Moving the border moves both sides of it, and undoing the split joins them. A move or a split can be undone while both periods are open.

- The usual reason is the start or end of heating, when the tariff changes. If the heat of a day is more than half above or below that of the day before, and neither lost more than an hour, the period says so and offers to split. It holds nothing up, and the day is not filled in: the sample was split on the day after the jump, a contract may say otherwise.

<!-- BEGIN GENERATED: heat-jumps -->
Among 323 pairs of days this happens on 2: 29.09.2025, 1.38 to 2.28 Gcal (+65 %); 05.10.2026, 1.19 to 2.35 Gcal (+97 %).
<!-- END GENERATED -->

**Another closing day** counts from the period after the running one. From 23 to 28 on 10 November 2026: the running period ends on 23 November, the next on the 28th after five days, then 28 December. The administrator sees these three first. While no period of the building is closed, all are made anew.

**Made anew.** Another closing day, opening day or meter changes periods that exist, open ones only. A period that begins on the same day remains the same one, with its page and its note; the others disappear. Moves and splits are lost, and the dialog names them first. Typed days and causes belong to days and stay.

## A meter that is replaced or reset

D-35. In spring 2026 the sample's totals began again under the same serial number, after 63 days without a journal (E-07). A file without totals doesn't show it, so the keeper has to know.

The keeper says whether it is another device or the same one, and gives the reason, the last whole day the old one measured, and the new opening readings with their date and [where they were read](first-day.md#the-opening-readings); for another device also number and model.

- **The period with the old meter's last day ends on it.** The new one's first period starts the day after its opening day. Neither journal waits for the other.
- **Nothing is carried over.** The new chain opens with the typed readings, its tonnes with 0 (D-19).
- **The days between are a gap**: visible, in no journal, never estimated. The opening day belongs to it, unless it is also the old meter's last day. A device changed at noon on the 14th has the 13th as its last whole day and the 14th as a gap.
- The supplier works out the gap, and [a new device counts from the day its act of admission is signed](../research/metering-rules.md#what-else-the-keeper-answers-for). So the page advises to take the opening readings on that day.
- A reading counts only on a day that belongs to its own device. After a reset the device is the same.
- **If the old meter ended inside the newest closed period**, that period gets shorter and is [corrected](#when-it-becomes-known-after-closing). If it ended earlier still, the change is refused: a whole journal would vanish.
- It costs no further unit of the subscription.

**Example.** Last day 23 March 2026, opening day 25 May: the gap is 24 March to 25 May, and the first new period starts on 26 May.

**Taking it back.** A change entered by mistake can be undone, with a reason, while no period of the new meter is closed and the old one's shortened period has not been closed since. The old meter goes on, and its open periods are made anew. First the keeper sees what is lost: moves, splits, and after a replacement the days typed for the new device.

**The opening day** can be corrected while the first period is open; all periods are then made anew.

## Must never happen

- The same hours paid twice: by the formula and a figure, or by a figure and a reading.
- A day in two periods, or in none without being shown as a gap (I-05).
- Half of a changed meter: the old one ended and the new periods missing. While the change is under way nobody closes or moves a period there, and after a crash it is finished or was never begun.

## The pages

Where a picture differs, this text counts.

| Job | Must be visible | Pictures |
| --- | --- | --- |
| Name causes for many days | per day the lost hours, both temperatures, the codes in words; what each cause makes of the heat; the act | [June](../design/screens/period/period-causes.png), [dialog](../design/screens/period/cause-dialog.png), [explained](../design/screens/period/period-failed.png), [too late](../design/screens/period/late-cause.png); [no lines](../design/screens/period/no-lines-dialog.png), [beside it](../design/screens/period/period-stood.png), [the file](../design/screens/files/import-stood.png) |
| Enter the supplier's figure | for which days it is; measured + figure = heat of the period; what these days measured themselves | [unread days](../design/screens/period/period-unread.png), [their figure](../design/screens/period/supplier-heat.png); [a failed meter](../design/screens/period/supplier-failed.png) |
| Move an end, split | the days and heat of both periods as they would be, and the days that fit | [moving](../design/screens/period/move-end.png), [splitting](../design/screens/period/split-dialog.png), [the offer](../design/screens/period/period-jump.png) |
| Record another meter | what follows: the period that ends, the gap, the new first period, a journal that needs correcting | [reset](../design/screens/buildings/meter-reset.png), [another device](../design/screens/buildings/meter-replace.png), [taking back](../design/screens/buildings/undo-replace.png), [closing day](../design/screens/buildings/closing-day.png) |

## Good when

| What a person can tell us | Until then, a session checks |
| --- | --- |
| The keeper explains the 8.82 Gcal of June to the supplier from the page alone | June 2026 from the reset to its journal, once with each cause: `form_june.json`, `june_heat_off.json` |
| Nobody pays for the guessed heat of a dead meter | October's file cut after 13 October: say that the meter did not work, and get `form_failed_10_days_supplier.json` |
| The keeper knows what to ask the supplier for, and for which days | 16 days missing; enter 40.00; then upload the readings: `form_supplier_heat.json`, `form_supplier_heat_corrected.json` |
| A reset is recorded in three minutes | the sample's reset, taken back, and recorded again: every day lies in one period or the gap |

## The order of building

| Part | One sees | Must match |
| --- | --- | --- |
| 1. Causes | June can be closed with each cause | `june_*.json`, `september_*.json`, `form_june*.json` |
| 2. Failure and the supplier's figure | October with a broken meter, and with 16 days unread | `failed_*.json`, `over_15_days.json`, `exactly_15_days.json`, their forms |
| 3. Known too late | the 22nd lost hours | `november_lost_hours.json`, `october_lost_hours.json`, `november_after_lost_hours.json`, their forms |
| 4. Days of a period | both Octobers split, June and July moved, another closing day | `journals.json` |
| 5. Another meter | the sample from September 2025 to October 2026 | `journals.json`, `form_october_shortened.json`, `form_october_last_of_meter.json` |

## Not here

| What | Where it comes |
| --- | --- |
| Adding a meter; correcting its number, archiving, verification dates (D-46) | [The first day](first-day.md); [Buildings and meters](buildings-and-meters.md) |
| Running totals that show a reset; constants for a failed sensor; splitting for a meter read by hand (D-47) | [Meters that count otherwise](other-meters.md) |

## Not known

- What the supplier bills while a meter is broken, and whether their figure covers whole days or lost hours (Q-25).
- Which causes they accept without an act (Q-05), and what they bill for a gap.
