# Numbers

Summary: how a meter's readings become the figures of a journal: which value counts, missing days, lost hours, mass, sums, means, running totals, the settlement of an estimate, rounding, and the checks.
Read this when: you compute, store, compare or show any figure, or one differs from what somebody expected.
Status: waiting for Q-01, Q-05, Q-06, Q-20, Q-21, Q-24, Q-25

## Purpose

**The problem.** The old sheets count empty rows as zero, so October's mean supply temperature is 42.70 °C instead of 75.91 (E-03), and they print volume as mass (E-06).

Residents pay by these figures. Every number here is computed from the customer's files by `tools/reference/`, whose results in `tools/reference/expected/` are what the product must match exactly, not within a tolerance. "The methodology" is order 99/пр.

## Out of scope

Who names a cause and when a figure is needed: [Hard months](journal/hard-months.md). Open systems, recorded masses, running totals in a file, meters read by hand (D-43, D-45, D-47): [Kinds of metering](meters/kinds-of-metering.md).

## Units and rounding

Heat is in Gcal, volume in m³, mass in t, temperature in °C, time in hours. Decimal numbers must stay decimal from the file to the paper; a binary fraction turns 67.07 into 67.069999999999993.

Rounding must be half away from zero and may happen only here:

1. the density, to 0.01 kg/m³, and the mass of a day, to 0.01 t;
2. each value of an estimated day, to 0.01 (D-16);
3. a mean of the period and the correction for lost hours, to 0.01, as the last step;
4. any number when it is printed or shown, to 0.01.

Everything else must be exact: sums and running totals are taken over unrounded values and carried on unrounded. Mass is rounded per day so that a supplier with a calculator gets our total from the printed days (our choice).

## What a day is

- `NUM-01` The date the meter prints: the row `10/21/2026 0:00` is 21 October. The sample's journal reads it so; nobody who knows the device has confirmed it. A wrong guess would shift every period by one day.
- `NUM-02` A day has 24 hours. Hours lost must be 24 minus the hours worked.
- `NUM-03` "Today" is the date in the organisation's time zone, for the sample Vladivostok. It decides from when a period can be closed, never a figure.

## From a cell to a value

