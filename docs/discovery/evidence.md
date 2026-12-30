# Evidence: what the real files show

Two files from one building in Vladivostok, one meter (Эльф-03 no. 19503113):

- `sources/journal_reports_example.xlsx`: the journal kept by hand. 13 sheets, 332 days, 24 September 2025 to 23 October 2026.
- `sources/one_input_example1.csv`: the meter's daily archive, 34 days, 20 October to 22 November 2026.

Most findings can be repeated with `python3 tools/kit/journal_check.py docs/discovery/sources/journal_reports_example.xlsx docs/discovery/sources/one_input_example1.csv`. Run it on every further journal a customer sends, and add what is new here.

This file records what is there. What the platform should do about it is a decision (`decisions.md`) or a question (`questions.md`).

## How a journal is made today

Someone exports the meter's archive, pastes it into columns V to AF of a copy of last month's sheet, and formulas carry it into the printed form (B to U). The opening readings (row 9) are typed from the previous sheet's closing readings (row 10). When the archive ends before the period does, the last rows are filled by copying earlier ones. Their dates are typed or autofilled: only they are real Excel dates, some with a stray second (`22.10.2026 0:00:01`), while the meter's own are text.

## What is wrong in the journal

| No. | Finding | Where | Size |
| --- | --- | --- | --- |
| E-01 | The last 1 to 4 days repeat earlier days exactly, unmarked. The copies are the last real days, in order; only in `02.26` does 23 February repeat the 21st and not the 22nd. The next sheet starts from the copied total, so the difference is never settled. | 10 of 13 sheets | 19 days; 66.56 of 949.85 Gcal, 7.0 % of all reported heat, 14.0 % in sheet `11.25` |
| E-02 | The meter file proves it for 22 and 23 October 2026. | `10.26 2`, rows 31 and 32 | Journal 588.3 m³ and 5.69 Gcal, meter 539.5 m³ and 5.59 Gcal |
| E-03 | Period averages count empty rows as zero. | M49, N49, O49, P49 of 12 sheets | October 2026: supply 42.70 °C shown, 75.91 °C over the 18 filled days |
| E-04 | Typed dates are a month off. | `12.25` B9, `08.26` B9, `02.26` V45 and with it B10 | 23.10.2025 for 23.11.2025; 22.06.2026 for 22.07.2026; 23.03.2026 for 23.02.2026 |
| E-05 | Hours the meter did not work are left out: "Тн" is 0 and so is the correction. The column "НС" is 0 as well, although the pasted archive has status codes on 34 days. | F49 and T55 of 6 sheets; column G of all 13 | June 2026: 184.48 h. The formula printed on the form would give 8.82 Gcal, on top of 23.30 |
| E-06 | Cubic metres stand in the tonnes columns unchanged. | K and L of all 13 sheets | 63 523 m³ would be about 61 748 t by density, 2.8 % less |
| E-07 | The workbook has no sheet for 63 days, and after them all running totals start again. | Between `03.26` (ends 23.03.2026) and `06.26` (starts 26.05.2026) | Supply 200 254.5 before, 525.491 after, same serial number |
| E-08 | Closing readings are rounded when they are typed into the next sheet. | 9 cells in 6 sheets | Up to 0.48 h |
| E-09 | Every sheet carries eight days of July 2022 from some other table, outside the printed area. | AL18 to AU38 | 80 cells per sheet. If they belong to another building, its data has been sent along |
| E-10 | June's averages also count the seven days on which the meter worked 0 hours and reported 18 to 20 °C. | `06.26` M49 to P49 | Supply 59.39 °C over all 28 days, 72.71 °C over the 21 days it worked |

## What the form shows and leaves empty

- Contract number, identifier, responsible person and all device settings (row 6) are empty or 0 on every sheet.
- Of 18 value columns the sample fills ten: hours worked, V1, V2, M1, M2, their difference, t1, t2, dt and heat.
- A note box quotes point 61 of the methodology: correction = heat ÷ hours worked × hours of downtime.
- Two signatures: the consumer's representative, and the supplier's inspector who accepts the report.

## Periods

