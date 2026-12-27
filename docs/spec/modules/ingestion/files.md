# Files

Summary: from an uploaded file to accepted readings: formats, how a file finds its profile and its meter, lines that can't be read, dates in either order, and every state and reason of an import.
Read this when: you read a file, change a step of an import, or want to know why one waits.

What happens to a value that is taken is in [Readings](../metering/readings.md#which-value-counts). A rule without a source is my own choice.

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

**The XLS reader** is chosen by the feature that builds it. It has to be written in Go, with a licence that allows closed use, and give stored values. I tried two on 26 December 2026 with a file made from the sample: `pbnjay/grate` (of October 2023) returns 0 for 2.88, 294.6 and 75.45, without an error; `extrame/xls` 0.10.0 returns the displayed text, 2.9 for 2.876. Neither may be used. The documentation of `b0r1ssh/go-xls` 1.3.0 promises stored values; I have not run it. The test: the sample's 34 days, a cell with 2.876 shown with one decimal, a date in American format, a damaged file and one with a password. The version goes into the table of [Pinned versions](../../development/repository.md#pinned-versions).

## How a file finds its profile and its meter

The consumer `ingestion.import` does this for one import after another. It ends in one step: everything taken, or nothing.

1. The reader opens the file. If it can't: `ingestion.unreadable`.
2. Every **published** profile for this format is tried; a model has at most one published version of each of its profiles ([versions](device-profiles.md#versions-of-a-profile)). A profile **fits** if it finds all its column titles in the header row and a serial number.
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
5. Every day that is left lies outside the [days of the device](../metering/meters.md#replacing-or-resetting-a-meter): `ingestion.days_outside`, with both ranges. The usual reason is a wrong opening day.

In each case nothing is taken and the import waits. Otherwise the good lines are taken, the import is `accepted`, and its result lists each refused line with number, code and the text of the row. Its day has no reading, so `periods` will estimate it, and the keeper can type it.

| Code of a line | When |
| --- | --- |
| `bad_day` | the day doesn't fit the pattern |
| `bad_number` | a value of the profile is no number, or longer than [allowed](../../system/data.md#units-precision-and-rounding); with the column's title |
| `no_value` | a value of the profile is missing; with the column's title |
| `same_day_twice` | two or more lines have the same day and different values: all of them are refused. If they are equal, the first is taken and the others are passed over |
| the checks with the severity "refuse" | `metering` judged it ([checks](../metering/readings.md#checks-on-readings)) |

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

The **result** counts days that are new, changed, the same, older than what counts (an earlier upload), offered against a typed value, outside the meter and to be checked, and refused lines, and has the first and last day and every status code that the profile doesn't know, with its days ([shape](../../system/storage.md#shapes-of-the-jsonb-fields)). Whether a closed period changed by it is not in the result, because `periods` finds that out afterwards: the page asks for the periods of the point and shows those between the two days that differ from what was closed.

`ingestion.failed` is a fault of ours after eight attempts; the text says so and asks to try later. Every other reason names what the person can do ([texts](api.md#what-an-error-says)).

## Reading an import again

A keeper can do it with any import that is waiting or accepted. The platform does it by itself when the [serial number of a meter is corrected](../metering/meters.md#correcting-what-was-typed) under which the file was accepted. Use it after a new profile, or after correcting an opening day. The moment of upload stays the first one, so old values never win over newer files.

- The new reading replaces everything the import said before ([rule](../metering/readings.md#which-value-counts)): other values take the place of the old ones, and a day for which it now gives no value, because the corrected profile or order of the date finds no row for it or refuses the row, is taken away again. A day that is now outside, because the meter was replaced or moved since, stays as it is. Going back to an earlier profile's values works the same way.
- **If an accepted import can't be read any more,** because its profile was withdrawn or its building archived, it stays `accepted` with the result it had, and the page adds why the last attempt failed (`reason_code`). What it brought stays. After a corrected serial number nothing is left of it, so there the import waits like a new one.
