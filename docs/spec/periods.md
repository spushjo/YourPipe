# Periods

Summary: first and last day of a period, days without readings, lost hours and their cause, mass, totals, means and the carry-over, closing, corrections after closing, a replaced meter, and the comparison with the customer's 13 sheets.
Read this when: you compute, estimate, close or correct anything a journal reports, change `periods/calc`, or a number differs from what somebody expected.

Fields are in [data-model.md](data-model.md#entities-of-periods), rounding in [Units, precision and rounding](data-model.md#units-precision-and-rounding). Points of the methodology are those of order 99/пр. Every number below comes from `tools/reference/`; the same scripts give the expected results for the tests. A rule without a source is my own choice.

## First and last day

D-17, D-35. A building has a **closing day**, the day of the month on which its periods end: 1 to 28, or 31 for the last day of the month. 29 and 30 are not offered, because February would need a rule that nobody asked for. An administrator sets it; the sample's is 23.

Each period belongs to one **closing date**, such as 23 October 2026, and ends on it unless somebody moved the end.

- **The first period** of a meter starts the day after its opening day. Its closing date is the first closing day from there on, the start included. The sample's meter with opening readings of 5 October 2026 has the first period 6 to 23 October.
- **Each further one** starts the day after the one before ended. Its closing date is the first closing day **after the closing date of the one before** that is not earlier than its own first day. So a moved end changes one period and the start of the next, and the row of dates goes on: June 2026 belongs to 23 June and ends on the 22nd, July starts on 23 June and belongs to 23 July.
- **The last** can be shorter: it ends with the meter.
- **Month.** A period is named after the month of its closing date: 24 October to 23 November is November. All parts of a split period share the closing date, as in the sample: `10.25` ends on 29 September and says October. Two periods can have the same month in other ways too: a meter replaced in mid-month, or a new closing day.
- **When they exist.** The consumer `periods.begin` makes the periods of every heat meter that was not taken back and whose point and building are not archived: up to the one that contains today, or, for a meter that ended, up to its last day. It runs whenever a meter is added, changed or replaced, a point or building restored, or a new day starts (`accounts.day_started.v1`). A request of `periods` itself, such as a new closing day or a replaced meter, makes them with the same code before it answers. Making them twice makes them once.
- **Without a closing day** a building has no periods. The form for a new building asks for it, with 23 to 25 as examples and nothing filled in, and the building's page says what is missing. Readings are stored meanwhile.
- **A new closing day** counts from the period after the running one: that one keeps its closing date, also in all its parts if it was split, and the next takes the first new closing day after it. From 23 to 28 on 10 November 2026: the running period ends on 23 November, the next one on 28 November and is five days long, the one after on 28 December. The dialog shows these three before it is confirmed. If an end was moved so far that the next period would have more than 34 days, the change is refused (`periods.end`, variant `closing_day`) until the move is undone. As long as no period of the building is closed, all its periods are [made anew](#making-periods-anew) with the new day.

### Making periods anew

A new closing day, a corrected opening day, a replacement and its undoing change periods that exist. Only open ones; a closed one is touched by a person's [correction](#changes-after-closing) alone.

1. From the first day concerned on, the periods are computed as if none were there, without moved ends and splits.
2. A computed period that begins on the same day as an existing one of the same meter **is that one**: the row keeps its id and gets the new last day, closing date and month. So its page, its messages and a mail that went out stay its own.
3. An existing one whose first day begins none any more is void (`removed_at`); its page answers `periods.period`. A computed one without a row gets a new row.
4. Causes and typed days belong to days and stay. A supplier's heat counts only for the [days it was entered for](#when-a-person-must-enter-the-suppliers-heat), so it has to be entered again if they changed.
5. In the same transaction `periods.periods_changed.v1` names what became void and what got another last day; messages about them [follow](contracts.md#consumers).

Moved ends and splits are lost, and the dialog says so. Example: closing day 23, opening day 23 September 2026, October split on 6 October, nothing closed yet. With the closing day 28 the first part, from 24 September, stays and ends on 28 September; the second, from 6 October, is void; new are 29 September to 28 October and the next.

### Moving an end, and splitting

A period has **1 to 34 days**, as many as the form has rows. Every change below is refused if it would leave this period or the next one outside of that (`periods.end`), where a next period that doesn't exist yet counts up to its closing date.

- A keeper may **move the end** of an open period, with a reason (1 to 500 characters). It may be any day up to the meter's last one that keeps the limit. The next period starts the day after and keeps its own end. With a closing day of the 23rd, January can end on 20 January at the earliest, because February would otherwise have more than 34 days, and on 26 January at the latest.
- A keeper may **split** an open period: they name the first day of the second part and the reason. Both Octobers of the sample are split where heating began. The parts are periods like any other: each has its own journal, estimates, means, and its own limit of 15 days. A part can be split again.
- **Between two parts of a split period the border is the split.** Moving the end of the first part changes the day on which the second begins, with a new reason, and is not recorded as a moved end. Undoing the split joins the two parts.
- **The last period of a meter that ended** ends with the meter. Its end can't be moved (`periods.end`, variant `meter`); it can be split.
- A move or split can be undone while both periods concerned are open, under the same limit.
- **The end of a closed period can't be moved by a person.** Its journal may be in the supplier's hands; whoever wants other days asks the supplier first. The one exception is a [replaced meter](#a-meter-that-is-replaced-or-reset).

A gap between two meters belongs to no period. It is shown between them, with its days.

## A day without readings

D-16, a default until a supplier answers Q-01. Days are missing in 10 of the 13 sheets (E-01), and nearly always at the end.

A day is **missing** if it lacks a value of heat, a volume, a temperature or the hours worked. A day is **normal** if it has them all and the meter lost at most 1 hour. A typed value counts like a file's. In an open period only days up to today can be missing; later ones are shown as empty.

1. A **gap** is a run of missing days next to each other. Each gap is treated on its own.
2. The estimate for a gap of *n* days repeats the last *n* normal days before the gap, in their order. They come from this period or the one before it of the same meter, not from further back and not from another meter.
3. If there are only *m* < *n* such days, they are repeated from the start: the first missing day takes the first of them, and so on.
4. An estimated day copies everything of its source: heat, volumes, temperatures, hours. It has no status codes and no cause. It is never a source itself.

So 22 and 23 October 2026 repeat the 20th and 21st, as the old sheet did. On 23 February 2026 the platform takes the 22nd where the old sheet took the 21st. An idle day like those of June is never repeated.

Why this and not the period's average: hide the last days of each sheet, estimate them, and compare the heat.

<!-- BEGIN GENERATED: estimate-error -->
| Last days hidden | Error of repeating the last days | Error of using the period's mean |
| --- | --- | --- |
| 1 | 8.6 % | 15.7 % |
| 2 | 9.5 % | 14.3 % |
| 3 | 8.6 % | 13.0 % |
| 4 | 6.9 % | 12.7 % |
<!-- END GENERATED -->

The error is the sum of the differences without their signs, divided by the real heat.

### When a person must enter the supplier's heat

The heat of the whole period is the figure the supplier calculated, typed by a keeper with the name of its document, if one of these holds:

- more than 15 days of the period are missing, all gaps together;
- more than 15 days have the cause `meter_failed`. D-16 counts days, not hours: a day that lost two hours because the meter failed is one of them;
- a gap has no normal day to repeat, and nobody types the days;
- there are `meter_failed` days and the meter worked 0 hours in the whole period, so that the formula of point 61 has nothing to divide by.

Then no day is estimated: missing days stay empty, on the paper too, and the closing reading holds only what was measured. The correction for lost hours is 0.

- The figure is from 0 to 100 000 Gcal, the name of the document has 1 to 200 characters. It can be entered from the period's last day on; before that the answer is `periods.not_over`. From that day on, too, a period that needs it has the blocker `periods.supplier_heat`, with the first of the four that holds as its reason: `missing`, `failed`, `nothing_to_repeat`, `no_hours`. In a running period many days can be missing only because nobody has uploaded a file yet, so there it blocks nothing and asks for nothing.
- It was calculated for certain days, so it is stored with the first and last day of the period and counts only while the period has these days. After a moved end it is asked for again.
- When it isn't needed it can't be entered; one that was entered stays on record and stops counting as soon as readings make it unnecessary.

<!-- BEGIN GENERATED: limit-15-days -->
| October 2026, 6 to 23 | 15 days missing (from 9 October) | 16 days missing (from 8 October) |
| --- | --- | --- |
| Missing days | estimated from the 14 normal days there are since 24.09.2026; the last, 23.10.2026, starts over with 24.09.2026 | left empty; none is estimated |
| Heat measured and estimated, Gcal | 32.60 | 5.97 |
| Closing heat reading | 178.821 | 152.191 |
| Heat of the period, Gcal | 32.60 | 31.50, typed from the supplier's document (made-up figure) |

| Made up: every day has readings, and on the last days the meter failed for 12 of 24 hours | 15 such days | 16 such days |
| --- | --- | --- |
| Lost hours of these days | 180.00 | 192.00 |
| Correction, Gcal | 34.35 | 0.00, because the supplier's heat takes its place |
| Heat of the period, Gcal | 82.44 | 61.00, typed from the supplier's document |
<!-- END GENERATED -->

## Lost hours and their cause

D-18, a default until a supplier answers Q-05. `hours_lost` of a day is 24 minus the hours worked. The journal shows them for each day and in total, whatever their cause.

- For every day with a value and **more than 1 lost hour** a keeper names the cause, for one day or several at once. Until then the period can't be closed: `periods.causes`. The status codes are shown beside it and decide nothing (Q-05).
- **`heat_off`**: the supply was off, for repair, in summer, or because the building is not yet connected. Nothing is corrected. A planned shutdown is this.
- **`meter_failed`**: the meter didn't measure although heat may have flowed. The formula of point 61, which the form quotes, applies to all lost hours of these days:

> correction = measured heat ÷ hours worked × lost hours of the `meter_failed` days, rounded to 0.01 Gcal

- Measured heat and hours worked are the sums over the days with values, not over estimated ones: an estimate would let copied heat multiply itself.
- Losses of up to 1 hour are shown and add nothing.
- Before a cause is stored, the page shows what it does: the correction and the heat of the period as they would be with it.
- An estimated day needs no cause. A cause belongs to the day, not to the value. If the value changes and the day lost at most 1 hour now, or is missing, the cause stays on record and counts no longer: it adds nothing, and the paper doesn't show it.

<!-- BEGIN GENERATED: lost-hours -->
Of 313 days with real readings in the 13 sheets 34 have lost hours, and only 10 of them more than one hour.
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

The correction stands apart from the closing reading and counts in the heat of the period (D-33, a default until a supplier answers Q-20). So does the supplier's heat.

## Mass

D-19, a default until a supplier objects (Q-06), after point 22: the mass of a day is its volume times the density of water at the day's mean temperature in that pipe, divided by 1000 and rounded to 0.01 t. The supply volume goes with t1, the return volume with t2.

The density in kg/m³, for t from 0 to 150 °C, is that of G. S. Kell (J. Chem. Eng. Data 20, 1975, 97, equation 16), rounded to 0.01:

> ρ = (999.83952 + 16.945176 t − 7.9870401·10⁻³ t² − 46.170461·10⁻⁶ t³ + 105.56302·10⁻⁹ t⁴ − 280.54253·10⁻¹² t⁵) ÷ (1 + 16.879850·10⁻³ t)

It is for 101.325 kPa. The pressure in a heating network raises the density by some 0.02 to 0.04 %, which is less than a flow meter's error; the archive doesn't report the pressure, so nothing is added. The formula is my choice, because the methodology names no table.

<!-- BEGIN GENERATED: density -->
| Temperature, °C | Density, kg/m³ |
| --- | --- |
| 0 | 999.84 |
| 20 | 998.20 |
| 50 | 988.04 |
| 65.54 | 980.26 |
| 75.45 | 974.58 |
| 90 | 965.32 |
| 105.41 | 954.41 |
| 150 | 916.83 |
<!-- END GENERATED -->

<!-- BEGIN GENERATED: mass-example -->
21 October 2026: 292.3 m³ at 76.39 °C is 284.70 t; 291.1 m³ at 66.57 °C is 285.19 t. Over all 13 sheets 63 523.1 m³ of supply is 61 748.37 t, 2.8 % less than the old journal's tonnes.
<!-- END GENERATED -->

## Totals, means and the carry-over

- **Totals** of heat, volumes, masses, hours worked and hours lost are the sums over all days that have values, estimated ones included.
- **The heat of the period** is the total of the days plus the correction, or the supplier's heat where [it applies](#when-a-person-must-enter-the-suppliers-heat).
- **Means** (D-34, a default until a supplier answers Q-21) of t1, t2, their difference and the flow difference V1 − V2 are plain means over the days that have a value and on which the meter worked more than 0 hours. Estimated days, missing days and idle days are left out. The mean difference is the mean of the daily differences, not the difference of the two rounded means. If there is no such day, the mean is empty, not 0.
- **Running totals.** The closing reading is the opening reading plus the totals of the days, for heat, both volumes, both masses and hours worked. The first period of a meter opens with its typed readings and 0 t; every other one with the closing readings of the newest statement of the period before. They are carried over unrounded: the old sheets lost up to 0.48 h by typing rounded ones (E-08).

<!-- BEGIN GENERATED: november -->
November runs from 24.10.2026 to 23.11.2026. It opens with the corrected 194.311 Gcal. The file has 30 of its 31 days; 23.11.2026 repeats 22.11.2026 (3.41 Gcal, 115.1 m³). Heat of the period 92.93 Gcal, closing reading 287.241, mean t1 77.49 °C and t2 58.02 °C.
<!-- END GENERATED -->

## Closing

A keeper closes a period from its last day on (D-32), and may do so on that day itself. The request goes to `journals`, which checks its own part ([rule](journals.md#closing-a-period-and-making-its-journal)) and calls `periods.close`. All of these must hold; each open one is a **blocker**, and the page of the period lists them in this order with the way to settle each:

| Code | Until |
| --- | --- |
| `periods.not_over` | today is the period's last day or later |
| `periods.earlier_open` | every earlier period of the same meter is closed |
| `periods.earlier_correction` | the period before of the same meter has no open correction |
| `periods.earlier_choice` | the period before of the same meter has no open [offer](metering.md#which-value-counts) |
| `periods.causes` | every day with more than 1 lost hour has a cause |
| `periods.choices` | every day with a typed and a file's value is decided ([metering.md](metering.md#which-value-counts)) |
| `periods.unanswered_checks` | every check with the severity "ask" is answered |
| `periods.supplier_heat` | the supplier's heat for these days is entered, where it is needed; only from the period's last day on |

- What is empty in the contract data stops nothing (D-20).
- The request names the figures the keeper saw, by a [fingerprint](data-model-storage.md#the-fingerprint) of the draft statement. If something changed since, the answer is `periods.changed`, and the page shows the new figures. So nobody closes numbers they haven't seen.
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

The request comes to `periods`, which checks what `metering` can't know, calls `metering.replace_meter`, and then makes the new periods. Rules for the dates are in [metering.md](metering.md#replacing-or-resetting-a-meter).

- The period that contains the old meter's last day ends on it, whatever its closing day was. Open periods of the old meter after that day are void (`removed_at`). The new meter's first period starts the day after its opening day, like [every first one](#first-and-last-day). So the month has two journals, both with its name, each with one device (D-35).
- **If the last day lies inside the newest closed period,** that period becomes shorter: a correction of the kind `end`, and a corrected journal. This happens when a replacement in the last days of a month is learned of afterwards.
- If the last day lies before the newest closed period, the answer is `periods.closed_after`: a whole journal would have to vanish. In practice it can't arise, because a period without readings of its meter isn't closed without somebody entering the supplier's figure.
- The period of the old meter before the change need not be closed before the new one's periods can be.
- **Taking it back:** a keeper can undo a replacement or reset that was entered by mistake, with a reason, as long as no period of the new meter is closed and the old one's shortened period has not been closed since: otherwise `periods.closed_after`.
  - The old meter has no last day again. The new row and its periods are void. The old meter's periods after its last closed one are [made anew](#making-periods-anew), without the ends that were moved and the splits that were entered in them. A correction of the kind `end` is gone.
  - Days that were typed for the new row count for the old one after a reset, because the device is the same. After a replacement they are outside.
  - Before it is confirmed, the dialog names the moves and splits that are lost and the number of typed days that will not count.

**The opening day** of a meter can be corrected here as well, while its first period is open. All its periods are [made anew](#making-periods-anew). Like taking back, it publishes `metering.meter_changed.v1`, so files that wait are looked at again.

**Spring 2026** (E-07): last day 23 March, opening day 25 May. March ends as it was, 63 days are a gap, and the first period of the new chain runs from 26 May. Its end is moved to 22 June.

## The comparison with the customer's journal

The scripts make the 13 periods of the workbook as the platform would have, with the readings there were then, and `heat_off` for every day that needs a cause, since the old journal corrects nothing.

<!-- BEGIN GENERATED: periods-table -->
| Sheet | Period | Days | Estimated days | Heat, Gcal | Closing heat | Supply, t | Mean t1 | Mean t2 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `10.25` | 24.09.2025 to 29.09.2025 | 6 | none | 8.92 | 3 127.160 | 2 198.60 | 72.17 | 68.15 |
| `10.25 2` | 30.09.2025 to 23.10.2025 | 24 | 22.10 from 20.10, 23.10 from 21.10 | 69.45 | 3 196.610 | 5 876.23 | 75.95 | 62.02 |
| `11.25` | 24.10.2025 to 23.11.2025 | 31 | 20.11 from 16.11, 21.11 from 17.11, 22.11 from 18.11, 23.11 from 19.11 | 103.11 | 3 299.720 | 3 703.81 | 79.43 | 51.82 |
| `12.25` | 24.11.2025 to 23.12.2025 | 30 | 22.12 from 20.12, 23.12 from 21.12 | 132.33 | 3 432.050 | 4 098.77 | 85.39 | 53.39 |
| `01.26` | 24.12.2025 to 23.01.2026 | 31 | 21.01 from 18.01, 22.01 from 19.01, 23.01 from 20.01 | 169.32 | 3 601.370 | 4 102.09 | 97.12 | 55.96 |
| `02.26` | 24.01.2026 to 23.02.2026 | 31 | 23.02 from 22.02 | 161.20 | 3 762.570 | 4 140.40 | 94.00 | 54.72 |
| `03.26` | 24.02.2026 to 23.03.2026 | 28 | 23.03 from 22.03 | 128.77 | 3 891.340 | 3 450.59 | 90.11 | 52.76 |
| `06.26` | 26.05.2026 to 22.06.2026 | 28 | none | 23.30 | 40.851 | 5 023.95 | 72.71 | 67.96 |
| `07.26` | 23.06.2026 to 22.07.2026 | 30 | 22.07 from 21.07 | 27.40 | 68.251 | 7 565.80 | 73.05 | 69.42 |
| `08.26` | 23.07.2026 to 23.08.2026 | 32 | 23.08 from 22.08 | 28.51 | 96.761 | 6 128.38 | 76.54 | 69.87 |
| `09.26` | 24.08.2026 to 23.09.2026 | 31 | 22.09 from 20.09, 23.09 from 21.09 | 33.96 | 130.721 | 5 851.52 | 70.79 | 63.46 |
| `10.26` | 24.09.2026 to 05.10.2026 | 12 | none | 15.50 | 146.221 | 4 265.89 | 75.30 | 71.58 |
| `10.26 2` | 06.10.2026 to 23.10.2026 | 18 | 22.10 from 20.10, 23.10 from 21.10 | 48.19 | 194.411 | 5 355.13 | 75.91 | 67.07 |
<!-- END GENERATED -->

Then every number and date that the platform prints is compared with the cell of the sheet where it would stand, rounded to 2 decimals:

<!-- BEGIN GENERATED: comparison -->
| Sheet | Cells | Same | Different | E-01 | E-03 | E-04 | E-05 | E-06 | E-08 | E-10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `10.25` | 105 | 70 | 35 |  | 4 |  | 3 | 28 |  |  |
| `10.25 2` | 321 | 250 | 71 | 4 | 4 |  | 1 | 64 | 2 |  |
| `11.25` | 405 | 320 | 85 | 4 | 4 |  | 1 | 78 | 2 |  |
| `12.25` | 393 | 309 | 84 | 4 | 4 | 1 | 1 | 76 | 2 |  |
| `01.26` | 405 | 317 | 88 | 3 | 4 |  | 4 | 78 | 2 |  |
| `02.26` | 405 | 308 | 97 | 13 | 4 | 2 | 1 | 78 | 2 |  |
| `03.26` | 369 | 288 | 81 | 6 | 4 |  | 1 | 72 | 2 |  |
| `06.26` | 369 | 297 | 72 |  | 4 |  | 10 | 58 |  | 4 |
| `07.26` | 393 | 301 | 92 | 3 | 4 |  | 10 | 76 | 2 |  |
| `08.26` | 417 | 320 | 97 | 3 |  | 1 | 11 | 80 | 2 |  |
| `09.26` | 405 | 320 | 85 | 4 | 4 |  | 1 | 78 | 2 |  |
| `10.26` | 177 | 123 | 54 |  | 4 |  | 8 | 40 | 2 |  |
| `10.26 2` | 249 | 190 | 59 | 3 | 4 |  | 1 | 52 | 2 |  |
| all | 4413 | 3413 | 1000 | 47 | 48 | 4 | 53 | 858 | 22 | 4 |
<!-- END GENERATED -->

A cell can have two findings. All differences are explained:

| Finding | What differs | Who is right |
| --- | --- | --- |
| E-01 | `02.26` repeats the wrong day, 4.91 Gcal instead of 5.02, and carries it on; means that count copied days | the rule of D-16; D-34 |
| E-03 | means that count empty rows as 0 | the platform: 75.91 °C, not 42.70 |
| E-04 | dates in the wrong month | the platform |
| E-05 | lost hours shown as 0 | the platform |
| E-06 | volume in the columns for tonnes (K and L of every day, row 49, rows 9 to 11), and nothing in the boxes for volume (rows 9 to 11 and 49) | the platform (D-19). It is most of the differences, because it concerns two cells of every day |
| E-08 | rounded closing readings, up to 0.58 h by the end of a chain | the platform |
| E-10 | June's means count seven days on which nothing flowed | the platform (D-34) |

The scripts check both sides of each difference: that the sheet shows what the finding says, and that ours follows from the sheet's own real days. Nine rules broken on purpose, such as a misprinted density or running totals that start one too high, each make them fail, and the masses are compared with a density table that is not made from the formula.

Not compared: columns that the sample fills with 0 and the platform leaves empty, because nobody measured them ([list](journals.md#what-stands-in-each-cell)). In all 13 sheets the daily heat, volumes and temperatures of the real days are the same in both.

## What another module asks

Only `journals` asks, with the operations in [contracts.md](contracts.md#operations-of-periods); the events are there too. `periods.points` passes on what `metering` says, so that `journals` can ask for the settings of a point without calling a third module.

## Errors

Beside the blockers: `periods.period`, `periods.statement` (not found); `periods.closed`, `periods.changed`, `periods.nothing_to_correct`, `periods.closed_after`, `periods.supplier_heat_not_needed` (conflict); `periods.end`, `periods.split_day`, `periods.cause_not_needed`, `periods.closing_day` (invalid). Blockers are of the kind `conflict`.
