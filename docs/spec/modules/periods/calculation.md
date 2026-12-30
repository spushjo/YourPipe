# Calculation

Summary: the supplier's heat, and lost hours with their cause. Everything else is in [Numbers](../../numbers.md).
Read this when: you write `hard-months`.

Rounding is in [Units, precision and rounding](../../numbers.md#units-and-rounding). Points of the methodology are those of order 99/пр. Every number here comes from `tools/reference/`; the same scripts give the expected results for the tests. A rule without a source is my own choice.

## When a person must enter the supplier's heat

The heat of the whole period is the figure the supplier calculated, typed by a keeper with the name of its document, if one of these holds:

- more than 15 days of the period are missing, all gaps together;
- more than 15 days have the cause `meter_failed`. D-16 counts days, not hours: a day that lost two hours because the meter failed is one of them;
- a gap has no [full day](../../numbers.md#days-without-readings) to be estimated from, and nobody types the days;
- there are `meter_failed` days and the meter worked 0 hours in the whole period, so that the formula of point 61 has nothing to divide by.

D-42 and D-18 (30 December) also limit the hours in which the meter failed or lost its power. That is not worked into this document or the scripts yet; `hard-months` does it.

When a person enters it, no day is estimated: missing days stay empty, on the paper too, and the closing reading holds only what was measured. The correction for lost hours is 0.

- The figure is from 0 to 100 000 Gcal, the name of the document has 1 to 200 characters. It can be entered from the period's last day on; before that the answer is `periods.not_over`. From that day on, too, a period that needs it has the blocker `periods.supplier_heat`, with the first of the four that holds as its reason: `missing`, `failed`, `nothing_to_repeat`, `no_hours`. In a running period many days can be missing only because nobody has uploaded a file yet, so there it blocks nothing and asks for nothing.
- It was calculated for certain days, so it is stored with the first and last day of the period and counts only while the period has these days. After a moved end it is asked for again.
- When it isn't needed it can't be entered; one that was entered stays on record and stops counting as soon as readings make it unnecessary.

<!-- BEGIN GENERATED: limit-15-days -->
| October 2026, 6 to 23 | 15 days missing (from 9 October) | 16 days missing (from 8 October) |
| --- | --- | --- |
| Missing days | each the mean of 06.10, 07.10 and 08.10.2026 | left empty; none is estimated |
| Heat measured and estimated, Gcal | 51.67 | 5.97 |
| Closing heat reading | 197.931 | 152.231 |
| Heat of the period, Gcal | 51.67 | 31.50, typed from the supplier's document (made-up figure) |

| Made up: every day has readings, and on the last days the meter failed for 12 of 24 hours | 15 such days | 16 such days |
| --- | --- | --- |
| Lost hours of these days | 180.00 | 192.00 |
| Correction, Gcal | 34.35 | 0.00, because the supplier's heat takes its place |
| Heat of the period, Gcal | 82.44 | 61.00, typed from the supplier's document |
<!-- END GENERATED -->

## Lost hours and their cause

D-18, a default until a supplier answers Q-05. `hours_lost` of a day is 24 minus the hours worked. The journal shows them for each day and in total, whatever their cause.

- The page of the period lists the days that need a cause; one tick can name several, and no cause is proposed.
- For every day with a value and **more than 1 lost hour** a keeper names the cause, for one day or several at once. Until then the period can't be closed: `periods.causes`. The status codes are shown beside it and decide nothing (Q-05).
- **`heat_off`**: the supply was off, for repair, in summer, or because the building is not yet connected. Nothing is corrected. A planned shutdown is this.
- **`meter_failed`**: the meter didn't measure although heat may have flowed. The formula of point 61, which the form quotes, applies to all lost hours of these days:

> correction = measured heat ÷ hours worked × lost hours of the `meter_failed` days, rounded to 0.01 Gcal

- Measured heat and hours worked are the sums over the days with values, not over estimated ones: an estimate would multiply itself.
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
