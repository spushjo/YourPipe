# Kinds of metering

Summary: how figures are made for an open system, hot water, a mass the meter records itself, a constant in place of a sensor, a file with running totals, and a meter read by hand.
Read this when: you compute, check or show anything for a meter that isn't a closed Эльф-03, or somebody types a monthly reading.
Status: waiting for Q-39

## Purpose

**The problem.** The old journal of a building whose meter is read by hand [invents its days](../../discovery/evidence.md#two-more-buildings) in equal steps, and its temperatures too (E-16, E-17). And in an open system the formula for a closed one finds faults in good readings.

**Whose job.** The keeper's: the month of such a building goes like any other, and the paper says what was read day by day and what wasn't. [Numbers](../numbers.md) holds wherever nothing else stands here. How a model gets its profile is in [Meter models and journal forms](models-and-forms.md).

## What the meter measures

Each metering point says what it is; a keeper sets it when adding the meter. A change counts for open periods, and closed ones whose printed numbers it changes [need a corrected journal](../journal/corrections.md#readings-that-arrive-after-sending).

| | Closed | Open, or hot water | Nobody knows |
| --- | --- | --- | --- |
| `heat_mismatch` | supply mass × (t1 − t2) ÷ 1000, limits in [Numbers](../numbers.md#checks) | (M1 × (t1 − tc) − M2 × (t2 − tc)) ÷ 1000, asks above 5 % and 0.05 Gcal | silent |
| `mass_balance` | both directions | only if more came back than went in | silent |
| means of t1 and t2 | plain (D-34) | weighted by the mass of the same pipe over the same days; t1 − t2 is the difference of the two | plain |

- `KIND-01` **tc is the cold water temperature the meter computes with**, not the real one: a constant set in it, 0 if it uses none, or a column of its file.
- `KIND-02` Hot water without a returning pipe has no V2, М2 and t2: they must stay empty, in sums too, and are not 0.
- `KIND-03` **The heat on the paper must always be the meter's own.** Heat computed by either formula only checks it.
- `KIND-04` The page proposes "open" or "closed" if only one of the formulas fits the first file. A person must confirm.

<!-- BEGIN GENERATED: open-system -->
4 May 2023, a building in Vladivostok: 36.33 t at 55.03 °C in, 32.28 t at 48.87 °C back, cold water 5 °C. The meter says 0.40 Gcal, the open formula 0.40, the closed one 0.22.

| Means of November 2026 in the sample, °C | t1 | t2 | t1 − t2 |
| --- | --- | --- | --- |
| closed: plain | 77.49 | 58.02 | 19.48 |
| if it were open: weighted by mass | 76.87 | 61.72 | 15.15 |
<!-- END GENERATED -->

`KIND-05` **A mass the meter recorded is printed as recorded** (D-19), also where the meter has made the two pipes equal. Then the opening readings ask for the tonnes too, and their running total goes on. A meter that gives only tonnes leaves the cubic metres empty; nothing is computed backwards (our choice).

### Substituted values

With a sensor out of range some meters go on with a constant from the contract and count 24 hours. If a profile marks the code for that, the day counts as read, but it isn't a [full day](../numbers.md#days-without-readings) and feeds no estimate. Page and second sheet say so (our choice).

## Spreading a gap with running totals

D-43 and D-47. Between two known totals the meter has counted everything, whoever failed to read the days. So nothing is estimated:

> share of a day = (later total − earlier total − what days between have of their own) ÷ days without a reading

- `KIND-06` **There must be totals of everything the profile reads that adds up**: heat, volumes, masses, hours. If one is missing, the gap is estimated as usual, so that a day has one origin (I-03).
- `KIND-07` Each share must be rounded so that the days up to any day add up to the rounded part of the whole; the last takes the exact rest (our choice).
- `KIND-08` It must bear the mark `распределено`, never `расчёт`. The limit of 15 days doesn't apply. A share must feed no estimate and no mean. Its temperatures are empty; where we compute the mass, the mean temperature of the full days beside the gap serves for that alone.
- `KIND-09` It counts as measured in the formula of [point 61](../numbers.md#lost-hours-and-the-suppliers-figure). If the hours of all the days it was spread over fall short by more than one, [the cause](../journal/hard-months.md#the-cause-of-lost-hours) is asked once for all of them, because nobody knows on which they were lost (our choice, after D-18). A meter [read by hand](#a-meter-read-by-hand) is never asked about (D-61).
- `KIND-10` If shares take the place of estimated days of a closed period, they must be settled like readings (D-41). Readings that later take the place of shares change no sum if the gap lay inside one closed period, and nothing happens (D-43). If it reached over the end, the difference becomes a line in the next journal too (our choice; no decision speaks of it).

<!-- BEGIN GENERATED: shares -->
| Heat, Gcal | 12 October | 13 October | October in all |
| --- | --- | --- | --- |
| the meter read | 2.59 | 2.53 | 48.00 |
| estimated: the mean of the 11th and the 14th | 2.60 | 2.60 | 48.08 |
| spread: the file has running totals | 2.56 | 2.56 | 48.00 |

Made up: October was sent with 5.50 estimated for its last two days, and the next file has totals but begins on 27 October. The meter counted 13.89 Gcal from the 22nd to the 26th, 5.56 of it for the 22nd and 23rd: November has the line +0.06.
<!-- END GENERATED -->

`KIND-11` **Two checks for files with totals** ([ask](../numbers.md#checks)): `total_restarted`, if a total is lower than the one before, the opening reading included, leads to [recording a reset](../journal/period-days.md#a-meter-that-is-replaced-or-reset). `total_mismatch`, if a day's value and the difference of its totals lie more than 0.02 of the file's unit apart, finds a wrong column, or heat that the totals have and no day does (the limit is our choice). Only totals of two neighbouring days are compared; days without a line between them are [spread](#spreading-a-gap-with-running-totals) and ask nothing.

Water and electricity (D-13) can be stored and totalled in the same way and have no page and no form. A cold water meter, made up:

<!-- BEGIN GENERATED: water -->
```
Счётчик ВСХ-15;0012345
Дата;Объём, м3
01.10.2026;118,204
02.10.2026;120,377
03.10.2026;121,950
04.10.2026;124,081
05.10.2026;126,500
```

| Day | Total in the file, m³ | Volume of the day, m³ |
| --- | --- | --- |
| 30.09.2026, opening reading | 116.054 |  |
| 01.10.2026 | 118.204 | 2.15 |
| 02.10.2026 | 120.377 | 2.173 |
| 03.10.2026 | 121.950 | 1.573 |
| 04.10.2026 | 124.081 | 2.131 |
| 05.10.2026 | 126.500 | 2.419 |
<!-- END GENERATED -->

## A meter read by hand

D-47. Somebody writes down what the display shows, once a month. The old journal of such a building [invents its days](../../discovery/evidence.md#two-more-buildings) in equal steps and its temperatures (E-16, E-17).

- `KIND-12` **The metering point is marked "снимается вручную".** The keeper types a reading: the day, and the running totals of heat, supply volume and hours, in the unit of the display. What the meter doesn't show stays empty, on the paper too. A photo can be added.
- `KIND-13` A reading is what the meter had counted by the end of that day, like the opening readings. **Its days are [shares](#spreading-a-gap-with-running-totals)** of the difference to the reading before.
- `KIND-20` **A display in MWh or GJ has a running total of its own beside the journal's** (D-60). What it counted since the opening reading, [turned into Gcal](models-and-forms.md#what-a-profile-has-to-be-able-to-say) and rounded to 0.01, is added to the Gcal the last journal closed with. Always from the opening reading on, never month by month: then every column of the paper adds up and no rounding piles up (our choice). So the opening readings must ask for heat twice: as the display showed it, and in Gcal from that journal; without one the second follows from the first. The whole total must never be converted: the old journals used × 0.86, and 7 547.85 would become 7 546.49. MWh must be kept beside Gcal and spread and totalled like them, because [a form](../journal/printed-journal.md#the-second-suppliers-form) prints both.
- `KIND-14` **A reading needn't fall on the closing day.** Read on the 25th, it covers the 23rd as well. Until there is one from the period's last day or later, the period is open. The way out is a reading, an [earlier end](../journal/month.md#missing-days-at-the-end), or the [supplier's figure](../journal/hard-months.md#the-suppliers-figure); it must never be an estimate, for there is no full day to make one from.
- `KIND-15` **When a period is split**, the page should ask for a reading of the day before. Without one the shares stand, and the paper must say so.
- `KIND-16` A temperature somebody read stands on its day and must enter no mean.
- `KIND-17` A typed total may be changed only with a reason, like [a typed day](../numbers.md#which-value-counts). A lower one than before is refused, unless [a reset is recorded](../journal/period-days.md#a-meter-that-is-replaced-or-reset).
- `KIND-18` Files for such a point must be read as well. A day with its own reading keeps it, and the rest is spread.

The readings are those of [the second file](../../discovery/evidence.md#two-more-buildings), only that of 5 October is made up:

<!-- BEGIN GENERATED: hand -->
| Heat | Period | MWh counted | Opens at, Gcal | Closes at, Gcal | Gcal of the period |
| --- | --- | --- | --- | --- | --- |
| the display shows 8 776.57, then 8 859.30 MWh | 24.09 to 23.10.2026 | 82.73 | 7 547.85 | 7 618.98 | **71.13** |
| split, nobody read on 5 October | 24.09 to 05.10.2026 | 33.09 | 7 547.85 | 7 576.30 | **28.45** |
|  | 06.10 to 23.10.2026 | 49.64 | 7 576.30 | 7 618.98 | **42.68** |
| split, 8 796.43 read on 5 October | 24.09 to 05.10.2026 | 19.86 | 7 547.85 | 7 564.93 | **17.08** |
|  | 06.10 to 23.10.2026 | 62.87 | 7 564.93 | 7 618.98 | **54.05** |

In the first row 27 days have 2.37 and 3 days have 2.38.
<!-- END GENERATED -->

`KIND-19` **No entry without a connection.** The number is written on paper or photographed in the basement and typed upstairs.

### Hours that don't fit

By its hours the meter of the second file was read [up to two days beside the day on the sheet](../../discovery/evidence.md#when-the-meter-read-by-hand-was-read), and an opening reading was 19 days old (E-19, E-20). D-61:

- `KIND-21` **Too many or too few hours stop nothing.** If the hours counted between two readings differ by more than 1 from those of the days (our limit), the page must say so before closing: how many were counted, how many the days have, and that the meter was probably read on another day. It must ask for no cause and no other day, add no heat, and put no such note on the paper. The hours are spread as they were counted, so a day may have 39.20 of them. Lost hours stay empty, not 0, because nobody knows of any.
- `KIND-22` **Heat may be added only if the keeper says by themselves that the meter failed, and on which days.** Then [the formula or the supplier's figure](../journal/hard-months.md#the-suppliers-figure) applies as to any failed meter. These days lost the hours that the counted ones are short of 24 a day between the two readings, but at most 24 each, divided evenly among them (our reading of D-18 and D-61). If none are short, the formula adds nothing. The shares of heat stay as they are.

<!-- BEGIN GENERATED: hand-hours -->
|  | Hours counted | Lost hours | Point 61 adds, Gcal | Gcal of the period |
| --- | --- | --- | --- | --- |
| October 2025, the keeper says nothing | 1 176 of 720 | – | 0.00 | **134.81** |
| January 2026, the keeper says nothing | 695 of 744 | – | 0.00 | **210.95** |
| January 2026, it failed on 24 December | 695 of 744 | 24 | 7.28 | **218.23** |
| January 2026, it failed from 24 to 26 December | 695 of 744 | 49 | 14.87 | **225.82** |
<!-- END GENERATED -->

## Good when

| What a person can tell us | Until then, a session checks |
| --- | --- |
| Whoever reads by hand types three numbers and is done | October 2026 from its two readings to the paper in under a minute |
| The inspector gets a day's share with a calculator | from the second sheet of `form_read_by_hand.json` alone |

Pictures, made before D-60 and D-61, so where one differs, this text counts: [typing a reading](../../design/screens/period/hand-reading.png), [the month before](../../design/screens/period/hand-period.png) and [after it](../../design/screens/period/hand-period-read.png), [splitting it](../../design/screens/period/hand-split.png), [what a point measures](../../design/screens/buildings/point-kind.png). The first shows the reading before with its day, and what the new one makes of heat and heat per day before it is saved; the last, what follows for checks and means.

## Build order

Parts 1 to 3 stand in [Meter models and journal forms](models-and-forms.md#build-order).

| Part | One sees | Must match |
| --- | --- | --- |
| 4. Open systems | hot water on a journal, with weighted means | `open_system.json`, `form_hot_water.json` |
| 5. Totals | 12 and 13 October spread; a gap over the end of October | `october_gap_with_totals.json`, `november_spread_over_end.json` |
| 6. By hand | the month whole and split, with and without the reading between; hours that don't fit; a meter that failed | `read_by_hand.json`, `form_read_by_hand.json`, `form_read_by_hand_failed.json` |

## Open questions

- Which of the 100 buildings are open, have hot water apart, or are read by hand (Q-39).
- Whether a supplier wants hot water on a journal of its own or in the empty `Qг` of the sample's form.
