# Journals

Summary: suppliers and contract data, what a journal template describes, the sample's form cell by cell, how estimates and corrections look on paper, making, sending, returning and correcting a journal, and old journals.
Read this when: you build in the module `journals`, change anything that is printed, add a form, or need to know whether a journal can be sent or has to be made again.

Fields are in [data-model.md](data-model.md#entities-of-journals). `journals` computes no figure: every number comes from a [statement](data-model.md#the-statement). The Russian texts of the printed form are here, those of the screens in `screens.md`. A rule without a source is my own choice.

## Suppliers and contract data

- A keeper or administrator adds a **supplier** with a name and one of the published templates. One supplier serves any number of buildings of the organisation. The first version has one template (D-12), and it is chosen already.
- A supplier that is archived can't be chosen any more and stays where it was chosen. It doesn't come back; one with the same name can be added.
- A building gets a supplier and a **due day**, the day of the month on which the supplier wants the journal. Both may be missing. Without a supplier, the template marked as standard is used; without a due day there is no [reminder](accounts.md#what-people-are-told).
- **Contract data and device settings** are the fields that the template asks for: some for the building, some for the metering point. Values are texts of up to 200 characters. When a meter is replaced, the settings of its point stay. If its newest meter was added after they were last saved, the answer says `to_check`, and the page asks to check them until they are saved again, changed or not. Serial number and model come from the meter.
- What is empty is listed on the page of the period before closing, and stops nothing (D-20): on all 13 sheets of the sample they are empty.
- A change counts for journals made afterwards. It never leads to a corrected journal by itself, because no figure changed; the same holds for the serial number and model. A keeper can [make the journal again](#making-a-journal-again).

| Field | For | On the form |
| --- | --- | --- |
| `contract_number`, `identifier`, `responsible_person`, `phone` | building | rows 1 and 3 |
| `cutoff_1`, `cutoff_2`; `lower_1` to `lower_3`; `upper_1` to `upper_3` | point | row 6: Gо1, Gо2; Gн1 to Gн3; Gв1 to Gв3 |
| `pulse_1` to `pulse_3` | point | row 6: С1 to С3 |
| `cold_water_temperature`, `clock_change`, `scheme`, `power_1`, `power_2`, `report_hour`, `sensor_type`, `heat_control` | point | row 6: tхк, ПЛ, СП, КД1, КД2, ЧР, ТС, AQ |

## What a journal template describes

A template is an Excel workbook plus a short definition. Whoever knows the supplier's form prepares it in Excel and writes placeholders into the cells; no code is needed (C-24, ADR-0004). The sample's form ships with the program: the first migration of `journals` inserts it as version 1, published and standard, from a workbook in the module's folder.

| Part of the definition | Meaning | The sample's form |
| --- | --- | --- |
| `sheet` | the sheet that is the form | `Журнал` |
| `first_day_row`, `day_rows` | the first row of the days and how many rows are prepared | 15, 34 |
| `notes_sheet` | the sheet for the [explanations](#the-second-sheet), may be missing | `Пояснения` |
| `fields[]` | contract data and settings it asks for: `name`, `label` in Russian, `for` (`building`, `point`), `needed` (warn when empty) | the table above; `needed` for `contract_number`, `identifier`, `responsible_person` |
| `marks` | the word printed for each [mark](#marks) | below |
| `standard` | used when a building has no supplier | yes |

**Placeholders** are names in braces. They stand in the cells of the workbook:

- `{organisation}`, `{address}`, `{month_name}` (октябрь), `{year}`, `{meter.model}`, `{meter.serial_number}`, `{correction_line}`, `{notes_line}`, and every name in `fields`;
- `{opening.…}`, `{closing.…}`, `{totals.…}`, `{means.…}` with the names of the statement; `{opening.day}`, `{closing.day}`; `{correction.heat}`; `{supplier_heat.heat}`; `{period_heat}`;
- in the first day row only: `{day.…}` with the names of a day in the statement, `{day.date}` and `{day.mark}`. This row is repeated for each day.

A cell that holds nothing but one placeholder for a number or a date gets a number or a date, shown in the cell's own format. Inside a longer text it is written with a decimal comma and the decimals of its quantity. A value that is missing leaves the cell empty, never 0 (E-03). An unknown placeholder is refused when the draft is saved: `journals.template_field` with the cell.

### The workbook of a template

- It is made from an empty file. Deleting sheets from an old journal is not enough: the texts of the deleted sheets stay inside, and every sheet of the sample carries another table (E-09). Saving a draft refuses a workbook with more sheets than the definition names, with formulas, macros or links to other files: `journals.template_workbook`.
- Dates have the format `DD.MM.YYYY`. Excel's own short date follows the language of the machine and came out as `10/5/2026` in the PDF.
- The page is fitted to one page wide and one page high for the form, and one page wide for the explanations.
- Saved files have the organisation's name as author, and no name of a person.

### Making a new template

A platform administrator uploads the workbook, fills the definition, and **tries it** on three made-up journals that ship with the platform:

1. a first period of 34 days with readings, typed and estimated days, both causes, a correction for lost hours and a moved end;
2. the corrected journal of the same period, with other values for two days;
3. the second part of a split month, with 16 missing days and the supplier's heat.

All values are invented; nobody's data is opened (C-24). The trial runs inside the request, and its six files, an Excel file and a PDF of each, are kept until the next trial. Publishing needs a trial of exactly this workbook and definition: `journals.not_tried`. A published version never changes; the next one of the same name replaces it for journals made from then on. A withdrawn template goes on serving the suppliers that have it until they are given another; it can't be chosen any more.

**An old journal is never made again.** Its files are stored, so neither a new template nor a new program touches them (S-05).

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
- A period has at most 34 days ([rule](periods.md#moving-an-end-and-splitting)), as many as the form has rows. Unused rows stay empty.
- The file is called `Журнал <address> <year>-<month> (<first day>–<last day>) <serial number>`, such as `Журнал ул. Барбюса 18 2026-10 (06.10–23.10) 19503113.pdf`, a corrected journal with ` исправленный <number>` before the ending. The days tell the parts of a month apart. Characters that file systems refuse become `_`, and an address is cut after 100 characters.

**The tests** compare every cell of B1 to U58 and every line of `Пояснения`:

| Expected file in `tools/reference/expected/` | The journal |
| --- | --- |
| `form_october.json`, `form_october_corrected.json`, `form_november.json` | October 2026 as first sent on 24 October, corrected on 24 November, and the November after it |
| `form_october_shortened.json` | October corrected because the meter ended on 20 October |
| `form_june.json` | June 2026 with `meter_failed`, a moved end, and the opening readings: the first journal of the meter |
| `form_june_corrected.json` | June first sent with `heat_off`; then all causes changed, and 2 June typed by hand |
| `form_supplier_heat.json`, `form_failed_16_days.json` | October with 16 days missing, and with 16 days of a failed meter |

They hold numbers, dates, marks, B2, B51, R57 and the lines. The other texts are those of this table, with contract data that the test makes up. The chain begins with the opening readings of 25 May 2026 and gets its readings from `history.csv` there, so October's masses have added up since June. How a test sets this up is in [testing.md](testing.md#the-sample-as-a-customer). Fonts, borders, number formats, widths, heights and merged cells are compared with the sample; the differences allowed are those of this table. Then the file is converted, and the form must be one page.

### Marks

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

### The second sheet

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

#### What changed

Compared with the last journal of the period that was sent, one line for each day and each sum that differs in a printed number. First the last day of the period, then date by date the values of a day and after them its cause, then the sums:

- `Последний день периода: 23.10.2026 → 20.10.2026.` if the meter ended earlier. The days that left the period have no line of their own;
- `22.10.2026 (расчёт → показания): Q 2,88 → 2,78 Гкал; V1 296,00 → 271,90 м³; …` with the form's own names Q, V1, V2, М1, М2, t1, t2, Тш, Тн. The words in brackets stand there if the day was something else before (`показания`, `вручную`, `расчёт`, `нет данных`); if only that changed, `значения те же` follows. A missing number is `–`;
- `26.05.2026: причина потери часов: тепло было отключено → отказ прибора.`, with `нет` for none;
- `На начало: …`, `На конец: …`, `За период: …` in the same form, then `Корректировка по п. 61: 0,00 → 8,82 Гкал.`, `Рассчитано поставщиком: – → 31,50 Гкал.` and `Тепло за период всего: 48,19 → 48,09 Гкал.`;
- `Показания за период не изменились.` if nothing did, as after a journal that was returned for its contract data.

V1 − V2, dt and the means follow from these and are not listed.

`{correction_line}` in B2 is `Исправленный журнал № 1 от 24.11.2026. Заменяет журнал, переданный 24.10.2026.` or empty. Its first date is the day the journal was asked for, in the organisation's time zone.

## Closing a period and making its journal

One request closes the period and orders the journal. It carries the journal's id, the period and the fingerprint of the figures.

1. `journals` checks its own blockers. They concern the period before **of the same meter**; a replaced meter's last journal doesn't hold up the new one's:

| Code | Until |
| --- | --- |
| `journals.earlier_returned` | the newest journal of the period before is not `returned` |
| `journals.earlier_unsent` | if any journal of the period before was ever sent, and that mark was not taken back, its newest journal is `sent` or `accepted` and was made from the newest statement (D-25) |

   A period before whose journal was never sent stops nothing: some suppliers take several months at once.

2. It calls `periods.close` ([blockers](periods.md#closing)), and gets the statement and the meter's serial number and model.
3. It stores the journal with these two, the contract data, address and names of this moment, and the version of the template, and publishes `journals.journal_requested.v1`.
4. The consumer `journals.make` fills the workbook, has the [PDF made](../adr/0009-pdf-from-the-excel-file.md), and stores both files and the mark `ready` in one transaction; if the journal has a mark already, it does nothing. After eight failures the mark is `failed`, and the page offers to try again.

If the process dies between 2 and 3, the period is closed and has no journal. The same request finishes the work, and the page of a closed period without a journal offers it.

### Making a journal again

The same request serves a closed period. It goes through these steps in order:

1. **If the period has open corrections, it is closed again,** with all blockers and the fingerprint. The new statement is the newest.
2. **If the newest statement has no journal yet,** one is made from it. This is also the way on after a process died in between.
3. **If it has one,** the state of its newest journal decides:

| State | Then |
| --- | --- |
| being made | refused: `journals.being_made` |
| `ready`, `failed` | a new journal from the same statement, with today's contract data |
| `returned` | the same: often only the contract number was missing |
| `sent`, `accepted` | refused: `journals.nothing_new` |

An older journal of the period that was never sent is marked `replaced` in the same transaction. One that was sent stays as it is, and the new one stands beside it as a **corrected journal**. `correction_number` is the number of journals of this period that were sent before, without those whose mark `sent` was taken back. So a journal that was replaced before it was sent uses up no number, and the supplier never misses one.

## Sending, accepting, returning

People deliver the paper outside the platform and record it here (D-20).

- **Sent**, with the day: not before the period's last day and not after today. Only a journal that is `ready`. It must hold what is true now: if the period has [open corrections](periods.md#changes-after-closing), or the journal was not made from the newest statement, the answer is `journals.outdated`. One case is allowed: the day given is before the day on which the first of these corrections was found. Then the paper was out already, and a corrected journal follows.
- **Accepted**, with the day. **Returned**, with day and reason (1 to 500 characters); also after it was accepted. Nothing requires a journal to be accepted: the next period waits only for a corrected or returned one.
- A mark set by mistake can be taken back as [data-model.md](data-model.md#states) says.
- Each mark a person sets or takes back publishes `journals.journal_marked.v1`. A returned journal is a message to the others who work on it.
- The sent files can be downloaded for as long as the organisation's data exists. Next to a corrected journal the page lists the earlier ones with their marks, and what changed, in the words of the [second sheet](#what-changed).

**October 2026.** The first journal has the correction number 0 and is sent on 24 October. The November file brings two real days; the period gets two corrections. The keeper closes October again: journal 1, "Исправленный журнал № 1", beside the old one. Once it is marked as sent, November can be closed.

## Old journals

D-30, C-18. A keeper uploads journals from before the platform to a building: any file up to 20 MB, with a note such as the month. They are stored byte for byte, listed, and never read. The same file twice in a building is stored once. One uploaded by mistake can be hidden, with a reason; it is not deleted while the organisation exists (D-24). An organisation can hold at most 5 GB of them: `journals.old_journals_full`.

## Errors

Beside the blockers: `journals.journal`, `journals.supplier`, `journals.template`, `journals.old_journal` (not found); `journals.being_made`, `journals.outdated`, `journals.nothing_new`, `journals.not_ready`, `journals.mark`, `journals.not_tried`, `journals.template_published` (conflict); `journals.on_day`, `journals.field`, `journals.template_field`, `journals.template_workbook`, `journals.too_large` (invalid); `journals.old_journals_full` (limit). The two blockers are of the kind `conflict`.
