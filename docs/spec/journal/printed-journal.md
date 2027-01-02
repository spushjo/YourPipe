# The printed journal

Summary: what the supplier reads: the sample's form and the second supplier's cell by cell, the words that mark a day, the second sheet, and what the Excel and PDF files must be.
Read this when: you make, change or check anything that is printed.
Status: waiting for Q-05, Q-06, Q-21, Q-24, Q-46

## Purpose

**The problem.** On the old paper copied days look like readings, cubic metres stand in the columns for tonnes, and lost hours are printed as 0 (E-01, E-06, E-05). Whoever signs it can't explain it, and the supplier can't see what to question.

**Who reads it.** The supplier's inspector, who checks the dates, the running totals and the difference between the pipes, often with a calculator, and signs. Then somebody bills by it. They never see the platform, so the paper has to explain itself. There is [no national form](../../research/metering-rules.md#what-suppliers-ask-for), so each supplier has their own. This is the sample's; [the second](#the-second-suppliers-form) stands below.

The journal must compute nothing: every figure is one that was frozen when the period was closed.

## The form

Sheet `10.26 2` of `docs/discovery/sources/journal_reports_example.xlsx`, cells B1 to U56, without the archive pasted beside it. Labels, borders, widths and merged cells stay as the supplier knows them, the misspelt words too (`Индификатор`, `Вес ипульса`, `Нижнии`). New are B2 and rows 50, 51, 57 and 58, which are empty in the sample.

| Cells | Content | The sample has |
| --- | --- | --- |
| B1 | `Управляющая организация` and the name | the same |
| K1, L1, M1 | `октябрь`; `2026 г.`; `Договор  №` and the number | the same |
| B2 (merged to U2) | on a corrected journal: `Исправленный журнал № 1 от 24.11.2026. Заменяет журнал, переданный 24.10.2026.` | nothing |
| B3 | address, telephone, responsible person, meter model and number, identifier; an empty identifier is a line of 22 underscores | the same |
| B6 to T6 | device settings from the contract data | 0 in most |
| B9, B10 | the day before the first day; the last day | the same |
| D9 to E11 | V1, V2: opening, closing, their difference | nothing, and 0 in row 11 |
| F9 to G11 | М1, М2 | the volumes (E-06) |
| P9 to P11 | heat: opening, closing, their difference | the same |
| S9 to S11; U11 | hours worked; hours lost in the period | the same; nothing |
| B15 to B48 | the days | text and dates mixed |
| E, F; G | hours worked, hours lost; the [mark](#marks) | F and G always 0 |
| I, J; K, L | V1, V2; М1, М2 | volumes in K and L |
| M; N, O, P | V1 − V2; t1, t2, dt | the same |
| T | heat | the same |
| B49 and E, F, I to L, T of row 49 | `ИТОГО:` and the sums of the days | I and J are 0 |
| M49 to P49 | [means](../numbers.md#sums-and-means) | means that count empty rows (E-03) |
| B50 and E, I to L, T of row 50 | `Перерасчёт за октябрь 2026:` and the [settlement](../numbers.md#settling-an-estimate) with its sign; for several months `Перерасчёт за прошлые периоды:` and their sum. Without one the row is empty | nothing |
| B51 (merged to M51) | `Есть пояснения, см. лист 2`, if there is a second sheet | nothing |
| C52, F53, K53, C55, G56, K56 | the lines for both signatures | the same |
| R52, T55 | the quotation of point 61 with its formula; the correction for lost hours, 0 without one | the same, always 0 |
| R57, T57 | `Рассчитано поставщиком, Гкал` and [the figure](hard-months.md#the-suppliers-figure), the sum if there are two; otherwise empty | nothing |
| R58, T58 | `Тепло за период всего, Гкал` and the [heat of the period](../numbers.md#running-totals-and-the-heat-of-the-period) | nothing |

- `FORM-01` **The paper must add up.** Rows 49 and 50 together give row 11, and row 9 plus row 11 gives row 10, in every column. [November](month.md#the-journey) shows it. T58 is T49, T50, T55 and T57 together. That is why the settlement stands under the sum and not only on the second sheet (D-41, a default until a supplier answers Q-24; the place is our choice).
- `FORM-02` **What nobody measured must stay empty**, where the sample prints 0: Ти, ДС, V3, М3, t3, Qг and their boxes, and Qот in rows 9 to 11. A 0 would say that somebody measured it. So do F and U11 for a meter read by hand; if [the keeper said that it failed](../meters/kinds-of-metering.md#hours-that-dont-fit), U11 has the hours and F stays empty.
- `FORM-03` **Volume and mass must both stand there**, each under its own unit (D-19, a default until a supplier objects, Q-06).
- `FORM-04` Empty contract data must leave an empty place and stop nothing (D-20, a default until a supplier answers).
- `FORM-05` Numbers must have 2 decimals, and days are `ДД.ММ.ГГГГ`. At most 34 days; unused rows stay empty.

## Marks

Column G, headed НС. The sample prints 0 there on all days, also where the archive has status codes (E-05). The codes are the meter's language and stay in the platform.

| Day | Printed |
| --- | --- |
| estimated | `расчёт` (D-02) |
| typed | `вручную` (D-31) |
| its share of a sum the meter counted | `распределено` ([D-43, D-47](../meters/kinds-of-metering.md#spreading-a-gap-with-running-totals)); temperatures empty |
| without readings and not estimated | `нет данных`; its cells are empty, not 0 |
| more than 1 hour lost: heat was off; the meter failed | `отключено`; `отказ` (D-18, a default until a supplier answers Q-05) |

Two marks are joined by a comma: a day of which a keeper said that the meter did not work is `вручную, отказ`. An estimated row is also in italics on light grey, so that it can be told apart on a black and white copy.

## The second sheet

`Пояснения`, only if there is something to explain. One fact a line, in this order; neighbouring days that are alike share a line. Decimal comma, 2 decimals, a no-break space between thousands.

| When | Text |
| --- | --- |
| a corrected journal | `Исправленный журнал № 1. Заменяет журнал, переданный 24.10.2026.`, then [what changed](#what-changed) |
| estimated days | `22.10–23.10.2026: показаний нет. Расчёт: среднее за 19.10, 20.10 и 21.10.2026.`, or `Расчёт: повторены 20.10 и 21.10.2026.` |
| days that were spread | `06.10–23.10.2026: посуточных показаний нет. Измеренный расход за 24.09–23.10.2026 (30 дн.) распределён поровну: Q 82,73 MWh ÷ 1,163 = 71,13 Гкал; V1 6 153,70 м³; Тш 697,00 ч.` The sum is that of all days it was spread over, also outside this period; MWh only if the meter counts in them |
| a constant in place of a sensor | `16.10.2026: прибор считал по договорному значению вместо показаний датчика (код П).` |
| a settlement | `Перерасчёт за октябрь 2026: 22.10–23.10.2026 в журнале стоял расчёт, теперь есть показания.` Then a line for Q, V1, V2, М1, М2 each, and for Тш if it differs: `Q: расчёт 5,50, показания 5,59, разница +0,09 Гкал.` Then `Тепло за период с перерасчётом: 93,04 + 0,09 = 93,13 Гкал.` Last, if such a day lost more than an hour, `22.10.2026: потеряно 14,00 ч. Причина: тепло было отключено.` |
| typed days | `22.10.2026: значения введены вручную. Причина: <reason>.` |
| days without values | `08.10–23.10.2026: показаний нет, значения не рассчитаны.` |
| causes | `26.05–02.06.2026: потеряно 184,48 ч. Причина: тепло было отключено.`, or `… отказ прибора.` |
| a correction for lost hours | `Корректировка по п. 61: 23,30 Гкал ÷ 487,52 ч × 184,48 ч = 8,82 Гкал.` |
| the supplier's figure, a line for each | `Рассчитано поставщиком за 08.10–23.10.2026, показаний нет: 40,00 Гкал. Документ: <document>.`, or `…, отказ прибора: …`. Then the line of point 61 is left out |
| not every day is in the means | `Средние температуры — по 16 дням с показаниями, в которые шла вода.` In an open system always, as `Средние температуры, взвешенные по массе, — по …` |
| a moved end; a split | `Конец периода перенесён с 23.06.2026 на 22.06.2026. Причина: <reason>.`; `Месяц разделён с 06.10.2026. Причина: <reason>.` |
| the first journal of a meter | `Показания на начало 05.10.2026: <where they were read>. Масса считается с 0 от этой даты.` The last sentence only if the tonnes opened with 0 |

### What changed

Against the last journal of the period that was sent: only what is printed otherwise, each on its own line, in this order.

- `FORM-06` `Последний день периода: 23.10.2026 → 20.10.2026.` Days that left the period have no line.
- `FORM-07` The days: `22.10.2026 (расчёт → показания): Q 2,75 → 2,78 Гкал; V1 294,83 → 271,90 м³; …`. The words in brackets only if the day's origin changed. If nothing else did, `значения те же` follows. Another cause of lost hours has a line after its day.
- `FORM-08` The sums, which are rows 9, 10 and 11 of the paper, so `За период` includes the settlement. Then the line for the earlier month, the correction for lost hours, the supplier's heat, and the heat of the period.
- `FORM-09` `Показания за период не изменились.` if there is none of these, as after a journal that was returned for its contract data.

A line names its quantities in the order Q, V1, V2, М1, М2, t1, t2, Тш, Тн. V1 − V2, dt and the means are left out, because they follow from the others (our choice).

November was sent with the line for October, and then October is corrected (made up). No day of November changes:

<!-- BEGIN GENERATED: what-changed -->
```text
На начало: Q 194,22 → 194,29 Гкал; V1 35 585,26 → 35 535,10 м³; V2 35 562,38 → 35 514,72 м³; М1 5 356,49 → 5 308,14 т; М2 5 370,13 → 5 324,22 т.
На конец: Q 287,35 → 287,33 Гкал.
За период: Q 93,13 → 93,04 Гкал; V1 6 117,27 → 6 167,43 м³; V2 6 059,77 → 6 107,43 м³; М1 5 956,74 → 6 005,09 т; М2 5 953,12 → 5 999,03 т.
Перерасчёт за прошлый период: +0,09 → 0,00 Гкал.
Тепло за период всего: 93,13 → 93,04 Гкал.
```
<!-- END GENERATED -->

## The second supplier's form

D-62: it stays as its supplier knows it. Sheet `10.26` of `docs/discovery/sources/journal_by_hand_example.xlsx`, cells A1 to I51, one upright A4 page, [cell by cell](../../discovery/evidence.md#the-second-suppliers-form-cell-by-cell). Labels, borders and widths stay, the misspelt words too.

| Cells | Content |
| --- | --- |
| G3, H3; D4, D5; A7 | month and year of the period; organisation and address; `Договор №` and the number |
| row 10 | the day before the first day, with the opening readings in B, C, E and I |
| A11 to A44 | the days |
| B, C; E; I | **running totals at the end of the day**: heat in MWh and in Gcal; supply volume; hours worked. B only if the meter counts in MWh; it is never computed from Gcal (our choice) |
| D | m³ an hour: the volume of the day ÷ its hours worked (our choice); empty for a share |
| F, G, H | t1, t2, t1 − t2 |
| row 46 | `Итого`: in B, C, E and I the last day minus row 10; in D, F, G and H [means](../numbers.md#sums-and-means) |
| A48 to E48 | `49,64 ÷ 1,163 = 42,68 Гкал`, B46 and C46 again (D-60); empty if B is. The last digit may be 1 off, because the running totals [are rounded to add up](../meters/kinds-of-metering.md#a-meter-read-by-hand) |
| A50 | `Есть пояснения, см. лист 2`, if there is a second sheet; on a corrected journal `Исправленный журнал № 1, см. лист 2` (our choice) |
| A51, F51 | organisation and supplier, each with its line for a signature |

- `FORM-17` **The row of the last day must close the journal**: its running totals have the settlement in them, and the next journal repeats them in its row 10 (D-62). A day without values has empty cells, but the last day always has the closing readings.
- `FORM-18` **Whatever the page has no place for must stand on the second sheet, and only there**: how days were calculated, the settlement, causes of lost hours, the correction, the supplier's figure. No row is marked or grey. The sheet has the lines of [the other form](#the-second-sheet), for the quantities on this page only, and two more:
  - after a settlement `Перерасчёт включён в показания на 23.11.2026 и в «Итого».`
  - with a correction or a supplier's figure, which are not in `Итого` (D-33), `Тепло за период всего: 5,97 + 40,00 = 45,97 Гкал.`
- `FORM-19` Cells hold 2 decimals and show as many as on the supplier's sheet, for temperatures none.

<!-- BEGIN GENERATED: second-form -->
|  | MWh | Gcal | V1, m³ | Hours |
| --- | --- | --- | --- | --- |
| the sample's November in this form, row 10: 23.10.2026 | empty | 194.22 | 35 585.26 | 3 602.46 |
| last day, row 41: 23.11.2026 | empty | 287.35 | 41 702.53 | 4 346.34 |
| `Итого`, row 46 | empty | 93.13 | 6 117.27 | 743.88 |
| read by hand, 6 to 23 October, row 10: 05.10.2026 | 8 809.66 | 7 576.30 | 410 911.48 | 45 487.80 |
| last day, row 28: 23.10.2026 | 8 859.30 | 7 618.98 | 414 603.70 | 45 906.00 |
| `Итого`, row 46 | 49.64 | 42.68 | 3 692.22 | 418.20 |
<!-- END GENERATED -->

## The files

- `FORM-10` **Excel and PDF of every journal** (D-12, D-20), made together from one filled workbook ([ADR-0009](../../adr/0009-pdf-from-the-excel-file.md)), so that they can't differ. The form is one A4 page, the explanations follow on their own.
- `FORM-11` Cells must hold values, not formulas: the file is what was signed. Numbers are numbers and days are dates, so that the supplier can add them up.
- `FORM-12` The workbook must be **built from an empty file**, not from an old journal. Deleted sheets leave their texts inside, and each sheet of the sample carries eight days of another table (E-09): somebody else's data would be sent along.
- `FORM-13` Dates must have the explicit format `DD.MM.YYYY`, numbers `[$-419]0.00`, because the PDF is made on a system that isn't Russian. Excel's own short date came out as `10/5/2026`, and a plain `0.00` as `2.76`, beside `2,75` on the second sheet.
- `FORM-14` No person's name may stand in the file's properties.
- `FORM-15` Name: `Журнал ул. Барбюса 18 2026-10 (06.10–23.10) 19503113.pdf`: address, month, days, meter; a corrected one ends in ` исправленный 1`.
- `FORM-16` The form must be a template with values put into it, not a page drawn in code, because there are two (D-12) and more will follow. What a template can say is in [A second form](../meters/models-and-forms.md#a-second-form).

## What a test compares

Every cell of B1 to U58, or A1 to I51 of the second supplier's form, and every line of the second sheet, with `tools/reference/expected/`:

| File | The journal |
| --- | --- |
| `form_october.json`, `form_november.json` | October as sent on 24 October, and November with the settlement |
| `form_october_corrected.json` | October corrected on 24 November, because the file has another value for the 21st (made up) |
| `form_november_corrected.json` | November corrected on 25 November, because October was |
| `form_october_shortened.json`, `form_october_last_of_meter.json` | October corrected because the meter ended on the 20th; because its last days were read and it has no next journal |
| `form_june.json`, `form_june_corrected.json` | June with a failed meter and a moved end; then with a typed day, after it was sent with the other cause |
| `form_failed_10_days.json`, `form_failed_10_days_supplier.json`, `form_failed_16_days.json` | a broken meter: by the formula; typed, with the supplier's figure; above 360 hours |
| `form_supplier_heat.json`, `form_supplier_heat_corrected.json` | 16 days not read; their readings come later |
| `form_second_model.json`, `form_hot_water.json` | [a second model](../meters/models-and-forms.md#good-when): spread days, recorded masses, a constant; hot water with weighted means |
| `form_read_by_hand.json`, `form_read_by_hand_failed.json` | the second part of a split month, read by hand; January 2026, when the keeper says that the meter failed (made up) |
| `second_form_november.json`, `second_form_october_corrected.json`, `second_form_supplier_heat.json`, `second_form_read_by_hand.json` | [the second supplier's form](#the-second-suppliers-form): a settlement, a correction, the supplier's figure, and the same split month read by hand |
| `form_october_repeated.json` | October for a supplier who wants days repeated |
| `form_november_lost_hours.json`, `form_october_lost_hours.json` | an estimated day that turns out to have lost hours, with each cause |

They hold numbers, dates, marks and lines. Texts such as the address come from the test itself. The look is compared with the sample's sheet; allowed differences are those of this document.

## Good when

- The supplier's inspector, with the paper and a calculator, gets every sum, and answers from the second sheet alone why November is more than the sum of its days.
- Somebody who has never seen the platform points at the estimated days on a black and white copy.
- The supplier who knows the old form finds every figure at its old place.

## Open questions

- What this supplier says to the settlement line, the tonnes that suddenly are tonnes, and the plain means: Q-24, Q-06, Q-21.
- What the second supplier says to ÷ 1.163, to empty temperatures, and to explanations on a second sheet: Q-46.