| Sheet | First to last day | Days | Mean t1 − t2 |
| --- | --- | --- | --- |
| `10.25` | 24.09 to 29.09.2025 | 6 | 4.01 |
| `10.25 2` | 30.09 to 23.10.2025 | 24 | 14.86 |
| `11.25` | 24.10 to 23.11.2025 | 31 | 27.93 |
| `12.25` | 24.11 to 23.12.2025 | 30 | 32.22 |
| `01.26` | 24.12.2025 to 23.01.2026 | 31 | 41.85 |
| `02.26` | 24.01 to 23.02.2026 | 31 | 39.17 |
| `03.26` | 24.02 to 23.03.2026 | 28 | 37.03 |
| `06.26` | 26.05 to 22.06.2026 | 28 | 3.72 |
| `07.26` | 23.06 to 22.07.2026 | 30 | 3.61 |
| `08.26` | 23.07 to 23.08.2026 | 32 | 6.92 |
| `09.26` | 24.08 to 23.09.2026 | 31 | 7.18 |
| `10.26` | 24.09 to 05.10.2026 | 12 | 3.72 |
| `10.26 2` | 06.10 to 23.10.2026 | 18 | 8.96 |

Periods mostly end on the 23rd, twice on the 22nd. Both Octobers are split in two, and the temperature difference jumps at the split, which points to the start of heating.

## The meter file

- First line: `Архив прибора:Эльф (19503113).Посуточный архив`. Then headers, then one row per day. Dates are in US order (`10/20/2026 0:00`), although the journal's pasted archive has `20.10.2026 0:00:00`. Something between the meter program and this file changed them, probably Excel. `11/5/2026` alone could be either month.
- Columns: date, status, hours worked, `Q1_под` (heat), `V1_под`, `V1_обр`, `T1_под`, `T1_обр`, then a second status and hours, and `Vc`. The second pair and `Vc` are nearly always `Ok`, 24 and 0; what they measure is unknown.
- Status codes seen in both files: `Ok`, `Vпод_min`, `Vобр_min`, `Tпод_Тобр`, joined with semicolons.
- Volume × density × temperature difference reproduces the meter's own heat within 0.8 % on each of the 34 days. Without the density it would be up to about 3 % too high. So the columns are volumes, and this is a usable check for a broken row.
- Return volume is above supply volume on 50 of the journal's 332 days, by little. That is normal here, not an error.
- Between 9 and 11 November 2026 the daily volume falls from 247.0 to 75.6 m³ while heat stays near 3 Gcal: a real change of mode. A check that rejects sudden jumps would reject good data.
- It covers the next period, 24 October to 23 November 2026, except its last day.

## When the archive was exported

The last day the meter was read for, in the ten sheets with copied days. It is always between the 19th and the 22nd, one to four days before the period ends.

| Sheet | Last real day | Copied days |
| --- | --- | --- |
| `10.25 2` | 21.10.2025 | 2 |
| `11.25` | 19.11.2025 | 4 |
| `12.25` | 21.12.2025 | 2 |
| `01.26` | 20.01.2026 | 3 |
| `02.26` | 22.02.2026 | 1 |
| `03.26` | 22.03.2026 | 1 |
| `07.26` | 21.07.2026 | 1 |
| `08.26` | 22.08.2026 | 1 |
| `09.26` | 21.09.2026 | 2 |
| `10.26 2` | 21.10.2026 | 2 |

`10.25`, `06.26` and `10.26` have none.

## Lost hours by status code

- 34 of the 313 real days lost hours. `Tпод_Тобр` stands on 24 of them, `Vпод_min` and `Vобр_min` together on 14. No code names a fault or a loss of power.
- The formula of point 61 applied to every lost hour gives 9.17 Gcal over the 13 sheets: 8.82 in June, 0.35 in the others. The 24 days that lost up to one hour make about 0.23 Gcal of it.
- June lost 27.5 % of its hours (184.48 of 672).
- The difference t1 − t2 is below 3 °C on 20 real days: 7 in `06.26` (the idle ones), 7 in `07.26`, 3 in `08.26` and 3 in `10.26`.
- At both split Octobers the daily heat about doubles within two days, from 1.38 to 2.79 Gcal in 2025 and from 1.19 to 3.07 in 2026. On 14 and 15 October 2025 the volume falls from 318.4 to 137 m³ a day while heat stays above 3 Gcal, like the change of November 2026.

## Three ways to estimate the last days

The test of `estimate_error.json` with a third way added on 30 December 2026: hide the last real days of each sheet, estimate their heat, compare. Sum of the errors without their signs, divided by the real heat; 13 sheets, 12 for four days.

| Hidden days | Repeat the last days (D-16) | Mean of the last full days | Mean of the period |
| --- | --- | --- | --- |
| 1 | 8.6 % | 9.1 % | 15.7 % |
| 2 | 9.5 % | 9.6 % | 14.3 % |
| 3 | 8.6 % | 8.3 % | 13.0 % |
| 4 | 6.9 % | 7.3 % | 12.7 % |

