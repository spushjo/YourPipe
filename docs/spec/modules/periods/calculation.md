# Calculation

Summary: every figure of a period: days without readings, the supplier's heat, lost hours and their cause, mass, totals, means and the carry-over.
Read this when: you change `periods/calc`, compute or estimate anything a journal reports, or a number differs from what somebody expected.

Rounding is in [Units, precision and rounding](../../system/data.md#units-precision-and-rounding). Points of the methodology are those of order 99/пр. Every number here comes from `tools/reference/`; the same scripts give the expected results for the tests. A rule without a source is my own choice.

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

## When a person must enter the supplier's heat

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