The program does the work of reading, not the keeper: no day is lost because of how it is written ([the owner on the trial](../research/trial-notes.md#what-the-owner-said)). Where the line runs between the three is our choice.

| A cell has | For example | Then |
| --- | --- | --- |
| **one possible reading** | `2,81`; `30 087,50`; `'2.81`; `2.81 Гкал`; `24:00` hours; `2026-10-21`, `21.10.26` or Excel's day number 46316 | it is taken like any other |
| **a likely one** | `1,292` in a file that never shows which sign its commas are; `2,81` torn into two cells, because the comma also separates them | the page proposes the value and says why. The keeper confirms all cells of the same kind at once; until then the day has no reading |
| **none** | nothing; `-`; `###` | the page asks for this one value. The rest of the line is filled in already |

- `NUM-04` The file decides what a cell leaves open: its other lines show the decimal sign, as they show [day and month](journal/month.md#reading-the-file).
- `NUM-05` Titles are found on whichever line they stand, also with other spaces, in other case, or with a Cyrillic `Т` for a Latin one. Empty lines, lines above the titles and sums below the days are no bad lines.
- `NUM-06` The origin of a value must show the cell as it stood in the file.
- `NUM-07` [Checks](#checks) must come after reading, for every value alike.
- `NUM-08` **Never:** a digit changed, a unit converted without a profile that says so, a value taken from a neighbouring day or computed from the others. `2.81 ГДж` in a column of Gcal is no spelling of 2.81 Gcal. Residents would pay for the guess, and the checks see a wrong heat, not every wrong volume.

`export_messy.csv` in `tools/reference/expected/` is the sample's export written in such ways (made up), and must give the same 34 days.

## Which value counts

Every value a day ever had must be kept, with its origin. Nothing is overwritten.

- `NUM-09` Between two files the one uploaded later must count (D-31), also if it was read first; within one upload the one that [reaches further](journal/many-buildings.md#many-files-at-once).
- `NUM-10` A keeper may type a missing day or correct a wrong one, always with a reason: heat, both volumes, both temperatures and the hours, all six (D-31). Typed values have at most 2 decimals, or the printed days would not give the printed sum (our choice). A typed day counts like a reading and is marked "вручную". To guess, there is the estimate.
- `NUM-11` If a file has another value for a typed day, the keeper must choose, and until then the typed one counts and the period stays open (D-31). A file that says the same asks nothing, and the day stays marked as typed. A value the keeper had before them when they typed is not asked about again.
- `NUM-12` A typed value may be taken back, with a reason. Then the file's counts again, or the day is missing.
- `NUM-13` If somebody else changed the day meanwhile, nothing may be saved, and the new value is shown.

## A day on which the meter stood still

A line with 0 hours worked is a reading, whatever else in it is empty (D-44): its heat and volumes are 0, its temperatures stay empty if they were. It must never be estimated. In October 2026 an estimate would have invented 2.75 Gcal for each such day. It leads to the question for [the cause](journal/hard-months.md#the-cause-of-lost-hours). A keeper can also say it of a day without a line.

## Days without readings

D-16, a default until a supplier answers Q-01; days inside a period D-43.

A **full day** has a real or typed reading, 24 hours of work, water that flowed, and no [constant in place of a sensor](meters/kinds-of-metering.md#substituted-values). Only full days may feed an estimate, never another estimate. They may lie in the neighbouring period of the same meter, never further away and never at another meter.

- `NUM-14` **At the end of what is known:** each missing day must be the mean of the last three full days before the gap. If there are only one or two, their mean.
- `NUM-15` **With full days on both sides:** each missing day must be the mean of the nearest full day before and the nearest after.
- `NUM-16` With no full day before the gap, nothing may be estimated, and a person types the day.
- `NUM-17` The mean must be taken for every value, masses and temperatures too. t1 − t2 and V1 − V2 are the differences of these rounded means, not means of their own, so that the printed row is right by calculator (our choice). An estimated day has 24 hours, no status codes and no cause, and carries the mark "расчёт" and the days it was made from.
- `NUM-18` Only days up to today can be missing; later ones are empty.
- `NUM-19` **A supplier may want the last full days repeated instead of their mean** (D-16). That is [a setting of the form](meters/models-and-forms.md#a-second-form) and applies only at the end of what is known.
- `NUM-20` At most 15 days of a period may be estimated. If more are missing, none is, and [the supplier's figure](journal/hard-months.md#the-suppliers-figure) stands for them.
- `NUM-21` Next to a day on which the meter stood still or no water flowed, the estimate must wait for [an answer](journal/hard-months.md#days-without-lines-from-a-broken-meter).

<!-- BEGIN GENERATED: october -->
| October 2026 | Heat, Gcal | Supply, m³ | Supply, t | t1, °C |
| --- | --- | --- | --- | --- |
| 19.10 read | 2.57 | 296.20 | 288.63 | 75.67 |
| 20.10 read | 2.88 | 296.00 | 288.48 | 75.45 |
| 21.10 read | 2.81 | 292.30 | 284.70 | 76.39 |
| **22.10 and 23.10, each: the mean** | **2.75** | **294.83** | **287.27** | **75.84** |

Their t1 − t2 is 75.84 − 66.30 = 9.54, while the mean of the three days' differences is 9.53.

Sixteen days read give 42.50 Gcal, the period 48.00. If 12 and 13 October were missing as well, each would be 2.60, the mean of the 11th and the 14th; the meter read 2.59 and 2.53.
<!-- END GENERATED -->

`NUM-22` **No weather in the estimate.** For single days it makes the error [two to four times as large](../research/readings-quality.md#estimating-a-missing-day).

## Lost hours and the supplier's figure

D-18 and D-42, defaults until a supplier answers Q-05 and Q-25. When each applies is in [Hard months](journal/hard-months.md).

> correction = measured heat ÷ hours worked × lost hours of the days with the cause `meter_failed`

- `NUM-23` This is point 61 of the methodology, which the form quotes. Measured heat and hours worked are sums over the days with a real or typed reading and those that were [spread](meters/kinds-of-metering.md#spreading-a-gap-with-running-totals), these days included. Estimates must be left out, or they would multiply themselves.
- `NUM-24` Only days that lost more than 1 hour have a cause; of such a day all lost hours count. Without one the correction is 0.
- `NUM-25` The supplier's figure for the failed days must replace the correction. The figure for unread days is added beside it.

## Mass

D-19, a default until a supplier objects (Q-06). The Эльф-03 measures cubic metres, and the old journals print them under "тонны" unchanged (E-06). The mass of a day is its volume times the density of water at that day's temperature in the same pipe (point 22 of the methodology), supply with t1, return with t2. A mass that a meter records itself is [printed as recorded](meters/kinds-of-metering.md#what-the-meter-measures).

Density in kg/m³ for t from 0 to 150 °C, after G. S. Kell (J. Chem. Eng. Data 20, 1975, 97, equation 16). The methodology names no table, so the formula is our choice:

> ρ = (999.83952 + 16.945176 t − 7.9870401·10⁻³ t² − 46.170461·10⁻⁶ t³ + 105.56302·10⁻⁹ t⁴ − 280.54253·10⁻¹² t⁵) ÷ (1 + 16.879850·10⁻³ t)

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

## Sums and means

- `NUM-26` **Sums** of heat, volumes, masses, hours worked and hours lost must go over all days of the period, estimated ones included.
- `NUM-27` **Means** of t1, t2, t1 − t2 and V1 − V2 are plain means over the days with a real or typed reading on which water flowed (D-34, a default until a supplier answers Q-21). Estimated days, days with 0 hours and days without flow must be left out. The mean difference is the mean of the daily differences. Without such a day the mean is empty, not 0. The old sheets counted empty rows as 0: 42.70 °C in October instead of 75.91 (E-03). In an open system the temperatures are [weighted by mass](meters/kinds-of-metering.md#what-the-meter-measures) (D-45).

## Running totals and the heat of the period

- `NUM-28` **Closing reading = opening reading + sum of the days + [settlement](#settling-an-estimate)**, for heat, both volumes, both masses and hours worked.
- `NUM-29` The first period must open with the typed readings and 0 t, every other one with the closing reading of the one before.
- `NUM-30` **The heat of the period** is the sum of the days, plus the settlement, plus the [correction for lost hours and the supplier's figures](#lost-hours-and-the-suppliers-figure). These two are shown apart and are not part of the closing reading, so that it stays comparable with the meter (D-33, a default until a supplier answers Q-20). While a needed figure is missing, the heat of the period is not known, and no sum pretends to be it.
- `NUM-31` The total is what the building took at the meter. A supplier may add losses in the pipe from the contract, so it must never be called the amount billed.

## Settling an estimate

D-41, a default until a supplier answers Q-24. When it happens is in [A month](journal/corrections.md#readings-that-arrive-after-sending); the figures of October stand there too.

> settlement = sum of the real readings − sum of the estimates, over the days of earlier closed periods of this meter that were estimated in their newest version, have a reading now, and stand in no earlier settlement

- `NUM-32` It must be taken for heat, both volumes, both masses and hours worked. All of it enters the sums, never only the heat.
- `NUM-33` It must be computed anew as long as the period is open, and frozen when it is closed.
- `NUM-34` It must enter no mean and no estimate, and it isn't a day.
- `NUM-35` Real readings that equal the estimate are a settlement of 0.00 and must be shown, because the supplier was told that they were missing.

So the closing reading of November is the same whether October is settled by the line or closed anew.

## Checks

A check finds a reading that can't be right. It must never change a value. **Refuse:** the line of a file is not taken, a typed day is not saved. **Ask:** the value counts, and the period stays open until a keeper confirms it with a note or corrects it. **Note:** it is shown.

| Check | | Fires when | Why |
| --- | --- | --- | --- |
| `hours_range` | refuse | hours below 0 or above 24 | |
| `negative` | refuse | heat or a volume below 0 | a sum would hide it |
| `temperature_range` | refuse | below 0 or above 150 °C, on a day with hours | the density holds from 0 to 150 °C; the sample has 18.30 to 105.41 |
| `future_day` | refuse | the day is after the day of the upload | the meter's clock, or day and month exchanged |
| `heat_mismatch` | ask | heat differs from supply mass × (t1 − t2) ÷ 1000 by more than 3 % of the metered heat **and** by more than 0.03 Gcal | a wrong column, unit or digit. For a closed system; an open one has [its own formula](meters/kinds-of-metering.md#what-the-meter-measures) (D-45) |
| `mass_balance` | ask, note | over the days of the period with readings and flow, the masses of the two pipes differ by more than 4 % of the supply: asks once the period's last day has come. A single day above 4 % is a note | the supplier may throw out the period if more comes back than two flow meters can err, and the methodology (point 92) [judges that over the period](../research/readings-quality.md#the-balance-is-judged-over-the-period). A question for each day would come on 50 of the ТВ-7's 373 days |
| `heat_without_hours` | ask | 0 hours, but heat or a volume above 0 | |
| `total_restarted`, `total_mismatch` | ask | only for files with [running totals](meters/kinds-of-metering.md#spreading-a-gap-with-running-totals) | |
| `repeated_day` | ask | heat above 0, and heat, volumes and temperatures equal to those of one of the 31 days before | a copied day: all 19 of the sample, and no real one (E-01) |

The limits are [our own trial](../research/readings-quality.md#our-checks-tried-on-real-days) on one closed building. An answer holds for the day's values and is asked again only when they change.

<!-- BEGIN GENERATED: heat-check -->
Over 338 days with readings and heat the largest difference is 0.03 Gcal (16.01.2026: meter 6.43, computed 6.4) and the largest share 2.2 % (04.08.2026: 0.82 against 0.8). On 09.11.2026 it is 0.01 Gcal (3.2 against 3.19). On 11.11.2026 it is 0 Gcal (2.68 against 2.68).

More mass came back than went in on 188 of 338 days with flow, by 1.31 % at most, and less by 0.70 % at most, so `mass_balance` notes 0 days. Over each of the 14 periods the balance lies between −0.45 and +0.10 %, and it asks in 0.

| If a profile | `heat_mismatch` asks on, of 338 days | Then |
| --- | --- | --- |
| is right | 0 |  |
| takes GJ for Gcal | 338 | 21 October 2026 would be 11.76 against 2.8 |
| exchanges t1 and t2 | 338 |  |
| exchanges V1 and V2 | 14 | on the other days nothing notices, `mass_balance` neither: whoever makes a profile has to look at the titles |
<!-- END GENERATED -->

`NUM-36` **What must stay quiet.** From 9 to 11 November 2026 the volume falls from 247.0 to 75.6 m³ a day while the heat stays near 3 Gcal: a real change of mode. A check on jumps of volume would reject good days, so there is none. A temperature difference below 3 °C is summer, not an error.
