# The days of a period

Summary: which days belong to which period: the closing day, moving an end, splitting a month, and a meter that is replaced or reset.
Read this when: you create, move, split or join periods, change a closing day, or record another meter.
Status: waiting for Q-03

## Purpose

**The problem.** June 2026 ended a day early, and in spring the sample's totals began again under the same serial number after 63 days without a journal (E-07). A sheet copied from last month knows neither, and a day can be paid twice or never.

**Whose job.** The keeper's and the administrator's, a few times a year. It is done when every day after the opening day lies in exactly one journal or in a gap that everybody can see (I-05).

## Out of scope

| What | Where it comes |
| --- | --- |
| Adding a meter; correcting its number, archiving, verification dates (D-46) | [The first day](../customers/first-day.md); [Buildings and meters](../customers/buildings-and-meters.md) |
| Running totals that show a reset; constants for a failed sensor; splitting for a meter read by hand (D-47) | [Kinds of metering](../meters/kinds-of-metering.md) |

## The days a period has

D-17, a default until the contract answers Q-03; D-35.

- `DAYS-01` A building has a **closing day**: 1 to 28, or the last day of the month. A new building is offered [the 23rd](../../research/metering-rules.md#reading-window-deadline-and-missing-days). An administrator sets it.
- `DAYS-02` **The first period** of a meter starts the day after its opening readings and ends on the first closing day that leaves it [at least 4 days](../customers/first-day.md#the-opening-day).
- `DAYS-03` **Each further one** starts the day after the one before ended, and ends on the next closing day after that period's own, whether or not that end was moved, but never before its own first day. So a moved end changes one period and the start of the next. June 2026 ended on the 22nd instead of the 23rd; July began on 23 June and belongs to 23 July.
- `DAYS-04` **The last** ends with the meter.
- `DAYS-05` A period has the name of the month of its closing day, also after a move, and all parts of a split one have the same: `10.25` ends on 29 September and says October.
- `DAYS-06` **1 to 34 days**, the rows of the form. Whatever would leave a period or the next one outside of that is refused, with the days that would fit.

`DAYS-07` **Moving an end** of an open period must have a reason. A closed one keeps its days, except when its meter [ended earlier](#a-meter-that-is-replaced-or-reset).

`DAYS-08` **Splitting** an open period: the keeper names the first day of the second part and the reason. Each part is a period like any other, with its own journal, estimates, means and limits. Moving the border moves both sides of it, and undoing the split joins them. A move or a split may be undone while both periods are open.

- `DAYS-09` The usual reason is the start or end of heating, when the tariff changes. If the heat of a day is more than half above or below that of the day before, and neither lost more than an hour, the period says so and offers to split. It holds nothing up, and the day is not filled in: the sample was split on the day after the jump, a contract may say otherwise.

<!-- BEGIN GENERATED: heat-jumps -->
Among 323 pairs of days this happens on 2: 29.09.2025, 1.38 to 2.28 Gcal (+65 %); 05.10.2026, 1.19 to 2.35 Gcal (+97 %).
<!-- END GENERATED -->

`DAYS-10` **Another closing day** counts from the period after the running one. From 23 to 28 on 10 November 2026: the running period ends on 23 November, the next on the 28th after five days, then 28 December. The administrator sees these three first. While no period of the building is closed, all are made anew.

`DAYS-11` **Made anew.** Another closing day, opening day or meter changes periods that exist, open ones only. A period that begins on the same day remains the same one, with its page and its note; the others disappear. Moves and splits are lost, and the dialog names them first. Typed days and causes belong to days and stay.

## A meter that is replaced or reset

D-35. In spring 2026 the sample's totals began again under the same serial number, after 63 days without a journal (E-07). A file without totals doesn't show it, so the keeper has to know.

The keeper says whether it is another device or the same one, and gives the reason, the last whole day the old one measured, and the new opening readings with their date and [where they were read](../customers/first-day.md#the-opening-readings); for another device also number and model.

- `DAYS-12` **The period with the old meter's last day must end on it.** The new one's first period starts the day after its opening day. Neither journal waits for the other.
- `DAYS-13` **Nothing may be carried over.** The new chain opens with the typed readings, its tonnes with 0 (D-19).
- `DAYS-14` **The days between must be a gap**: visible, in no journal, never estimated. The opening day belongs to it, unless it is also the old meter's last day. A device changed at noon on the 14th has the 13th as its last whole day and the 14th as a gap.
- `DAYS-15` The supplier works out the gap, and [a new device counts from the day its act of admission is signed](../../research/metering-rules.md#what-else-the-keeper-answers-for). So the page should advise to take the opening readings on that day.
- `DAYS-16` A reading may count only on a day that belongs to its own device. After a reset the device is the same.
- `DAYS-17` **If the old meter ended inside the newest closed period**, that period must get shorter and be [corrected](hard-months.md#causes-and-figures-known-after-closing). If it ended earlier still, the change is refused: a whole journal would vanish.
- `DAYS-18` It must cost no further unit of the subscription.

**Example.** Last day 23 March 2026, opening day 25 May: the gap is 24 March to 25 May, and the first new period starts on 26 May.

`DAYS-19` **Taking it back.** A change entered by mistake can be undone, with a reason, while no period of the new meter is closed and the old one's shortened period has not been closed since. The old meter goes on, and its open periods are made anew. First the keeper sees what is lost: moves, splits, and after a replacement the days typed for the new device.

`DAYS-20` **The opening day** can be corrected while the first period is open; all periods are then made anew.

## Must never happen

- `DAYS-21` A day in two periods, or in none without being shown as a gap (I-05).
- `DAYS-22` Half of a changed meter: the old one ended and the new periods missing. While the change is under way nobody closes or moves a period there, and after a crash it is finished or was never begun.

## Pages

Where a picture differs, this text counts.

| Job | Must be visible | Pictures |
| --- | --- | --- |
| Move an end, split | the days and heat of both periods as they would be, and the days that fit | [moving](../../design/screens/period/move-end.png), [splitting](../../design/screens/period/split-dialog.png), [the offer](../../design/screens/period/period-jump.png) |
| Record another meter | what follows: the period that ends, the gap, the new first period, a journal that needs correcting | [reset](../../design/screens/buildings/meter-reset.png), [another device](../../design/screens/buildings/meter-replace.png), [taking back](../../design/screens/buildings/undo-replace.png), [closing day](../../design/screens/buildings/closing-day.png) |

## Good when

| What a person can tell us | Until then, a session checks |
| --- | --- |
| A reset is recorded in three minutes | the sample's reset, taken back, and recorded again: every day lies in one period or the gap |

## Build order

Parts 1 to 3 stand in [Hard months](hard-months.md#build-order).

| Part | One sees | Must match |
| --- | --- | --- |
| 4. Days of a period | both Octobers split, June and July moved, another closing day | `journals.json` |
| 5. Another meter | the sample from September 2025 to October 2026 | `journals.json`, `form_october_shortened.json`, `form_october_last_of_meter.json` |

## Open questions

- What the supplier bills for a gap between two meters.
