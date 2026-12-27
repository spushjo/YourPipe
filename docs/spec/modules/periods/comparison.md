# Comparison with the customer's journal

Summary: the 13 sheets of the customer beside the periods the platform would have made, and the finding that explains each difference.
Read this when: you change a rule of the calculation, or somebody asks why our figures differ from the old journal.

Every number here comes from `tools/reference/`. The findings are those of [evidence.md](../../../discovery/evidence.md).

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

Not compared: columns that the sample fills with 0 and the platform leaves empty, because nobody measured them ([list](../journals/form.md#what-stands-in-each-cell)). In all 13 sheets the daily heat, volumes and temperatures of the real days are the same in both.
