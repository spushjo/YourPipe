# metering: tables

Summary: every table of `metering` with its fields.
Read this when: you write a migration or a query in `metering`.

How to read the table is in [Data](../../system/data.md#how-to-read-the-tables), unique keys and indexes are in [Storage](../../system/storage.md).

## Tables

| Entity | Kind | Fields |
| --- | --- | --- |
| `quantity` | open: the same for everybody | `name text`, the key; `resource?` (`heat`, `water`, `electricity`), null for one that every resource has; `unit text`; `adds` (`sum`, `mean`, `total`); `total_of text?`: for a running total, the daily quantity it adds up |
| `metering_point` | organisation | `building_id`; `name text`, "Ввод 1" if nobody names it; `resource`; `archived_at?` |
| `meter` | organisation | `metering_point_id`; `device_id uuid`: the same for all rows of one device; `serial_number text`; `model text`, as chosen or typed; `opening_day date`; `opening jsonb`: running totals by quantity; `opening_source text`: where they were read; `last_day date?`, null while in use; `in_use boolean`: no last day, its point is not archived, and it was not taken back; `removed_at?`: the replacement that made it was taken back |
| `meter_replacement` | organisation, fixed | `metering_point_id`; `kind` (`replaced`, `reset`); `old_meter_id`; `new_meter_id`; `reason text` |
| `reading` | organisation, fixed | `metering_point_id`; `device_id`; `day date`; `hour smallint?`, null for a whole day; `revision integer`; `values jsonb?`: null if a file doesn't have the day any more, or a person takes the file's value; `status_codes text[]`; `source` (`file`, `hand`); `uploaded_at timestamptz?`, `import_id uuid?`, `line integer?` for a file; `decided_on uuid?`, `reason text?` for a person |
| `check_answer` | organisation, fixed | `reading_id`; `check text`: the code of the check; `note text` |
| `metering_change` | organisation, fixed | see [Record of changes](../accounts/record-of-changes.md#fields) |

- `serial_number` is unique in an organisation, without regard to the case of letters, among meters that are `in_use`. The same device can so come back later, or move to another building.
- `opening` and `closing` use the names of the daily quantities: `{"heat": "17.551", "supply_volume": "525.491"}` is what the meter had counted by the end of `opening_day`.
- `reading` is unique by organisation, point, day, hour (null counts as equal) and revision. Which revision counts is settled in [Which value counts](readings.md#which-value-counts).
- `hour` is always null in the first version. Hourly archives are not read ([What it leaves out](../../product/capabilities.md#what-it-leaves-out)), and the column costs nothing now and a rebuilt key later.
