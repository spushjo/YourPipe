# ingestion: tables and shapes

Summary: every table of `ingestion` with its fields, and what a refused line and the reason of a waiting file hold.
Read this when: you write a migration or a query in `ingestion`, or store or read the result of an import.

How to read the table is in [Data](../../system/data.md#how-to-read-the-tables), unique keys and indexes are in [Storage](../../system/storage.md).

## Tables

| Entity | Kind | Fields |
| --- | --- | --- |
| `device_model` | open: the same for everybody | `name text`, unique; `also_called text[]`: how people typed it; `resource` |
| `device_profile` | open: the same for everybody | `device_model_id`; `name text`: which of the model's exports it reads, such as "Посуточный архив"; `version integer`; `state` (`draft`, `published`, `replaced`, `withdrawn`); `definition jsonb` ([fields](device-profiles.md#what-a-device-profile-describes)); `tried bytea?`: hash of the definition that the last good trial had; `published_at?`; `published_by?` |
| `profile_sample` | open: the trial of a platform administrator, stored with no organisation | `device_profile_id`; `name text`; `bytes bytea`; `delete_after date` |
| `import` | organisation | `import_file_id`; `state`; `reason_code text?`; `reason_data jsonb?`; `serial_number text?`; `meter_id?`; `metering_point_id?`; `device_profile_id?`; `date_pattern text?`, if a keeper chose one; `first_day date?`; `last_day date?`; `result jsonb?`: the counts, refused lines and unknown status codes; `finished_at?`; `dropped_by?` |
| `import_file` | organisation, fixed | `name text`; `size integer`; `sha256 bytea`; `bytes bytea`; unique by organisation and `sha256` |
| `ingestion_change` | organisation, fixed | see [Record of changes](../accounts/record-of-changes.md#fields) |

`meter_connection` of the architecture gets its fields with the first polling driver. The first version does not create it.

## A refused line

`line`, counted from 1 as the file has it; `code`; `day?`, if it could be read; `column?`, the title in the file; `text`, the cell at fault or, without a column, the row, cut after 200 characters; `data?`, the values that the [text of the code](../metering/api.md#checks) needs.

## The reason of a waiting file

| Code | `reason_data` |
| --- | --- |
| `ingestion.unreadable`, `ingestion.no_profile`, `ingestion.no_days`, `ingestion.failed` | none |
| `ingestion.unknown_meter` | `model`, `serial` |
| `ingestion.other_model` | `model`, `serial`, `own`, `meter_id`, `building_id` |
| `ingestion.two_profiles` | `profiles[]`: name and version |
| `ingestion.point_archived`, `accounts.unit_locked` | `building_id`, `metering_point_id` |
| `accounts.building_archived` | `building_id` |
| `ingestion.date_order` | `pattern_a`, `first_a`, `last_a`, `pattern_b`, `first_b`, `last_b` |
| `ingestion.not_daily` | `days`, `lines` |
| `ingestion.mostly_bad` | `bad`, `all`, `refused[]`: the first 20 |
| `ingestion.days_outside` | `variant` (`in_use`, `ended`), `first`, `last`, `from`, `to?` for `ended`, `meter_id`, `building_id` |
