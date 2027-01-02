# Evidence: what the real files show

Two files from one building in Vladivostok, one meter (Эльф-03 no. 19503113). Two further journals are described [below](#two-more-buildings).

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
- Columns: date, status, hours worked, `Q1_под` (heat), `V1_под`, `V1_обр`, `T1_под`, `T1_обр`, then a second status and hours, and `Vc`. The second pair and `Vc` are nearly always `Ok`, 24 and 0. By the [maker's manual](http://www.encont.ru/files/elf_manual.pdf) (1.2.2, table 1.5) `Vc` is a separate channel that counts water, with its own hours; which water, nobody has told us.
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

What if a person types a day and slips once? On the 340 days of both files with heat and hours, each of the six typed values was changed in every way of four kinds: two neighbouring digits swapped, one digit off by one, one digit left out, the decimal point left out. That makes 25 789 slips, each counted alike. Then the [checks](../spec/numbers.md#checks) that refuse or ask were applied, without `repeated_day` and `total_restarted`. Without a slip none of them fires.

| Slip | Stopped | | Value | Stopped |
| --- | --- | --- | --- | --- |
| point left out | 100 % | | heat | 63 % |
| digits swapped | 71 % | | supply volume | 61 % |
| digit left out | 45 % | | t1, t2 | 55 %, 54 % |
| digit off by one | 40 % | | hours worked | 41 % |
| all | 50 % | | return volume | 28 % |

A wrong heat that passes is off by at most 0.33 Gcal. The next digit counts most: slips in the last digit are nearly always too small to be seen.

## Candidates for further checks

How often a further check would have asked, counted on 30 December 2026 on the 332 days of the journal in their order (19 of them copies) and on the 34 of the export. The [checks we have](../spec/numbers.md#checks) say nothing on any of them, except `repeated_day` on the 19 copies.

| Check | Journal | Export |
| --- | --- | --- |
| heat off volume × density × difference by more than 3 % and 0.03 Gcal | 0 | 0 |
| masses of the two pipes differ by more than 2 %; by more than 1 % | 0; 2 | 0; 0 |
| lost hours without a code, or a code with 24 hours | 0 | 0 |
| supply temperature as on the day before; return temperature | 3; 4 | 0; 0 |
| heat 50 % off the day before | 3 | 0 |
| volume 30 % off the day before | 12 | 2 |
| heat 30 % off the mean of the 7 days before; volume | 21; 40 | 0; 9 |
| t1 − t2 below 3 °C | 20 | 0 |

- The three jumps of heat are 29 September 2025 (+65 %) and 5 October 2026 (+97 %), each the day before an October was split, and 3 June 2026 (+140 %), after the idle week.
- With 3 % and 0.03 Gcal the checks stop 53 % of single typing slips instead of 50 %, and a wrong heat that passes is off by at most 0.14 Gcal instead of 0.33. This count has 24 170 slips on the 338 real days with heat, fewer than the one [above](#typing-slips-and-the-checks), because it counts once the two days that stand in both files, and once the slips of a kind that give the same number.
- Against the same period of the year before, the heat per day of `10.26`, `10.26 2` and `11.26` is 12, 8 and 9 % lower.

## Every possible gap, estimated

Like the [test on the last days](#three-ways-to-estimate-the-last-days), but with every run of 1 to 15 real days inside a period hidden in turn, and earlier periods of the same meter allowed as a source. Heating season only; 175 gaps of one day, 151 of four, 69 of fifteen. The gaps overlap, so the figures are not independent.

| Way | 1 day | 2 | 3 | 4 | 7 | 15 |
| --- | --- | --- | --- | --- | --- | --- |
| repeat the last days (D-16) | 5.2 % | 6.7 % | 7.5 % | 8.2 % | 10.3 % | 12.2 % |
| mean of the last three full days | 6.6 % | 7.0 % | 7.5 % | 7.9 % | 9.3 % | 12.3 % |
| mean of the period so far | 11.3 % | 11.5 % | 11.8 % | 12.1 % | 12.7 % | 14.2 % |
| the same × (20 − outdoor temperature of the gap) ÷ (20 − that of the days used) | 20.5 % | 19.5 % | 18.2 % | 17.0 % | 14.5 % | 12.3 % |

Where real days follow the gap, over all seasons, the mean of the day before and the day after misses by 4.2, 4.8, 5.0 and 5.2 % for one to four days, repeating by 5.6, 6.8, 7.6 and 8.2 %.

## Heat and the weather

Daily means of the outdoor temperature in Vladivostok from Open-Meteo, a weather model, against the 210 normal days of the heating season. Heat and temperature go together over the season (correlation −0.79) and not from one day to the next (0.02). The mean heat of a normal day from 23 June to 21 September 2026 is 0.97 Gcal: what the building takes without heating.

## June 2026, the hardest sheet

From 26 May to 1 June the meter reports 0 hours, no flow, and 18 to 20 °C in both pipes; on 2 June it worked 7.52 hours. Either the supply was off, or the meter was not yet in the pipe. It follows the gap of E-07. Whether 184.48 hours call for a correction depends on which it was, and the journal does not say.

## The rules behind the form

The methodology is order 99/пр of the Ministry of Construction, 17 March 2014, issued under government decree 1034 of 18 November 2013. Read on 26 December 2026 in a [public copy](https://files.stroyinf.ru/Data2/1/4293768/4293768408.htm) in which the formulas are images. On 30 December 2026 ConsultantPlus showed no amendment of it. The decree has changed: the [copy](https://files.stroyinf.ru/Data2/1/4293776/4293776970.htm) we first used is the edition of 23.02.2019, the current one is of 25.11.2021 and sends managing companies to housing law in point 111. What follows from that is in [the research](../research/metering-rules.md).

- Point 22: mass is volume times density at the measured temperature.
- Point 56 lists the abnormal situations; point 59 sums their hours.
- Point 61: the correction for abnormal hours. The form quotes it.
- Point 62: above 15 days of certain failures in a period, consumption is calculated by section 8 instead of measured.
- Points 69 and 71: what replaces readings when a meter is out of order or readings are late.

## Two more buildings

Two journals of the same keeper, given to us on 30 December 2026. Name, telephone and contract number were removed before they came into the repository. `journal_check.py` knows the sample's columns only: on the first file its messages about dates, copied days and rounded carries are right and the others are not, the second it skips. The figures here were computed on 30 December 2026 and again from the cleaned files on 2 January 2027.

**The first: a ТВ-7** (`sources/journal_tv7_example.xlsx`), 15 sheets, 30 September 2025 to 23 October 2026. The sample's form, with other columns in the pasted archive (V to AF): date, hours worked, hours without counting, V1, V2, M1, M2, t1, t2, their difference, heat. No status codes. It is a copy pasted into a journal, not an untouched export.

**The second: a meter read by hand** (`sources/journal_by_hand_example.xlsx`), 13 sheets, 23 September 2025 to 23 October 2026. [Another supplier's form](#the-second-suppliers-form-cell-by-cell): running totals for each day in MWh and Gcal, m³, temperatures, hours. No return volume, no masses.

| No. | Finding | Where | Size |
| --- | --- | --- | --- |
| E-11 | A journal holds nine days of the next period, 27 September to 5 October 2026, in place of 24 August to 1 September. The same rows stand in the next journal. | first file, `09.26` rows 15 to 23, and `10.26` rows 15 to 23 | 13.25 Gcal reported twice; 24 August to 1 September and 24 to 26 September are nowhere |
| E-12 | The next sheet opens with other totals than the one before closed with. | first file, `10.26` row 9 against `09.26` row 10 | +0.26 Gcal, +364.6 and +445.1 t, +10 h, and the volumes 3 714.4 and 3 793.8 m³ lower |
| E-13 | The number of the device changes, and the totals go on. | first file, B3: 14015691 in `10.25 2` and `11.25`, 20-120438 from `12.25` on | replaced, or a slip: not known |
| E-14 | Copied last days, unmarked, as in E-01. | first file, 5 of 15 sheets | 6 days |
| E-15 | Days without flow count 24 hours worked. | first file, 17 to 29 June 2026, `06.26` and `07.26` | 13 days at 22 to 27 °C; `07.26` has 61.00 °C mean supply temperature with them, 70.94 °C without |
| E-16 | The days are not measured. The heat rises in equal steps from the first reading to the last. | second file, all 13 sheets; `06.26` has three different steps and days with none | October 2026: 82.73 MWh in 30 steps of 2.758 |
| E-17 | The supply temperatures repeat from month to month, in the same order. | second file, column F | 30 of 31 values of `10.26` are those of `09.26` |
| E-18 | Where the tariff changes, the heat is split by counting days. | second file, `10.26` C46 = C40 − C22 | 42.69 of 71.15 Gcal, 60 %, for 6 to 23 October. In the sample's building the same days took 76 % |
| E-19 | The hours worked rise by more than the period has: the meter was read on [other days than the sheet says](#when-the-meter-read-by-hand-was-read). | second file, column I of `10.25`, `11.25`, `03.26`, `05.26`, `06.26` | 456, 4, 94, 4 and 21 h too many |
| E-20 | The first journal spreads the heat of about 49 days over 30. | second file, `10.25`: 1 176 h since the opening reading | 134.83 Gcal; 107.86 of them, 24 of 30 steps, are reported for 30 September to 23 October. Spread over 49 days it would be 66.04 |
| E-21 | The temperatures don't fit the heat. From May 2026 on the difference is typed as 7 °C on every day, also beside 69 and 49 °C. | second file, column H; `10.26` row 40 | October 2026: heat and volume give a mean difference of 11.8 °C |
| E-22 | The title names another month. | second file, `10.26` G3 | September for October |

What they show about our rules:

- The ТВ-7 measures mass itself. On 166 of the 373 rows with flow M1 and M2 are equal to the last digit: the meter evens them out. The heat agrees with M1 × (t1 − t2) within 2.3 % on every row, so this system is closed.
- The volumes of its two pipes differ by more than 2 % on 321 of these rows and by more than 4 % on 182, the masses by more than 4 % on 50. A question above 4 %, computed from the volumes, as [the research](../research/readings-quality.md#our-checks-tried-on-real-days) proposes, would be asked every second day. The specification has to find another limit.
- Both split October at the 5th and the 6th, like the sample, and both split May at the 4th and the 5th.
- The first file's last sheet, `10.26 2`, has readings up to its last day, 23 October. An export at the right time is possible there.
- In the second file heat and volume stand still from 24 May to 2 June 2026. In the sample's building the meter reported nothing from 26 May to 1 June. Two buildings at once speak for a heat supply that was off. The second meter counted its hours all the same: 741 in June's 720.

### When the meter read by hand was read

Only the last row of a sheet holds a reading. The rows between add 24 hours a day by formula, so the last one jumps: by 480 h in `10.25`, 118 in `03.26`, 1 in `10.26`.

The counter itself is right. From 23 October 2025 to 23 October 2026 it rose by 8 763 h, and the year has 8 760. The differences of the single months cancel out, and each running sum lies within 4 hours of whole days. So somebody read the meter at about the same time of day, on the day of the sheet or up to two days beside it:

| Sheet | Last day on the sheet | Hours counted | Hours of the period | Difference | Running sum | Read, by the hours |
| --- | --- | --- | --- | --- | --- | --- |
| `10.25` | 23.10.2025 | 1 176 | 720 | +456 | starts here | the opening reading about 4 September, not the 23rd |
| `11.25` | 23.11.2025 | 748 | 744 | +4 | +4 | that day |
| `12.25` | 23.12.2025 | 718 | 720 | −2 | +2 | that day |
| `01.26` | 23.01.2026 | 695 | 744 | −49 | −47 | 21 January |
| `02.26` | 23.02.2026 | 744 | 744 | 0 | −47 | unknown: the hours are a formula |
| `03.26` | 23.03.2026 | 766 | 672 | +94 | +47 | 25 March |
| `04.26` | 23.04.2026 | 720 | 744 | −24 | +23 | 24 April |
| `05.26` | 23.05.2026 | 724 | 720 | +4 | +27 | 24 May |
| `06.26` | 22.06.2026 | 741 | 720 | +21 | +48 | 24 June |
| `07.26` | 22.07.2026 | 698 | 720 | −22 | +26 | 23 July |
| `08.26` | 23.08.2026 | 768 | 768 | 0 | +26 | unknown: the hours are a formula |
| `09.26` | 23.09.2026 | 744 | 744 | 0 | +26 | unknown: typed, and exactly the hours of the period |
| `10.26` | 23.10.2026 | 697 | 720 | −23 | +3 | that day |

- The days are counted from 23 October 2025 and suppose that the meter never stood still. If it was read on another day then, all days move with it. Nobody has confirmed them.
- October 2025 is 19 whole days too long, to the hour. Its volume says the same: 378.7 m³ a day over 30 days, 231.8 over 49, where the other months lie between 134 and 255.
- No hours were lost either. Too few hours in five months come from the same shifted days.

### The second supplier's form, cell by cell

Sheet `10.26` of `sources/journal_by_hand_example.xlsx`, columns A to H on one upright A4 page, the same cells on all 13 sheets. The text is the supplier's, misspelt words too.

| Cells | Content | To know |
| --- | --- | --- |
| G3, H3 | `октябрь`; `2026 г.` | typed (E-22) |
| B4, B5 | `Абонент`, `Адрес`, each with a line beside it (D4 to E4, D5 to H5) | emptied for us |
| A7 | `Договор №` | emptied for us |
| A8 (merged to A9) | `Дата` | |
| B8, B9 | `Тепловая энергия, MWh`; `Посуточная с наростанием Qпод.` | the running total at the end of the day, 2 decimals |
| C8, C9 | `Тепловая энергия, Гкал`; the same words | B × 0.86, 2 decimals; typed in row 10 |
| D8, D9 | `Объем теплоносителя`; `м.куб/ч` | the heading says volume, the unit and the values are a flow rate; 1 decimal |
| E8, E9 | `Расход теплоносителя  V1`; `м.куб` | the heading says flow, the values are the running total of supply volume; 1 decimal |
| F8 (merged to H8), F9, G9, H9 | `Температура 0С`; `T под.`, `T обр.`, `ΔT` | shown without decimals |
| I8 (merged to I9) | `Время наработки, часов` | the running total of hours. At 94 % our Excel puts this column on a page of its own; whether the supplier gets it is not known |
| row 10 | the opening reading, dated with the last day of the period before | looks like a day |
| rows 11 to 44 | the days, room for 34 | 28 to 32 are used |
| F45, G45, H45 | `T под.ср.`, `T обр.ср.`, `ΔTср.` | |
| A46; B46, C46, E46, I46 | `Итого`; closing minus opening reading | |
| D46, F46, G46, H46 | means of rows 10 to 41 | they count the opening row and hidden rows, and leave out row 42, which `08.26` uses |
| A48 to E48; F48 | `49.64 *0,86= 42.69 Гкал`; `м.куб` | the factor is printed; no number belongs to `м.куб` |
| A51, F51 | the company and the supplier, each with a line for a signature (D51, G51) | no date, no words of acceptance |
| J to O | the keeper's sums, outside the form | no print area is set, so Excel prints them on further pages |

- **It has no place for** the mark of a day, a settlement, the supplier's figure, a correction for lost hours, lost hours, return volume, masses, or the model and number of the meter. What goes where is D-62.
- When a month is split, the rows of the other part are hidden, and the day before the part stands as its opening row. In `10.26` that is 5 October in row 22; row 46 then counts from there, by a formula changed by hand. The sheet keeps only the part that was printed last.
- Apart from the last rows nothing in D, F, G and H looks read. At a mean flow rate of 10.62 m³/h October 2026 would have 7 648 m³, and the total rose by 6 153.7.

**How much the factor matters.** The 13 sheets have 1 631.18 MWh: 1 402.81 Gcal with × 0.86, 1 402.56 with ÷ 1.163. The running total is 1.36 Gcal apart by now: 7 547.85 and 7 546.49 on 23 September 2026.

## What the owner told us

On 26 December 2026, from experience and not measured:

- One monthly journal takes a person up to 10 minutes today, about 4 on average.
- The first three customers together have 30 to 300 buildings.

## What a keeper told us

On 30 December 2026, in writing, through the owner. Nobody has watched them work.

- They have 100 buildings of different age, with different meters. They have only ever used Excel.
- Most buildings are connected by Ethernet. A third party fetches the readings, and the keeper downloads them from its website, daily or hourly. It is expensive, and they would like a system of their own. In some buildings somebody reads the meter by hand.
- For missing last days they mostly drag the last day down, sometimes without settling it later. They would like to settle copied days in the next month's figures.
- Before handing a journal over they look quickly at the main figures and the dates. Journals come back for small things: a wrong date, running totals.
- October is split because heating starts and the tariff changes.
- The company hands its journals to the supplier by a set schedule: on paper all at once, by email singly and all together.
- From 26 May to 1 June 2026 the heat was probably off: a meter that doesn't work leaves no rows at all. For the 63 days of E-07 the owner says that the meter was out for repair.
- A building has to be able to move between organisations: a service company assigns buildings to different legal entities.
- Whether hot water is drawn from the heating depends on when the house was built.

## What we do not know

Three buildings, two suppliers' forms, one keeper. Nothing here shows an untouched export of another meter model, an hourly archive, a journal the supplier returned, an open system, water or electricity, or how the numbers turn into a bill.
