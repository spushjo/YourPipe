# ADR-0005: PostgreSQL, readings as revisions, and migrations per module

Status: Accepted, amended by [ADR-0007](0007-users-and-organisations.md): there is no customer any more, read "organisation"

Date: 2026-12-26

## Context

D-10 proposes PostgreSQL. Readings must hold water and electricity later (D-13), keep every value ever received (S-12), and survive three years of history in one import (S-09). Migrations run while the previous version serves (S-11), and two sessions add them in the same night (S-07).

## Decision

**One PostgreSQL 18 database, one schema per module.** SQL is written by hand and run with `pgx`. Version 19 has been out for 40 days; we take it after its second minor release.

**Readings.** One row per metering point, interval and revision, with the values in one `jsonb` column under the names of the list of quantities. A value that differs from the known one is a new revision; nothing is overwritten. Each row names its import and its line.

**Numbers.** Values are exact decimals everywhere: `numeric` or numbers in `jsonb` in the database, `decimal.Decimal` in Go, strings in the API. Binary fractions add up differently depending on the order: the heat of the sample's 34 days is 100.80000000000003 from top to bottom, 100.80000000000001 from bottom to top, and 100.80 in truth. [Numbers](../spec/numbers.md#units-and-rounding) settles precision and rounding.

**Files.** Uploaded archives and sent journals are stored in the database, in the module that owns them. They are in the same backup, the same transaction and under the same row security as the rows that refer to them. The largest upload is 20 MB (20 × 1024 × 1024 bytes of the file itself); a larger one is refused as `invalid`, never cut.

**Migrations.** Files `migrations/0001_<what>.sql` in the module, numbered within the module, applied in order and recorded as module and name. They only go forward.

- `server -migrate` runs them as the owner before the new version starts. The program itself can't change a table.
- A migration fits the version that is still running. Add first, use it in the same release, remove what is unused in the next one. A new column has a default or may be null. Renaming is adding, copying and removing, over two releases.
- `make upgrade-test` runs the tests of the version on `main` against the schema of the branch.
- A released file is never edited.
- A function or right that `platform` adds for all modules is given to the existing ones in the same migration. A fresh database hides it when that is forgotten, so `make upgrade-test` also runs the branch's tests on a database that `main` made and the branch upgraded.
- Tables of customer data call `platform.protect` or `platform.append_only` ([ADR-0003](0003-customer-isolation.md)). There are no references to tables of other modules.

## Alternatives, with the measurement that decided

The shape of readings, for 40 points with three years of hourly values and six quantities (1.05 million intervals):

| Shape | Size with indexes | Loading | A month of one point | New quantity |
| --- | --- | --- | --- | --- |
| One row per quantity | 1249 MB | 16.1 s | 0.9 ms | nothing |
| One column per quantity | 204 MB | 2.0 s | 0.5 ms | a migration |
| One row, values in `jsonb` | 371 MB | 4.6 s | 1.0 ms | nothing |

Columns are smaller, but water would need a migration and electricity another. Rows per quantity cost 3.4 times the space for nothing in return.

- **One sequence of migrations for all modules,** as in WTrain. With the spike's six features, all 14 pairs from different modules gave two migrations the same number, and git reported none of them.
- **An object store for files.** A second thing to back up, protect and keep in step. The sample workbook with 13 journals is 363 KB; at an assumed 200 KB per journal in both formats, 1 000 metering points make about 2.4 GB a year.
- **GORM,** as in WTrain: see [ADR-0006](0006-what-comes-from-wtrain.md).
- **SQLite,** as in WTrain: it has neither roles nor row security, on which isolation rests.

## Also measured

- 650 files of three years each, 712 000 readings, were taken in 19 s by one worker and in 9 to 17 s by three.
- The tests of the spike's first version passed on the schema after six more migrations. As a control, one renamed column made six of them fail.

## What would make us think again

- More than 100 million readings, which is some 11 000 meters with hourly archives for a year and about 35 GB: split the table by year. The number is an estimate from the size above.
- Files above 50 GB, or a customer whose files are larger than 20 MB: an object store, behind the module that owns them.
