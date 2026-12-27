# periods: tables and shapes

Summary: every table of `periods` with its fields, what a statement and a correction hold, and how the fingerprint is made.
Read this when: you write a migration or a query in `periods`, read a statement, or compare two states of a period.

How to read the table is in [Data](../../system/data.md#how-to-read-the-tables), unique keys and indexes are in [Storage](../../system/storage.md).

## Tables

| Entity | Kind | Fields |
| --- | --- | --- |
| `closing_day` | organisation, fixed | `building_id`; `day smallint`, 1 to 28, or 31 for the last day of the month. The newest row counts |
| `period` | organisation | `metering_point_id`; `building_id`; `meter_id`; `first_day date`; `last_day date`; `closing_date date`: the closing day it belongs to, also if its end was moved; `month date`: the first of that day's month; `end_reason text?`, if the end was moved; `split_reason text?`, if it was split off the one before, with which it then shares the closing date; `state` (`open`, `closed`); `outdated_since timestamptz?`: its newest statement differs from what holds now; `removed_at?`: made void before it was closed |
| `lost_hours_cause` | organisation, fixed | `metering_point_id`; `day date`; `cause` (`heat_off`, `meter_failed`); `note text?`. The newest row of a day counts |
| `supplier_heat` | organisation, fixed | `period_id`; `first_day`, `last_day`: the period's days when it was entered; `heat numeric`, null to take it back; `document text`. The newest row counts, as long as the period still has these days |
| `statement` | organisation, fixed | `period_id`; `version integer`, from 1; `request_id uuid`: the journal it was closed for; `rules_version integer`; `content jsonb` ([below](#the-statement)) |
| `correction` | organisation, fixed | `period_id`; `statement_id`: the statement it contradicts; `kind` (`day`, `cause`, `supplier_heat`, `opening`, `end`); `day date?`; `was jsonb`; `is jsonb`; `key text`: names the new content |
| `meter_change` | organisation | a change of a meter that is under way ([why](closing.md#changing-a-meter-that-has-periods)): `metering_point_id`; `change_id uuid`; `kind` (`replace`, `take_back`, `opening_day`); `started_at` |
| `activity` | organisation; the one table without `created_by` | a signal that somebody works: `period_id?`; `person text`, a random number that the browser makes for one day; `at`; deleted once counted ([why](../../operations/monitoring.md#measures-of-success)) |
| `periods_measure` | open: counts, no content | `organisation_id`; `month date`; `name text`; `period_id uuid?`, for one that is counted period by period; `value numeric` ([names](../../operations/monitoring.md#measures-of-success)) |
| `periods_change` | organisation, fixed | see [Record of changes](../accounts/record-of-changes.md#fields) |

A correction is unique by statement, kind, day and `key`, which follows from [what holds now](#a-correction). The rows are the record of what was found and when. Whether a period **has open corrections** is `outdated_since`: `periods` sets it when it finds a difference and clears it when there is none any more, because the period was closed again or a change was undone.

## The statement

`content` holds everything a journal prints about the meter, and what it was made from. A key without a value is left out; a number is a string.

| Key | Holds |
| --- | --- |
| `first_day`, `last_day`, `month` | the days, and the month in the heading |
| `meter_id` | the meter. Its serial number and model are not here but in the journal, because they are no figures and may be corrected |
| `opening`, `closing` | running totals: `heat`, `supply_volume`, `return_volume`, `supply_mass`, `return_mass`, `hours_worked` |
| `opening_source` | where the opening readings were read; only in the first period of a meter |
| `moved_end` | `from`, the closing date, and `reason` |
| `splits[]` | `day`, the first of the later part, and `reason`: for each border between parts that this period has, at its beginning or its end |
| `days[]` | `day`; `source` (`reading`, `hand`, `estimate`, `missing`); `reading_id`; `copied_from`, a day, for an estimate; `reason`, for a typed day; `status_codes`; `cause`; and the values: `hours_worked`, `hours_lost`, `supply_volume`, `return_volume`, `supply_mass`, `return_mass`, `flow_difference`, `supply_temperature`, `return_temperature`, `temperature_difference`, `heat` |
| `totals` | the same quantities as `opening`, and `hours_lost` |
| `means` | `flow_difference`, `supply_temperature`, `return_temperature`, `temperature_difference`, and `days`: over how many |
| `correction` | `heat`, `measured_heat`, `hours_worked`, `failed_hours` |
| `supplier_heat` | `heat` and `document`, if it counts |
| `period_heat` | the heat the journal reports |

## A correction

`was` is what the newest statement has, `is` what holds now, both with the same keys:

| Kind | Keys |
| --- | --- |
| `day` | `source`, `copied_from?`, and the values of the day as the statement names them. For a missing day only `source` |
| `cause` | `cause?`; none if nobody named one, or if it doesn't count |
| `supplier_heat` | `heat?`, `document?`; none if it doesn't count |
| `opening` | the running totals |
| `end` | `last_day` |

`key` is the SHA-256 of `is`, written [like the fingerprint](#the-fingerprint). So news that comes twice, or a second fact with the same content, gives no second row.

## The fingerprint

It says which figures a keeper had before them when they [closed a period](closing.md#closing).

1. Take the draft statement: the same object that closing would store as `content`.
2. Leave out `reading_id` and `status_codes` of every day: the same figures from another file are the same figures.
3. Write it as JSON with the keys of every object sorted by their bytes, no spaces, and UTF-8 as it is, without `\u` for letters.
4. The fingerprint is the SHA-256 of these bytes in base64url without `=`, 43 characters.

It is computed whenever it is needed and stored nowhere. It is not a secret and proves nothing about who sent it.
