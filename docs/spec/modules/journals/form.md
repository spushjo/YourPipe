# The printed form

Summary: the sample's form cell by cell, how estimates and corrections are marked, and the second sheet, with all its Russian texts.
Read this when: you change anything that is printed.

`journals` computes no figure: every number comes from a [statement](../periods/data.md#the-statement). A rule without a source is my own choice.

## What stands in each cell

The sample's form is sheet `10.26 2` of the workbook, cells B1 to U56, without the pasted archive beside it. Labels, fonts, borders, widths and merged cells stay exactly as the supplier knows them, the misspelt words too (`Индификатор`, `Вес ипульса`, `Нижнии`), until a supplier's own original shows better.

| Cells | Content | The sample has |
| --- | --- | --- |
| B1 | `Управляющая организация {organisation}` | the same |
| K1, L1, M1 | `{month_name}`; `{year} г.`; `Договор  № {contract_number}` | the same |
| B2 (new, merged to U2) | `{correction_line}` | nothing |
| B3 | `Адрес: {address} Телефон: {phone}  Ответственное лицо: {responsible_person}  Тепловычислитель: {meter.model}   №{meter.serial_number}  Индификатор: {identifier}`. An empty identifier prints 22 underscores, as in the sample | the same |
| B6 to T6 | device settings | 0 in most |
| B9, B10 | day of the opening readings (the day before the first day); last day | the same |
| D9 to E11 | volumes V1, V2: opening, closing, for the period | nothing, and 0 in row 11 |
| F9 to G11 | masses М1, М2 | the volumes (E-06) |
| P9 to P11 | heat: opening, closing, for the period without any correction | the same |
| S9 to S11 | hours worked | the same |
| U11 | hours lost in the period | nothing |
| B15 to B48 | the days, as real dates | text and dates mixed |
| E, F | hours worked, hours lost | F is always 0 |
| G | the [mark](#marks) | 0 |
| I, J, K, L | V1, V2, М1, М2 | volumes in K and L |
| M | V1 − V2 | the same |
| N, O, P | t1, t2, dt | the same |
| T | heat | the same |
| B49; E, F, I to L, T of row 49 | `ИТОГО:`; sums | I and J are 0 |
| M49 to P49 | means | means that count empty rows |
| B51 (new, merged to M51) | `{notes_line}` | nothing |
| C52, F53, K53, C55, G56, K56 | the signature lines | the same |
| R52, R55, T55 | the quotation of point 61, the formula in its text box, and the correction in Gcal; 0 if there is none | the same, always 0 |
| R57, T57 (new) | `Рассчитано поставщиком, Гкал` and the figure; both empty without one | nothing |
| R58, T58 (new) | `Тепло за период всего, Гкал` and `{period_heat}` | nothing |

- **Left empty**, where the sample prints 0: Ти, ДС, V3, М3, t3, Qг, and the boxes for them. Nobody measured them, and a 0 would say that somebody did. Qот stays empty in rows 9 to 11, as the whole heat stands in Q.
- Numbers in the day rows, totals and readings have 2 decimals; the sample's closing readings have 1 or 2.
- Values are written as numbers, not as formulas: the file is the document that was signed, and it shows what the statement says.
- A period has at most 34 days ([rule](../periods/dates.md#moving-an-end-and-splitting)), as many as the form has rows. Unused rows stay empty.
- The file is called `Журнал <address> <year>-<month> (<first day>–<last day>) <serial number>`, such as `Журнал ул. Барбюса 18 2026-10 (06.10–23.10) 19503113.pdf`, a corrected journal with ` исправленный <number>` before the ending. The days tell the parts of a month apart. Characters that file systems refuse become `_`, and an address is cut after 100 characters.

**The tests** compare every cell of B1 to U58 and every line of `Пояснения`:

| Expected file in `tools/reference/expected/` | The journal |
| --- | --- |
| `form_october.json`, `form_october_corrected.json`, `form_november.json` | October 2026 as first sent on 24 October, corrected on 24 November, and the November after it |
| `form_october_shortened.json` | October corrected because the meter ended on 20 October |
| `form_june.json` | June 2026 with `meter_failed`, a moved end, and the opening readings: the first journal of the meter |
| `form_june_corrected.json` | June first sent with `heat_off`; then all causes changed, and 2 June typed by hand |
| `form_supplier_heat.json`, `form_failed_16_days.json` | October with 16 days missing, and with 16 days of a failed meter |

They hold numbers, dates, marks, B2, B51, R57 and the lines. The other texts are those of this table, with contract data that the test makes up. The chain begins with the opening readings of 25 May 2026 and gets its readings from `history.csv` there, so October's masses have added up since June. How a test sets this up is in [The sample as a customer](../../development/test-cases.md#the-sample-as-a-customer). Fonts, borders, number formats, widths, heights and merged cells are compared with the sample; the differences allowed are those of this table. Then the file is converted, and the form must be one page.

## Marks

D-02, D-18, D-31. Column G, headed НС, says what is special about a day. A row with an estimate is also set in italics on light grey, so that it is recognisable in a black and white copy (principle 1).

| Day | Printed |
| --- | --- |
| estimated | `расчёт` |
| typed by hand | `вручную` |
| missing, not estimated | `нет данных`, and no values: the cells are empty, not 0 |
| more than 1 hour lost, heat was off | `отключено` |
| more than 1 hour lost, meter failed | `отказ` |
| typed and with a cause | both, with a comma; the cell shrinks to fit |

The sample's column is always 0, although the archive has status codes on 34 days. The codes themselves are not printed: they are the meter's language, and the platform shows them.

## The second sheet

`Пояснения`, printed only if there is something to explain; then B51 of the form says `Есть пояснения, см. лист 2`. One line for each fact, in this order. Days that follow each other and are alike share a line in the rows for missing days and causes. Numbers have a decimal comma, 2 decimals and a no-break space between thousands.

| When | Text |
| --- | --- |
| a corrected journal | `Исправленный журнал № 1. Заменяет журнал, переданный 24.10.2026.` and then [what changed](#what-changed) |
| estimated days | `22.10.2026: показаний нет. Повторены показания за 20.10.2026.` |
| typed days | `22.10.2026: значения введены вручную. Причина: <reason>.` |
| missing days | `08.10–23.10.2026: показаний нет, значения не рассчитаны.` |
| causes | `26.05–02.06.2026: потеряно 184,48 ч. Причина: тепло было отключено.`, or `… Причина: отказ прибора.` |
| a correction | `Корректировка по п. 61: 23,30 Гкал ÷ 487,52 ч × 184,48 ч = 8,82 Гкал.` |
| the supplier's heat | `Тепло за период рассчитано поставщиком: 31,50 Гкал. Документ: <document>.` |
| estimated, missing or idle days, if at least one day counts | `Средние температуры — по 16 дням с показаниями, в которые прибор работал.` (`21 дню`) |
| a moved end; a split | `Конец периода перенесён с 23.06.2026 на 22.06.2026. Причина: <reason>.` on the period that was moved; `Месяц разделён с 06.10.2026. Причина: <reason>.` on both parts. A part in the middle has two such lines |
| the first period of a meter, also after a replacement or reset | `Показания на начало 25.05.2026: <where they were read>. Масса считается с 0 от этой даты.` |

### What changed

Compared with the last journal of the period that was sent, one line for each day and each sum that differs in a printed number. First the last day of the period, then date by date the values of a day and after them its cause, then the sums:

- `Последний день периода: 23.10.2026 → 20.10.2026.` if the meter ended earlier. The days that left the period have no line of their own;
- `22.10.2026 (расчёт → показания): Q 2,88 → 2,78 Гкал; V1 296,00 → 271,90 м³; …` with the form's own names Q, V1, V2, М1, М2, t1, t2, Тш, Тн. The words in brackets stand there if the day was something else before (`показания`, `вручную`, `расчёт`, `нет данных`); if only that changed, `значения те же` follows. A missing number is `–`;
- `26.05.2026: причина потери часов: тепло было отключено → отказ прибора.`, with `нет` for none;
- `На начало: …`, `На конец: …`, `За период: …` in the same form, then `Корректировка по п. 61: 0,00 → 8,82 Гкал.`, `Рассчитано поставщиком: – → 31,50 Гкал.` and `Тепло за период всего: 48,19 → 48,09 Гкал.`;
- `Показания за период не изменились.` if nothing did, as after a journal that was returned for its contract data.

V1 − V2, dt and the means follow from these and are not listed.

`{correction_line}` in B2 is `Исправленный журнал № 1 от 24.11.2026. Заменяет журнал, переданный 24.10.2026.` or empty. Its first date is the day the journal was asked for, in the organisation's time zone.
