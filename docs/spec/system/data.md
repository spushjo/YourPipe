# Data

Summary: how the tables of the modules are to be read, the quantities with their units and precision, where rounding happens, what a day is, and what is stored as received, derived and frozen.
Read this when: you create or change a table in any module, or need the unit or the rounding of a value.

Each module's tables are in its own `data.md`. Types are PostgreSQL's. Names follow the [glossary](../../discovery/glossary.md).

## How to read the tables

- Every entity has an id of type `uuid`, version 7. It is called after the entity (`building_id`). Who makes it, client or server, is in [Repeating a request](api.md#repeating-a-request).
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
- **If the day before has no total, or a higher one, the day has no value,** and `periods` treats it as missing, like every day without one (D-16). That is rough, because the next total says what the gap consumed as a whole. No file with totals only has been seen yet; the first real one may bring a finer rule.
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

- **Not in the list, because `periods` derives them:** `supply_mass`, `return_mass` (t), `flow_difference` (m³), `temperature_difference` (°C), `hours_lost` (h).
- **A mass that a meter reports itself is not read in the first version.** D-19 defines the mass on the form as volume times density, and the Эльф-03 reports none. Such a column stays in the file and is ignored.

## Units, precision and rounding

| What | Unit | Kept as |
| --- | --- | --- |
| Heat | Gcal | as received; from GJ divided by 4.1868, from MWh divided by 1.163, then rounded to 6 decimals |
| Volume | m³ | as received; litres divided by 1000 |
| Mass | t | rounded to 0.01 for each day |
| Temperature | °C | as received |
| Hours | h | as received; `hours_lost` is 24 minus `hours_worked` |
| Density | kg/m³ | rounded to 0.01, never stored |
| Money | ₽ | `numeric(12,2)`, rounded to the kopeck |

Rounding is always half away from zero, and happens in five places only:

1. a unit is converted, to 6 decimals;
2. a density, to 0.01 kg/m³, and a day's mass, to 0.01 t. So the column of tonnes on the paper adds up to its total;
3. means and the correction of a period, to 2 decimals, as the last step;
4. a number is printed on a form or a screen, to the decimals of its quantity;
5. an amount of money, to the kopeck.

Everything else is exact. A sum is taken over exact values and rounded when it is printed, not before. A stored value has at most 6 decimals and 12 digits before the point; a longer one makes the line invalid. That mass is rounded for each day is my choice: the other way the printed days would not add up to the printed total, and the supplier adds with a calculator. The difference is at most 0.005 t a day.

## What a day is

- A day is the calendar date the meter prints. A row stamped `21.10.2026 0:00` is the day 21 October 2026. That is my reading of the sample, whose journal puts the row stamped `21.10.2026` into the line of the 21st; nobody who knows the device has confirmed it. If a model stamps the end of a day instead, its profile says `day_shift: -1`, and the row above would be 20 October. A wrong shift would move every value by one day, change the edges of each period and nothing inside it.
- A day has 24 hours. The meter's report hour, the hour at which its day begins, is a field for the form and moves nothing.
- "Today" is the date in the time zone of the organisation. It decides from when a period can be closed (D-32), when reminders go out and when a paid term ends. No reported number depends on it.
- A user who works for organisations in two zones sees each in its own.

## Received, derived, frozen

| | What | Where |
| --- | --- | --- |
| As received | the file, byte for byte; every value of every line taken, in the platform's units, with import and line; the status codes that don't mean "normal"; every value typed, with person, moment and reason; opening readings | `import_file`, `reading`, `meter` |
| Derived each time | the value that counts for a day, the results of checks, estimates, masses, totals and means of an open period, open corrections, the state of a subscription | nowhere |
| Frozen when a period is closed | the statement: all days with their sources, all totals, the version of the rules | `statement` |
| Frozen when the journal is made | serial number and model, contract data, address, organisation name, template version, both files | `journal`, `journal_file` |

A sent journal is shown from the last two rows. Nothing is computed for it again (S-05). A journal that was closed and never sent is frozen too; what changes is that a newer one takes its place.

## Numbers and texts inside JSON

- A number is a string in its **plain form**: no exponent, no sign for zero, no zeros at the end: `"24"`, `"2.88"`, `"-0.1"`, `"0"`. So equal values are equal texts, which the fingerprint and every comparison rely on. The decimals that a person sees are added [when it is printed](#units-precision-and-rounding).
- Days are `2026-10-22`, moments RFC 3339 in UTC. A key without a value is left out, never `null`.
- A reader ignores keys it doesn't know: a version may add one while the version before still runs (S-11).
