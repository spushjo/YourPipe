# Device profiles

Summary: what a device profile describes, the complete one of the Эльф-03, how a platform administrator makes and tries one, its versions, and what a polling driver will deliver later.
Read this when: you change what a profile can say, add a meter model, or work on the pages where profiles are made.

A rule without a source is my own choice.

## What a device profile describes

A profile is data (ADR-0004). It describes a table with one row per day and says which column is what. It has no expressions: where something has to be cut out of a text, it names the text before and after.

| Field | Meaning | Values |
| --- | --- | --- |
| `formats` | readers it applies to | some of `csv`, `xlsx`, `xls` |
| `separators` | CSV only: tried in this order until the header is found | some of `,` `;` and tab |
| `sheet` | workbooks only | number from 1, or a name |
| `serial_number` | where the device's number is | `row` and `column` from 1, or `file_name: true`; and `after`, `before`: the texts around it. An empty `before` means up to the end |
| `header_row` | the row with the column titles, from 1 | 1 to 50 |
| `day` | the column of the date | `title`; `patterns`, a list; `day_shift`, 0 or −1 ([what a day is](../../system/data.md#what-a-day-is)) |
| `columns[]` | one for each quantity | `title`; `quantity` from the [list](../../system/data.md#quantities); `unit` |
| `status` | the column with status codes | `title`; `separator`; `codes[]`, each with `code`, `text` in Russian and `normal`. Empty pieces and codes marked `normal` are not stored; the others are, also unknown ones |
| `decimal_signs` | how decimals are written in texts | `.`, `,` or both. A number with both signs in it is invalid. Spaces inside a number are ignored |
| `no_value` | texts that mean "nothing" | such as `-` |
| `skip_rows` | rows to pass over silently | beginnings of the first cell, such as `Итого` |

- **Columns are found by their title**, without regard to case and to spaces around it. More columns than the profile names do no harm. If a title appears twice, the first counts.
- **Units** and what they become: Gcal; GJ (÷ 4.1868); MWh (÷ 1.163); m³; l (÷ 1000); °C; h; min (÷ 60); kWh. A result is rounded to 6 decimals.
- **Patterns** of dates are made of `D`, `DD`, `M`, `MM`, `YYYY`, `YY`, `H`, `HH`, `mm`, `ss` and separators.
- A profile for **heat** must have the seven values that the form and the rules need: `heat`, `supply_volume`, `return_volume`, `supply_temperature`, `return_temperature`, `hours_worked` and the day. Volumes, heat and hours may be running totals instead (`…_total`). Without one of them it can't be published: `ingestion.profile_incomplete` with the name. A model that doesn't report hours can't be used in the first version, because nobody could tell a day without heat from a day without a meter.
- One file is the archive of one device. A file with several devices, or with one row per hour, can't be described and waits.
- What is beyond this is a reader or a driver, and needs a developer: another kind of file, quantities spread over several sheets, one column per day.

## The profile of the Эльф-03

Ships with the program as version 1 of "Посуточный архив", published (D-21). It is written after the sample file and the archive pasted into the journal.

```json
{
  "formats": ["csv", "xlsx", "xls"],
  "separators": [",", ";", "\t"],
  "sheet": 1,
  "serial_number": {"row": 1, "column": 1, "after": "Эльф (", "before": ")"},
  "header_row": 2,
  "day": {"title": "Дата", "patterns": ["M/D/YYYY H:mm", "M/D/YYYY", "D/M/YYYY H:mm", "D/M/YYYY", "DD.MM.YYYY H:mm:ss", "DD.MM.YYYY H:mm", "DD.MM.YYYY"], "day_shift": 0},
  "columns": [
    {"title": "Наработка", "quantity": "hours_worked", "unit": "h"},
    {"title": "Q1_под", "quantity": "heat", "unit": "Gcal"},
    {"title": "V1_под", "quantity": "supply_volume", "unit": "m3"},
    {"title": "V1_обр", "quantity": "return_volume", "unit": "m3"},
    {"title": "T1_под", "quantity": "supply_temperature", "unit": "C"},
    {"title": "T1_обр", "quantity": "return_temperature", "unit": "C"}
  ],
  "status": {"title": "Причина ненаработки", "separator": ";", "codes": [
    {"code": "Ok", "text": "Работал нормально", "normal": true},
    {"code": "Vпод_min", "text": "Расход в подаче ниже минимума", "normal": false},
    {"code": "Vобр_min", "text": "Расход в обратке ниже минимума", "normal": false},
    {"code": "Tпод_Тобр", "text": "Мала разность температур или обратка теплее подачи", "normal": false}
  ]},
  "decimal_signs": [".", ","],
  "no_value": ["", "-"],
  "skip_rows": ["Итого", "Среднее"]
}
```

The columns `Причина ненаработки_2`, `Наработка_2` and `Vc` are not read: nobody knows what they measure (Q-15). They stay in the stored file. The texts of the codes are to be confirmed, as the glossary says; they are shown and decide nothing. The day-first patterns with a slash are there although the sample has none, so that a file from a computer with other settings is [recognised or asked about](files.md#dates-in-either-order) and never read with day and month exchanged.

<!-- BEGIN GENERATED: elf-import -->
Result: 34 readings, 20.10.2026 to 22.11.2026, heat 100.80 Gcal, supply 7 167.20 m³, return 7 107.00 m³, 815.88 hours. Line 3 is 20.10.2026: 2.88 Gcal, 296 and 294.6 m³, 75.45 and 65.54 °C, 24 hours.
<!-- END GENERATED -->

## The meaning of a status code

`metering` stores codes as the meter wrote them. The interface asks `ingestion` for the Russian texts of a model's codes, from its published profiles, and shows a code without a text as it is.

## Making a device profile

For platform administrators (C-23), in the interface.

1. They choose a model or add one, with the names people type for it (`also_called`). Such a name is a setting for everybody: two models can't share one (`ingestion.name_taken`). A model may have several profiles, each with a name, because one device can be read out by several programs.
2. They fill the profile beside a **sample**, a file that is stored with the profile and with no organisation. The form shows the first rows of the sample and offers its titles for the columns.
3. **Trying it** reads the sample with exactly the import's code and shows what would come out: serial number, days, values in the platform's units, status codes, refused lines, the results of the checks (`metering.check`), and which other published profiles fit the same sample. Nothing is stored as a reading.
4. **Publishing** needs a good trial of this exact definition, one that gave at least one day and no `two_profiles`: otherwise `ingestion.not_tried`. The draft keeps a hash of the definition that was tried.

## Versions of a profile

- A published version never changes. A change is a new version of the same name, as a draft that starts from the last one. When it is published, the version before is `replaced` and tried on no file any more.
- **What a new version does to earlier imports: nothing.** Their readings stay, and each names the version that read it. If the old version was wrong, the organisations concerned read their files again; the list of a version's use shows the number of imports and organisations, without names.
- The published version can be withdrawn. Files for it then wait with `ingestion.no_profile`; the version before doesn't come back by itself.
- Samples are seen by platform administrators only and deleted 30 days after upload, or by hand. They may contain a serial number and one building's consumption, so they are kept no longer than the work takes. A trial after that needs the file again.

## What a polling driver will deliver

Not built in the first version (D-11). What is fixed now, so that it can be added in one place (S-02):

- a driver fetches an archive and hands over what a person would upload: bytes, a name, the moment, and the connection it came from. From there on it is an import like any other: same table, profile, states and checks;
- the import then has no `created_by`, and the origin of a reading names the connection;
- if the protocol delivers values and no file, the driver writes them as CSV with titles, and a profile reads it;
- a driver never talks to `metering` or `periods`.
