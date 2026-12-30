# Journal templates

Summary: what a journal template describes, and how a platform administrator makes and tries a new one. The form itself and its workbook are in [The printed journal](../../printed-journal.md).
Read this when: you write `new-meter`.

A rule without a source is my own choice.

## What a journal template describes

A template is an Excel workbook plus a short definition. Whoever knows the supplier's form prepares it in Excel and writes placeholders into the cells; no code is needed (C-24, ADR-0004). The sample's form ships with the program: the first migration of `journals` inserts it as version 1, published and standard, from a workbook in the module's folder.

| Part of the definition | Meaning | The sample's form |
| --- | --- | --- |
| `sheet` | the sheet that is the form | `Журнал` |
| `first_day_row`, `day_rows` | the first row of the days and how many rows are prepared | 15, 34 |
| `notes_sheet` | the sheet for the [explanations](../../printed-journal.md#the-second-sheet), may be missing | `Пояснения` |
| `fields[]` | contract data and settings it asks for: `name`, `label` in Russian, `for` (`building`, `point`), `needed` (warn when empty) | the [table of contract data](making-and-sending.md#suppliers-and-contract-data); `needed` for `contract_number`, `identifier`, `responsible_person` |
| `marks` | the word printed for each mark | [these words](../../printed-journal.md#marks) |
| `standard` | used when a building has no supplier | yes |

**Placeholders** are names in braces. They stand in the cells of the workbook:

- `{organisation}`, `{address}`, `{month_name}` (октябрь), `{year}`, `{meter.model}`, `{meter.serial_number}`, `{correction_line}`, `{notes_line}`, and every name in `fields`;
- `{opening.…}`, `{closing.…}`, `{totals.…}`, `{means.…}` with the names of the statement; `{opening.day}`, `{closing.day}`; `{correction.heat}`; `{supplier_heat.heat}`; `{period_heat}`;
- in the first day row only: `{day.…}` with the names of a day in the statement, `{day.date}` and `{day.mark}`. This row is repeated for each day.

A cell that holds nothing but one placeholder for a number or a date gets a number or a date, shown in the cell's own format. Inside a longer text it is written with a decimal comma and the decimals of its quantity. A value that is missing leaves the cell empty, never 0 (E-03). An unknown placeholder is refused when the draft is saved: `journals.template_field` with the cell.

## Making a new template

A platform administrator uploads the workbook, fills the definition, and **tries it** on three made-up journals that ship with the platform:

1. a first period of 34 days with readings, typed and estimated days, both causes, a correction for lost hours and a moved end;
2. the corrected journal of the same period, with other values for two days;
3. the second part of a split month, with 16 missing days and the supplier's heat.

All values are invented; nobody's data is opened (C-24). The trial runs inside the request, and its six files, an Excel file and a PDF of each, are kept until the next trial. Publishing needs a trial of exactly this workbook and definition: `journals.not_tried`. A published version never changes; the next one of the same name replaces it for journals made from then on. A withdrawn template goes on serving the suppliers that have it until they are given another; it can't be chosen any more.

**An old journal is never made again.** Its files are stored, so neither a new template nor a new program touches them (S-05).
