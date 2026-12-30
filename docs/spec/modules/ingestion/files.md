# Files

Summary: formats beside CSV, how a file finds its profile and its meter when there are several, and reading a file again. What a keeper meets every month is in [Reading the file](../../month.md#reading-the-file).
Read this when: you write `new-meter` or `many-buildings`.

What happens to a value that is taken is in [Readings](../../numbers.md#which-value-counts). A rule without a source is my own choice.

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

5. The lines are read, the days found ([below](../../month.md#reading-the-file)), `metering.check` says which of them would be refused or lie outside, the file as a whole is [judged](../../month.md#reading-the-file), and `metering.accept` takes the good ones for the point of that meter.
6. The import is `accepted` with its result, or `waiting` with a reason.

A device that was moved has meters at two points. Its file, which may hold the days of both places, goes to the place where it is now; the days before are counted as outside. Whoever still lacks days of the old place types them there. This keeps one import to one point, and the case is rare.

**A waiting import is taken up by itself** when a meter with its serial number is added, corrected or replaced; when its metering point or building is restored; and when units of the organisation are unlocked (`accounts.units_changed.v1`). After a new profile a person presses "read again", because a profile serves everybody and background work never crosses organisations. When the organisation is closed (`accounts.organisation_closed.v1`), its waiting imports are dropped.

## Reading an import again

A keeper can do it with any import that is waiting or accepted. The platform does it by itself when the [serial number of a meter is corrected](../metering/meters.md#correcting-what-was-typed) under which the file was accepted. Use it after a new profile, or after correcting an opening day. The moment of upload stays the first one, so old values never win over newer files.

- The new reading replaces everything the import said before ([rule](../../numbers.md#which-value-counts)): other values take the place of the old ones, and a day for which it now gives no value, because the corrected profile or order of the date finds no row for it or refuses the row, is taken away again. A day that is now outside, because the meter was replaced or moved since, stays as it is. Going back to an earlier profile's values works the same way.
- **If an accepted import can't be read any more,** because its profile was withdrawn or its building archived, it stays `accepted` with the result it had, and the page adds why the last attempt failed (`reason_code`). What it brought stays. After a corrected serial number nothing is left of it, so there the import waits like a new one.
