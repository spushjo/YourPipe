# Comparison with the customer's journal

Summary: the 13 sheets of the customer beside the periods the platform would have made, and the finding that explains each difference.
Read this when: you change a rule of the calculation, or somebody asks why our figures differ from the old journal.
Status: settled

## Purpose

**The problem.** Our figures differ from the customer's old journal in about a quarter of the cells. Somebody will ask why, and each difference needs a reason.

Every number here comes from `tools/reference/`. The findings are those of [evidence.md](../../discovery/evidence.md).

## How it is compared

The scripts make the 13 periods of the workbook as the platform would have, with the readings there were then, and `heat_off` for every day that needs a cause, since the old journal corrects nothing. No estimate is settled here: each period is compared as its journal would have gone out. The chain starts in May, so `10.26 2` closes at 194.261; [the month](month.md#the-journey) starts from the readings typed on 5 October.

<!-- BEGIN GENERATED: periods-table -->
| Sheet | Period | Days | Estimated days | Heat, Gcal | Closing heat | Supply, t | Mean t1 | Mean t2 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `10.25` | 24.09.2025 to 29.09.2025 | 6 | none | 8.92 | 3 127.160 | 2 198.60 | 72.17 | 68.15 |
| `10.25 2` | 30.09.2025 to 23.10.2025 | 24 | 22.10 to 23.10 from 19.10, 20.10, 21.10 | 69.47 | 3 196.630 | 5 875.82 | 75.95 | 62.02 |
| `11.25` | 24.10.2025 to 23.11.2025 | 31 | 20.11 to 23.11 from 17.11, 18.11, 19.11 | 103.23 | 3 299.860 | 3 714.24 | 79.43 | 51.82 |
| `12.25` | 24.11.2025 to 23.12.2025 | 30 | 22.12 to 23.12 from 19.12, 20.12, 21.12 | 131.64 | 3 431.500 | 4 067.84 | 85.39 | 53.39 |
| `01.26` | 24.12.2025 to 23.01.2026 | 31 | 21.01 to 23.01 from 18.01, 19.01, 20.01 | 169.31 | 3 600.810 | 4 102.08 | 97.12 | 55.96 |
| `02.26` | 24.01.2026 to 23.02.2026 | 31 | 23.02 from 20.02, 21.02, 22.02 | 161.07 | 3 761.880 | 4 130.29 | 94.00 | 54.72 |
| `03.26` | 24.02.2026 to 23.03.2026 | 28 | 23.03 from 20.03, 21.03, 22.03 | 128.70 | 3 890.580 | 3 444.73 | 90.11 | 52.76 |
| `06.26` | 26.05.2026 to 22.06.2026 | 28 | none | 23.30 | 40.851 | 5 023.95 | 72.71 | 67.96 |
| `07.26` | 23.06.2026 to 22.07.2026 | 30 | 22.07 from 19.07, 20.07, 21.07 | 27.46 | 68.311 | 7 575.68 | 73.05 | 69.42 |
| `08.26` | 23.07.2026 to 23.08.2026 | 32 | 23.08 from 20.08, 21.08, 22.08 | 28.54 | 96.851 | 6 136.66 | 76.54 | 69.87 |
| `09.26` | 24.08.2026 to 23.09.2026 | 31 | 22.09 to 23.09 from 19.09, 20.09, 21.09 | 33.91 | 130.761 | 5 872.01 | 70.79 | 63.46 |
| `10.26` | 24.09.2026 to 05.10.2026 | 12 | none | 15.50 | 146.261 | 4 265.89 | 75.30 | 71.58 |
| `10.26 2` | 06.10.2026 to 23.10.2026 | 18 | 22.10 to 23.10 from 19.10, 20.10, 21.10 | 48.00 | 194.261 | 5 356.49 | 75.91 | 67.07 |
<!-- END GENERATED -->

Then every number and date that the platform prints is compared with the cell of the sheet where it would stand, rounded to 2 decimals:

<!-- BEGIN GENERATED: comparison -->
| Sheet | Cells | Same | Different | E-01 | E-03 | E-04 | E-05 | E-06 | E-08 | E-10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `10.25` | 105 | 70 | 35 |  | 4 |  | 3 | 28 |  |  |
| `10.25 2` | 321 | 234 | 87 | 24 | 4 |  | 1 | 64 | 2 |  |
| `11.25` | 405 | 288 | 117 | 44 | 4 |  | 1 | 78 | 2 |  |
| `12.25` | 393 | 291 | 102 | 26 | 4 | 1 | 1 | 76 | 2 |  |
| `01.26` | 405 | 292 | 113 | 34 | 4 |  | 4 | 78 | 2 |  |
| `02.26` | 405 | 307 | 98 | 16 | 4 | 2 | 1 | 78 | 2 |  |
| `03.26` | 369 | 279 | 90 | 17 | 4 |  | 1 | 72 | 2 |  |
| `06.26` | 369 | 297 | 72 |  | 4 |  | 10 | 58 |  | 4 |
| `07.26` | 393 | 292 | 101 | 14 | 4 |  | 10 | 76 | 3 |  |
| `08.26` | 417 | 309 | 108 | 16 |  | 1 | 11 | 80 | 4 |  |
| `09.26` | 405 | 303 | 102 | 25 | 4 |  | 1 | 78 | 4 |  |
| `10.26` | 177 | 121 | 56 | 2 | 4 |  | 8 | 40 | 4 |  |
| `10.26 2` | 249 | 173 | 76 | 24 | 4 |  | 1 | 52 | 4 |  |
| all | 4413 | 3256 | 1157 | 242 | 48 | 4 | 53 | 858 | 31 | 4 |
<!-- END GENERATED -->

A cell can have two findings. All differences are explained:

| Finding | What differs | Who is right |
| --- | --- | --- |
| E-01 | the days that the sheet copied, with the sums and closing readings they enter; means that count copied days | the platform: the mean of the last three full days, marked (D-16), and in no mean (D-34) |
| E-03 | means that count empty rows as 0 | the platform: 75.91 °C, not 42.70 |
| E-04 | dates in the wrong month | the platform |
| E-05 | lost hours shown as 0 | the platform |
| E-06 | volume in the columns for tonnes (K and L of every day, row 49, rows 9 to 11), and nothing in the boxes for volume (rows 9 to 11 and 49) | the platform (D-19). It is most of the differences, because it concerns two cells of every day |
| E-08 | rounded closing readings, up to 0.58 h by the end of a chain | the platform |
| E-10 | June's means count seven days on which nothing flowed | the platform (D-34) |

The scripts check both sides of each difference: that the sheet shows what the finding says, and that ours follows from the sheet's own real days. Ten rules broken on purpose, such as a misprinted density or running totals that start one too high, each make them fail, and the masses are compared with a density table that is not made from the formula.

Not compared: columns that the sample fills with 0 and the platform leaves empty, because nobody measured them ([list](printed-journal.md#the-form)). In all 13 sheets the daily heat, volumes and temperatures of the real days are the same in both.
