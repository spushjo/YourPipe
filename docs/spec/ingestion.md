# Ingestion

Summary: from an uploaded file to accepted readings: formats, device profiles and the complete one of the Эльф-03, how a file finds its profile and its meter, every state and reason of an import, lines that can't be read, dates in either order, how a platform administrator makes a profile, and what a polling driver will deliver.
Read this when: you build in the module `ingestion`, read a new file format, change a device profile, or want to know why an import waits.

Fields are in [data-model.md](data-model.md#entities-of-ingestion). What happens to a value that is taken is in [metering.md](metering.md#which-value-counts). A rule without a source is my own choice.

## Uploading

- A keeper drops one or many files, each up to 20 MB. The interface sends each in a request of its own, so that one bad file stops nothing. They name the organisation and nothing else: no building, no model.
- Any file is taken, also one that nobody can read yet, because it may be the sample for a new profile. Only an empty file (`ingestion.empty`) and one above 20 MB (`ingestion.too_large`) are refused. The name is kept as it was, at most 255 characters.
- **The same bytes again** in the same organisation answer with the import that exists, whatever its state, and change nothing. If that import was dropped, it is `received` once more and read.
- So the order "file A, then B, then A again" leaves B's values: A was uploaded before B and is not uploaded a second time. Whoever wants A's value back types it, with a reason.
- An organisation can upload 1 000 different files on one calendar day: `ingestion.too_many_files`.
- The request answers at once with the import in the state `received`. The page follows it and may be left.

## Formats

A **reader** turns a file into rows of cells and knows nothing about meters. Which reader is taken follows from the content, not from the name: a ZIP with `xl/workbook.xml` is XLSX, an OLE container with a stream `Workbook` is XLS, anything else is tried as CSV (D-21).

A cell is empty, a text, a number or a date. The reader gives the **stored** value, never the text that Excel displays, because a cell may show 2.9 and hold 2.876:

- **Numbers** are the shortest decimal that gives the same binary number: XLSX stores 67.07 as `67.069999999999993`, and the reader gives `67.07`.
- **Dates** are cells whose number format is a date; the reader gives day and time. A second too much, as in `22.10.2026 0:00:01`, does no harm, since only the day counts.
- A formula gives its stored result; an error such as `#DIV/0!` is a text. Hidden rows and sheets are read like others.

| Format | Read with | Notes |
| --- | --- | --- |
| CSV | the standard library | UTF-8 with or without a mark at the beginning, otherwise Windows-1251; separator as the profile says; quotes as usual |
| XLSX | excelize, with `RawCellValue` | without that option it gives the displayed text |
| XLS | a library still to be chosen | must pass the test below |

**The XLS reader** is chosen by the feature that builds it. It has to be written in Go, with a licence that allows closed use, and give stored values. I tried two on 26 December 2026 with a file made from the sample: `pbnjay/grate` (of October 2023) returns 0 for 2.88, 294.6 and 75.45, without an error; `extrame/xls` 0.10.0 returns the displayed text, 2.9 for 2.876. Neither may be used. The documentation of `b0r1ssh/go-xls` 1.3.0 promises stored values; I have not run it. The test: the sample's 34 days, a cell with 2.876 shown with one decimal, a date in American format, a damaged file and one with a password. The version goes into the table of [architecture.md](architecture.md#pinned-versions).

## What a device profile describes

A profile is data (ADR-0004). It describes a table with one row per day and says which column is what. It has no expressions: where something has to be cut out of a text, it names the text before and after.

| Field | Meaning | Values |
| --- | --- | --- |
| `formats` | readers it applies to | some of `csv`, `xlsx`, `xls` |
| `separators` | CSV only: tried in this order until the header is found | some of `,` `;` and tab |
| `sheet` | workbooks only | number from 1, or a name |
| `serial_number` | where the device's number is | `row` and `column` from 1, or `file_name: true`; and `after`, `before`: the texts around it. An empty `before` means up to the end |
| `header_row` | the row with the column titles, from 1 | 1 to 50 |
| `day` | the column of the date | `title`; `patterns`, a list; `day_shift`, 0 or −1 ([what a day is](data-model.md#what-a-day-is)) |
| `columns[]` | one for each quantity | `title`; `quantity` from the [list](data-model.md#quantities); `unit` |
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

### The profile of the Эльф-03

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

The columns `Причина ненаработки_2`, `Наработка_2` and `Vc` are not read: nobody knows what they measure (Q-15). They stay in the stored file. The texts of the codes are to be confirmed, as the glossary says; they are shown and decide nothing. The day-first patterns with a slash are there although the sample has none, so that a file from a computer with other settings is [recognised or asked about](#dates-in-either-order) and never read with day and month exchanged.

<!-- BEGIN GENERATED: elf-import -->
Result: 34 readings, 20.10.2026 to 22.11.2026, heat 100.80 Gcal, supply 7 167.20 m³, return 7 107.00 m³, 815.88 hours. Line 3 is 20.10.2026: 2.88 Gcal, 296 and 294.6 m³, 75.45 and 65.54 °C, 24 hours.
<!-- END GENERATED -->

## How a file finds its profile and its meter

The consumer `ingestion.import` does this for one import after another. It ends in one step: everything taken, or nothing.

1. The reader opens the file. If it can't: `ingestion.unreadable`.
2. Every **published** profile for this format is tried; a model has at most one published version of each of its profiles ([versions](#versions-of-a-profile)). A profile **fits** if it finds all its column titles in the header row and a serial number.
3. For each serial number found, `metering.find_meter` is asked for the meters of this organisation. **One of them is meant:** the one in use; if none is, the one whose last day is the latest; if there is none with a last day, an archived one.
4. The profile whose model is the model of that meter is taken. Models are compared without regard to case, spaces and hyphens, and with every name in `also_called`.

| Found | Result |
| --- | --- |
| no profile fits | waits: `ingestion.no_profile` |
| a profile fits, no meter has the number | waits: `ingestion.unknown_meter`, with number and model. The page offers to add the meter with both filled in |
| a profile fits, the meter has another model | waits: `ingestion.other_model`, with both names. The page offers to correct the model of the meter |
| several profiles of the right model fit | if they give the same days and values, the one published last is taken; if not, it waits: `ingestion.two_profiles`, and a platform administrator has to make them distinct |
| `accounts.check_write` refuses for the building or the point | waits, with its code: `accounts.building_archived`, `accounts.unit_locked`. That the subscription lapsed after the upload stops nothing here |
| the metering point is archived | waits: `ingestion.point_archived` |

5. The lines are read, the days found ([below](#dates-in-either-order)), `metering.check` says which of them would be refused or lie outside, the file as a whole is [judged](#lines), and `metering.accept` takes the good ones for the point of that meter.
6. The import is `accepted` with its result, or `waiting` with a reason.

A device that was moved has meters at two points. Its file, which may hold the days of both places, goes to the place where it is now; the days before are counted as outside. Whoever still lacks days of the old place types them there. This keeps one import to one point, and the case is rare.

**A waiting import is taken up by itself** when a meter with its serial number is added, corrected or replaced; when its metering point or building is restored; and when units of the organisation are unlocked (`accounts.units_changed.v1`). After a new profile a person presses "read again", because a profile serves everybody and background work never crosses organisations. When the organisation is closed (`accounts.organisation_closed.v1`), its waiting imports are dropped.

## Lines

Rows after the header are read until the end of the file. A row that is empty, or begins with a text of `skip_rows`, is passed over. Every other row is a **line**. First the file as a whole is judged, in this order, and the first that applies ends it:

1. No line is a day under any pattern: `ingestion.no_days`.
2. The order of day and month can't be told: `ingestion.date_order` ([below](#dates-in-either-order)).
3. More than half of the days stand on several lines with different values, as in an hourly archive: `ingestion.not_daily`.
4. More than half of the lines are refused by the table below, so the profile probably doesn't fit: `ingestion.mostly_bad`.
5. Every day that is left lies outside the [days of the device](metering.md#replacing-or-resetting-a-meter): `ingestion.days_outside`, with both ranges. The usual reason is a wrong opening day.

In each case nothing is taken and the import waits. Otherwise the good lines are taken, the import is `accepted`, and its result lists each refused line with number, code and the text of the row. Its day has no reading, so `periods` will estimate it, and the keeper can type it.

| Code of a line | When |
| --- | --- |
| `bad_day` | the day doesn't fit the pattern |
| `bad_number` | a value of the profile is no number, or longer than [allowed](data-model.md#units-precision-and-rounding); with the column's title |
| `no_value` | a value of the profile is missing; with the column's title |
| `same_day_twice` | two or more lines have the same day and different values: all of them are refused. If they are equal, the first is taken and the others are passed over |
| the checks with the severity "refuse" | `metering` judged it ([checks](metering.md#checks-on-readings)) |

At most 1 000 refused lines are listed; the number is always exact.

## Dates in either order

The Эльф-03's file has `10/20/2026`, the archive in the journal `20.10.2026`, and `11/5/2026` alone could be the 5th of November or the 11th of May.

1. A pattern is a **candidate** if no other pattern fits more lines. A cell that is a real date fits every pattern and is taken as it is.
2. With one candidate, it is taken. With several, the one in which more lines are exactly one day after the line before wins. In the sample the month-first pattern fits all 34 lines, and 33 of them follow the one before; a day-first one fits only 12 lines and is no candidate.
3. If two are equal and would give different days, as with a file of one line, the import waits: `ingestion.date_order`. The page shows the first and last day in both readings, and the keeper chooses. The choice is stored with the import (`date_pattern`) and used whenever it is read again. It can be changed: the page of such an import offers the other reading.
4. Lines that don't fit the pattern taken are refused as `bad_day`, such as a remark under the table.
5. The lines need not be in order. Whether days are missing in between is not judged here.

## States of an import

| State | Means | Goes on |
| --- | --- | --- |
| `received` | stored, will be read by itself | to one of the next two, within seconds |
| `accepted` | its days are taken; `result` has the counts | a keeper may have it read again |
| `waiting` | nothing was ever taken from it; `reason_code` says why and `reason_data` with what | by itself, by "read again", or it is dropped |
| `dropped` | a keeper said it is not needed, or the organisation was closed | uploading it again takes it up |

The **result** counts days that are new, changed, the same, older than what counts (an earlier upload), offered against a typed value, outside the meter and to be checked, and refused lines, and has the first and last day and every status code that the profile doesn't know, with its days ([shape](data-model-storage.md#shapes-of-the-jsonb-fields)). Whether a closed period changed by it is not in the result, because `periods` finds that out afterwards: the page asks for the periods of the point and shows those between the two days that differ from what was closed.

`ingestion.failed` is a fault of ours after eight attempts; the text says so and asks to try later. Every other reason names what the person can do ([texts](screens-texts.md#why-a-file-waits)).

### Reading an import again

A keeper can do it with any import that is waiting or accepted. The platform does it by itself when the [serial number of a meter is corrected](metering.md#correcting-what-was-typed) under which the file was accepted. Use it after a new profile, or after correcting an opening day. The moment of upload stays the first one, so old values never win over newer files.

- The new reading replaces everything the import said before ([rule](metering.md#which-value-counts)): other values take the place of the old ones, and a day for which it now gives no value, because the corrected profile or order of the date finds no row for it or refuses the row, is taken away again. A day that is now outside, because the meter was replaced or moved since, stays as it is. Going back to an earlier profile's values works the same way.
- **If an accepted import can't be read any more,** because its profile was withdrawn or its building archived, it stays `accepted` with the result it had, and the page adds why the last attempt failed (`reason_code`). What it brought stays. After a corrected serial number nothing is left of it, so there the import waits like a new one.

## Making a device profile

For platform administrators (C-23), in the interface.

1. They choose a model or add one, with the names people type for it (`also_called`). Such a name is a setting for everybody: two models can't share one (`ingestion.name_taken`). A model may have several profiles, each with a name, because one device can be read out by several programs.
2. They fill the profile beside a **sample**, a file that is stored with the profile and with no organisation. The form shows the first rows of the sample and offers its titles for the columns.
3. **Trying it** reads the sample with exactly the import's code and shows what would come out: serial number, days, values in the platform's units, status codes, refused lines, the results of the checks (`metering.check`), and which other published profiles fit the same sample. Nothing is stored as a reading.
4. **Publishing** needs a good trial of this exact definition, one that gave at least one day and no `two_profiles`: otherwise `ingestion.not_tried`. The draft keeps a hash of the definition that was tried.

### Versions of a profile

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

## The meaning of a status code

`metering` stores codes as the meter wrote them. The interface asks `ingestion` for the Russian texts of a model's codes, from its published profiles, and shows a code without a text as it is.

## Errors

`ingestion.import`, `ingestion.profile`, `ingestion.model`, `ingestion.sample` (not found); `ingestion.too_many_files` (limit); `ingestion.empty`, `ingestion.too_large`, `ingestion.date_pattern`, `ingestion.profile_incomplete`, `ingestion.profile_field` with the field (invalid); `ingestion.not_tried`, `ingestion.published`, `ingestion.name_taken`, `ingestion.not_waiting` (conflict). The reasons of a waiting import are named above.
