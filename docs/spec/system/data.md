# Data

Summary: how the old tables are to be read, and the quantities beyond those of [Numbers](../numbers.md): running totals, water, electricity, other units.
Read this when: you write `new-meter`, or read a table of `accounts`.

Each module's tables are in its own `data.md`. Types are PostgreSQL's. Names follow the [glossary](../../discovery/glossary.md).

## How to read the tables

- Every entity has an id of type `uuid`, version 7. It is called after the entity (`building_id`). Who makes it, client or server, is in [Repeating a request](../invariants.md#a-repeat).
- `created_at timestamptz` and `created_by uuid` (a user; null when the platform did it) are in every table and are not repeated there. Moments are stored in UTC, days as `date`.
- **Kind** says how a table is protected ([ADR-0007](../../adr/0007-users-and-organisations.md#decision)): `organisation` has `organisation_id` and calls `platform.protect`; `fixed` calls `platform.append_only`, so no row is ever changed or deleted; `open` has no organisation, and the reason stands beside it.
- `platform` has tables of its own, which hold nothing of a customer's but ids: events and what each consumer has done, the migrations that have run, and `operation` (`name text`, `at timestamptz`, `data jsonb`): what the [commands of the program](../operations/settings.md#of-the-program) have to remember, such as the last check, the last good rehearsal and which findings were reported already; and `failure` (`hour timestamptz`, `code text`, `number integer`, `request_id text`), the requests that ended with an internal error, kept for 30 days.
- A field marked `?` may be null, and the text says what null means. `→` points to another entity. To one of the same module it is a foreign key with `organisation_id` in it, to one of another module only an id.

## Quantities

The list ships with `metering` ([ADR-0004](../../adr/0004-configuration-and-drivers.md#decision)). A profile maps a column to one of these names.

| Name | Resource | Unit | Adds | Printed decimals |
| --- | --- | --- | --- | --- |
| `heat` | heat | Gcal | sum | 2 |
| `hot_water_heat` | heat | Gcal | sum | 2 |
| `supply_volume`, `return_volume` | heat | m³ | sum | 2 |
| `supply_temperature`, `return_temperature`, `cold_water_temperature` | heat | °C | mean | 2 |
| `hours_worked` | every one | h | sum | 2 |
| `heat_total`, `supply_volume_total`, `return_volume_total`, `hours_worked_total` | as the quantity | as the quantity | total | 2 |
| `cold_water_volume`, `hot_water_volume` | water | m³ | sum | 3 |
| `cold_water_total`, `hot_water_total` | water | m³ | total | 3 |
| `electricity`, `electricity_day`, `electricity_night` | electricity | kWh | sum | 2 |
| `electricity_total`, `electricity_day_total`, `electricity_night_total` | electricity | kWh | total | 2 |

- **sum**: the period's value is the sum of its days. **mean**: the plain mean over the days that count for it (D-34). **total**: a running total at the end of the day.
- **A total is stored as it was read,** never a difference. `metering.days` computes the value of the day each time: this total minus the one of the day before, and gives it under the name in `total_of`. For the first day of a meter, the opening reading is the day before. A value the file gives for the day itself wins over a difference.
- The totals of a day are always the file's, also while a typed value counts for it, because nobody types totals.
- **`total_restarted`**, a check that asks: a running total is lower than the last one before it, the opening reading included. The device was reset or changed, and the answer is usually to [record it](../modules/metering/meters.md#replacing-or-resetting-a-meter). The Эльф-03's file has no totals, so there the keeper has to know. A water meter has only this check, `negative` and `future_day` of [the checks](../numbers.md#checks).
- A cold water meter whose file has only running totals, made up for S-10:

<!-- BEGIN GENERATED: water -->
```
Счётчик ВСХ-15;0012345
Дата;Объём, м3
01.10.2026;118,204
02.10.2026;120,377
03.10.2026;121,950
04.10.2026;124,081
05.10.2026;126,500
```

| Day | Total in the file, m³ | Volume of the day, m³ |
| --- | --- | --- |
| 30.09.2026, opening reading | 116.054 |  |
| 01.10.2026 | 118.204 | 2.15 |
| 02.10.2026 | 120.377 | 2.173 |
| 03.10.2026 | 121.950 | 1.573 |
| 04.10.2026 | 124.081 | 2.131 |
| 05.10.2026 | 126.500 | 2.419 |
<!-- END GENERATED -->

- Other units are converted to those of [Numbers](../numbers.md#units-and-rounding) and rounded to 6 decimals: GJ ÷ 4.1868, MWh ÷ 1.163, litres ÷ 1000, minutes ÷ 60.
- A day whose day before has no total has no value of its own. What the gap used as a whole is known all the same, and D-43 spreads it evenly.