"Last full days" goes back over days with 24 hours of work until 68 hours are collected, which is three days: heat ÷ hours × 24. This is how [ЛЭРС УЧЁТ](https://docs.lers.ru/manual/reporting/templates/system-report-examples/measurepoint-parameters-sheet/calc-average-values.html) does it. For 22 and 23 October 2026 it gives 5.51 Gcal, repeating 5.69, the meter 5.59.

## The balance of the two pipes

Supply mass minus return mass, divided by supply mass, on real days with flow. It lies between −1.31 and 0.32 % on the 306 days of the journal, between −0.80 and 0.70 % on the 34 of the export, and between −0.45 and 0.08 % over a period. A limit of 2 % would never have been reached.

## Heat from one period to the next

Mean heat of a day with real readings and hours worked, and its change from the period before; computed on 30 December 2026 from both files. `11.26` is the export from 24 October to 22 November. A limit of 15 % would have fired in 8 of the 13 changes, one of 20 % in 6. Between `03.26` and `06.26` lie the 63 days of E-07.

| Period | Gcal a day | Change |
| --- | --- | --- |
| `10.25` | 1.49 | |
| `10.25 2` | 2.90 | +95 % |
| `11.25` | 3.28 | +13 % |
| `12.25` | 4.31 | +31 % |
| `01.26` | 5.45 | +26 % |
| `02.26` | 5.21 | −4 % |
| `03.26` | 4.64 | −11 % |
| `06.26` | 1.11 | −76 % |
| `07.26` | 0.92 | −17 % |
| `08.26` | 0.89 | −3 % |
| `09.26` | 1.09 | +22 % |
| `10.26` | 1.29 | +19 % |
| `10.26 2` | 2.67 | +107 % |
| `11.26` | 2.98 | +12 % |

## Typing slips and the checks

What if a person types a day and slips once? On the 340 days of both files with heat and hours, each of the six typed values was changed in every way of four kinds: two neighbouring digits swapped, one digit off by one, one digit left out, the decimal point left out. That makes 25 789 slips, each counted alike. Then the [checks](../spec/modules/metering/readings.md#checks-on-readings) that refuse or ask were applied, without `repeated_day` and `total_restarted`. Without a slip none of them fires.

| Slip | Stopped | | Value | Stopped |
| --- | --- | --- | --- | --- |
| point left out | 100 % | | heat | 63 % |
| digits swapped | 71 % | | supply volume | 61 % |
| digit left out | 45 % | | t1, t2 | 55 %, 54 % |
| digit off by one | 40 % | | hours worked | 41 % |
| all | 50 % | | return volume | 28 % |

A wrong heat that passes is off by at most 0.33 Gcal. The next digit counts most: slips in the last digit are nearly always too small to be seen.

## June 2026, the hardest sheet

From 26 May to 1 June the meter reports 0 hours, no flow, and 18 to 20 °C in both pipes; on 2 June it worked 7.52 hours. Either the supply was off, or the meter was not yet in the pipe. It follows the gap of E-07. Whether 184.48 hours call for a correction depends on which it was, and the journal does not say.

## The rules behind the form

The methodology is order 99/пр of the Ministry of Construction, 17 March 2014, issued under government decree 1034 of 18 November 2013. Read on 26 December 2026 in a [public copy](https://files.stroyinf.ru/Data2/1/4293768/4293768408.htm) in which the formulas are images. On 30 December 2026 ConsultantPlus showed no amendment of it. The decree has changed: the [copy](https://files.stroyinf.ru/Data2/1/4293776/4293776970.htm) we first used is the edition of 23.02.2019, the current one is of 25.11.2021 and sends managing companies to housing law in point 111. What follows from that is in [the research](../research/metering-rules.md).

- Point 22: mass is volume times density at the measured temperature.
- Point 56 lists the abnormal situations; point 59 sums their hours.
- Point 61: the correction for abnormal hours. The form quotes it.
- Point 62: above 15 days of certain failures in a period, consumption is calculated by section 8 instead of measured.
- Points 69 and 71: what replaces readings when a meter is out of order or readings are late.

## What the owner told us

On 26 December 2026, from experience and not measured:

- One monthly journal takes a person up to 10 minutes today, about 4 on average.
- The first three customers together have 30 to 300 buildings.

## What we do not know

One building, one meter, one supplier. Nothing here shows another meter model's export, an hourly archive, a journal the supplier returned, water or electricity, or how the numbers turn into a bill.
