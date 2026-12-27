# Closing and correcting

Summary: what keeps a period from being closed, what closing freezes, corrections afterwards, and a meter that is replaced or reset in between.
Read this when: you close a period, compare a closed one with what holds now, or change a meter that has periods.

Every number here comes from `tools/reference/`. A rule without a source is my own choice.

## Closing

A keeper closes a period from its last day on (D-32), and may do so on that day itself. The request goes to `journals`, which checks its own part ([rule](../journals/making-and-sending.md#closing-a-period-and-making-its-journal)) and calls `periods.close`. All of these must hold; each open one is a **blocker**, and the page of the period lists them in this order with the way to settle each:

| Code | Until |
| --- | --- |
| `periods.not_over` | today is the period's last day or later |
| `periods.earlier_open` | every earlier period of the same meter is closed |
| `periods.earlier_correction` | the period before of the same meter has no open correction |
| `periods.earlier_choice` | the period before of the same meter has no open [offer](../metering/readings.md#which-value-counts) |
| `periods.causes` | every day with more than 1 lost hour has a cause |
| `periods.choices` | every day with a typed and a file's value is decided ([Which value counts](../metering/readings.md#which-value-counts)) |
| `periods.unanswered_checks` | every check with the severity "ask" is answered |
| `periods.supplier_heat` | the supplier's heat for these days is entered, where it is needed; only from the period's last day on |

- What is empty in the contract data stops nothing (D-20).
- The request names the figures the keeper saw, by a [fingerprint](data.md#the-fingerprint) of the draft statement. If something changed since, the answer is `periods.changed`, and the page shows the new figures. So nobody closes numbers they haven't seen.
- Closing compares anew with what holds at this moment and waits for no event: readings accepted a second before are in it.
- Closing stores the statement and publishes `periods.period_closed.v1`. From then on the period's days, causes and figures are read from the statement. Its rows elsewhere may change; that is a correction.
- The same request sent twice gives the same statement.

## Changes after closing

D-25. The consumer `periods.settle` listens to accepted readings, changed or replaced meters, and to `periods.period_closed.v1`; naming a cause or entering a supplier's heat for a closed period calls the same code. For each closed period of the meter, from the one with the first changed day on, it compares what the newest statement was made of with what holds now:

| Kind | Differs |
| --- | --- |
| `day` | the values of a day, the day that an estimate repeats, or what the day is: with a reading, estimated or missing |
| `cause` | the cause of a day, if it counts in one of the two |
| `supplier_heat` | the figure or its document, if it counts |
| `opening` | an opening reading, because the period before got another closing one, or a typed one was corrected |
| `end` | the last day, because the meter ended earlier |

- Each difference becomes one `correction`, once. Inputs are compared, not results: new rules for rounding must not cast doubt on a journal that nobody questions.
- **No difference:** another file with the same values, another status code, and a typed value that a file confirms, also when the keeper then takes the file's. Real readings in place of an estimate are always one, also with the same values, because the supplier was told that they were missing.
- **Open is what differs now.** The page of a period compares at the moment it is asked, so a keeper who has just corrected a day sees the difference at once; the overview and the blockers use `outdated_since`, which `periods.settle` brings up to date within seconds. If a change is undone before the period was closed again, nothing is open any more; the `correction` rows stay as a record that there was something.
- **A closed period with open corrections is closed again** by the same request. The new statement is made from what holds now, by the rules of now; the old one stays. The blockers above apply again. If nothing differs, the answer is `periods.nothing_to_correct`. Before the keeper confirms, the page says which closed periods after it will then need a further journal. The same comparison is run for them with the new figures: as a rule it finds all of them if the closing reading changes, and none if it doesn't.
- The period after it opens with the newest closing reading. If it is closed already, the comparison finds the changed `opening` and it needs a further statement too, and so on, one after the other from the oldest. A change that leaves the closing reading alone, such as another cause, stops at its period, because the correction for lost hours is not part of the reading (D-33).
- An estimate follows its source. If the 21st of October changes and the 23rd repeats it, both are corrected; the same if the source lies in the period before.
- Whether a journal had been sent makes no difference here. `journals` decides whether the new one stands beside the old or takes its place.

<!-- BEGIN GENERATED: october -->
| October 2026, 6 to 23 | First journal | Corrected journal |
| --- | --- | --- |
| 22.10.2026 | 296 m³, 2.88 Gcal, estimated from 20.10.2026 | 271.9 m³, 2.78 Gcal, read |
| 23.10.2026 | 292.3 m³, 2.81 Gcal, estimated from 21.10.2026 | 267.6 m³, 2.81 Gcal, read |
| Supply volume, period | 5 496.40 m³ | 5 447.60 m³ |
| Supply mass, period | 5 355.13 t | 5 308.14 t |
| Heat, period | 48.19 Gcal | 48.09 Gcal |
| Closing heat reading | 194.411 | 194.311 |
| Mean t1, days with readings | 75.91 °C over 16 days | 75.72 °C over 18 days |
| Mean t2, days with readings | 67.07 °C over 16 days | 66.69 °C over 18 days |
<!-- END GENERATED -->

The two real days are 5.59 Gcal and 539.5 m³ where 5.69 and 588.3 had been estimated (E-02). November opens with the corrected reading.

## A meter that is replaced or reset

The request comes to `periods`, which checks what `metering` can't know, calls `metering.replace_meter`, and then makes the new periods. Rules for the dates are in [Replacing or resetting a meter](../metering/meters.md#replacing-or-resetting-a-meter).

- The period that contains the old meter's last day ends on it, whatever its closing day was. Open periods of the old meter after that day are void (`removed_at`). The new meter's first period starts the day after its opening day, like [every first one](dates.md#closing-day-and-periods). So the month has two journals, both with its name, each with one device (D-35).
- **If the last day lies inside the newest closed period,** that period becomes shorter: a correction of the kind `end`, and a corrected journal. This happens when a replacement in the last days of a month is learned of afterwards.
- If the last day lies before the newest closed period, the answer is `periods.closed_after`: a whole journal would have to vanish. In practice it can't arise, because a period without readings of its meter isn't closed without somebody entering the supplier's figure.
- The period of the old meter before the change need not be closed before the new one's periods can be.
- **Taking it back:** a keeper can undo a replacement or reset that was entered by mistake, with a reason, as long as no period of the new meter is closed and the old one's shortened period has not been closed since: otherwise `periods.closed_after`.
  - The old meter has no last day again. The new row and its periods are void. The old meter's periods after its last closed one are [made anew](dates.md#making-periods-anew), without the ends that were moved and the splits that were entered in them. A correction of the kind `end` is gone.
  - Days that were typed for the new row count for the old one after a reset, because the device is the same. After a replacement they are outside.
  - Before it is confirmed, the dialog names the moves and splits that are lost and the number of typed days that will not count.

**The opening day** of a meter can be corrected here as well, while its first period is open. All its periods are [made anew](dates.md#making-periods-anew). Like taking back, it publishes `metering.meter_changed.v1`, so files that wait are looked at again.

**Spring 2026** (E-07): last day 23 March, opening day 25 May. March ends as it was, 63 days are a gap, and the first period of the new chain runs from 26 May. Its end is moved to 22 June.

## Changing a meter that has periods

Replacing, resetting, taking back and a new opening day change two modules. So that nobody closes a period in between, `periods` announces the change in the table `meter_change` (kind `organisation`: `metering_point_id`, `change_id`, `kind`, `started_at`):

1. Under `periods.point` it checks its own [conditions](#a-meter-that-is-replaced-or-reset) and stores the row. If there is a row of another change that is younger than 2 minutes, the answer is `periods.changed`.
2. It calls `metering`. If that refuses, the row is deleted and the refusal is the answer.
3. Under the lock again, it makes the periods [anew](dates.md#making-periods-anew) and deletes the row.

While the row is there and younger than 2 minutes, closing, moving, splitting and a new closing day answer `periods.changed` for this point. If the process dies after step 1, the same request goes on; if nobody repeats it, `periods.begin` makes the periods anew when the event of `metering` arrives and deletes the row, and without an event nothing had changed and the row stops counting by its age.
