# Data model

Summary: every entity with its fields, units and owner; what a day is; what is stored as received, derived and frozen; the quantities, their precision and where rounding happens; all states; and the invariants every release must keep.
Read this when: you create or change a table, need the name or unit of a field, change the state of something, or write a test for a rule that must always hold.

Rules about what the fields mean for people and money are in the module's own document. This one says what is stored; unique keys, indexes, the contents of `jsonb` fields and concurrent writes are in its second part, [data-model-storage.md](data-model-storage.md). Types are PostgreSQL's. Names follow the [glossary](../discovery/glossary.md).

## How to read the tables

- Every entity has an id of type `uuid`, version 7. It is called after the entity (`building_id`). Who makes it, client or server, is in `api.md`.
- `created_at timestamptz` and `created_by uuid` (a user; null when the platform did it) are in every table and are not repeated below. Moments are stored in UTC, days as `date`.
- **Kind** says how a table is protected ([ADR-0007](../adr/0007-users-and-organisations.md#decision)): `organisation` has `organisation_id` and calls `platform.protect`; `fixed` calls `platform.append_only`, so no row is ever changed or deleted; `open` has no organisation, and the reason stands beside it.
- `platform` has tables of its own, which hold nothing of a customer's but ids: events and what each consumer has done, the migrations that have run, and `operation` (`name text`, `at timestamptz`, `data jsonb`): what the commands of [operations.md](operations.md) have to remember, such as the last check, the last good rehearsal and which findings were reported already; and `failure` (`hour timestamptz`, `code text`, `number integer`, `request_id text`), the requests that ended with an internal error, kept for 30 days.
- A field marked `?` may be null, and the text says what null means. `→` points to another entity. To one of the same module it is a foreign key with `organisation_id` in it, to one of another module only an id.

## The place and the device

A **metering point** is the place where heat enters a building. It has a name and stays. A **meter** is the device there, together with one unbroken chain of running totals. When the device is replaced, or the same device starts its totals again (D-35), the old meter gets a last day and a new row begins, with its own opening readings. So the Эльф-03 no. 19503113 of the sample is two rows: one until March 2026, one from May (E-07). Both have the same serial number.

One journal covers one period of one meter, so it names one device. Readings belong to the point and name the device. Each day of a point belongs to at most one meter.

Alternative considered: one row for each device and a table of its chains. It would need a third level in every query and would change nothing a person sees.

## Entities of accounts

| Entity | Kind | Fields |
| --- | --- | --- |
| `user_account` | open: read before anybody is known | `email text?`, in lower case, unique; `name text?`; `password_hash text?`; `platform_administrator boolean`; `trial_used_at timestamptz?`; `removed_at timestamptz?`. Email and password are null once the account is removed, the name once no organisation has the person in its records any more |
| `session` | open: read before anybody is known | `token_hash bytea`; `user_id`; `last_used_at`; `ended_at timestamptz?`; `support_access_id uuid?`, set while a platform administrator looks into an organisation |
| `user_link` | open: used before sign-in | a link sent by mail: `token_hash`; `purpose` (`sign_up`, `change_email`, `reset_password`, `invitation`); `user_id?`, null for `sign_up` and `invitation`; `organisation_id?`, `invitation_id?`, only for `invitation`: whoever opens the link has no scope yet, and this row says which organisation to look into; `email`; `name text?`, only for `sign_up`; `consent_version date?`, `came_from text?`, also only for `sign_up`; `expires_at`; `used_at?`; `replaced_at?` |
| `sign_in_failure` | open: written before anybody is known | `address_hash bytea`: HMAC-SHA-256 of the typed address in lower case, with `CALL_SECRET` as the key; `first_at timestamptz`; `number integer` ([rule](accounts.md#users)) |
| `accepted_document` | open: belongs to a user; fixed | what a person agreed to: `user_id`; `document` (`consent`, `offer`); `version date`: that of the text they saw; `at timestamptz` ([rule](accounts.md#consent-and-offer)) |
| `organisation` | organisation; its own id is `organisation_id` | `name text`; `time_zone text`, an IANA name; `closed_at timestamptz?`; `remove_after date?` |
| `organisation_state` | open: timers and payments have no organisation ([ADR-0008](../adr/0008-work-at-a-set-time.md)); ids and dates only | `organisation_id`; `time_zone`, kept in step with the organisation; `subscription_id?`; `uncovered_since date?`, set while no subscription covers it; `closed boolean`; `last_day_started date?` |
| `membership` | organisation, and each user reads their own rows | `user_id`; `role` (`administrator`, `journal_keeper`, `viewer`); `support_access_id uuid?`; `ends_at timestamptz?`, only for support; `work_mail boolean`; `ended_at timestamptz?`; `ended_by?` |
| `invitation` | organisation | `email`; `role`; `expires_at`; `accepted_at?`; `withdrawn_at?` |
| `building` | organisation | `address text`; `name text?`, what the staff call it; `archived_at?` |
| `subscription` | open: covers several organisations, holds none of their data | `user_id`, unique: the payer; `time_zone text`; `used_buildings integer`, `used_meters integer`: the units neither released nor locked, changed only under this row's lock; `renews boolean`; `next_units integer?`; `next_length?` (`month`, `year`); `next_price numeric(12,2)?`; `anchor_day smallint?`; `cancelled_at?`; `choice_until date?` |
| `term` | open, as `subscription` | what was paid for: `subscription_id`; `payment_id?`, null for the trial; `counts` (`building`, `meter`); `units integer`; `length` (`trial`, `month`, `year`, `other`); `works_from date`, `first_day date`, `last_day date`; `unit_price numeric(12,2)?`; `withdrawn_at?` |
| `unit` | open: counted across organisations; ids and dates only | `unit_id`: the id of the building or metering point it stands for; `kind` (`building`, `meter`); `organisation_id`; `building_id`; `claimed_at`; `released_at?`; `released_with_building boolean`; `locked_at?`; `kept boolean`, named by the payer |
| `price` | open: the same for everybody; fixed | `counts`; `length` (`month`, `year`); `amount numeric(12,2)` in roubles; `valid_from timestamptz` |
| `payment` | open: belongs to a user, like the subscription | `subscription_id`; `provider` (`tbank`, `invoice`); `reason` (`term`, `renewal`, `more_units`); `amount numeric(12,2)`; `counts`; `units integer`; `length`; `unit_price`; `first_day date`, `last_day date`; `keep uuid[]`; `takes_over uuid?`, an organisation to be put under the subscription; `state`; `provider_payment_id text?`; `provider_url text?`: the page to pay on, while it is `created`; `error_code text?`; `paid_at?`; `receipt_url text?`; `refunded numeric(12,2)`, noted by hand; `invoice_number text?`; `note text?`; `offer_version date?`: the offer that the payer accepted with it, for a renewal that of the payment before, null for an invoice |
| `payment_card` | open, as `payment` | `subscription_id`, unique; `provider`; `token text`, the provider's name for the card; `masked text`, such as `*1234`; `expires text` |
| `support_access` | open: read by a platform administrator before they are let in | `organisation_id`; `organisation_name text`; `opened_by`; `ends_at`; `ended_at?`; `ended_by?`; `note text` |
| `support_use` | organisation, fixed | `support_access_id`; `user_id`; `at`; `method`; `path`; `object_id uuid?` |
| `notification` | organisation, and each user reads their own rows | `user_id`; `kind text`; `subject_id uuid`; `day date`; `building_id?`; `data jsonb`; `mail_next_morning boolean`; `read_at?`; `cleared_at?`: its cause is gone, and it is shown no more |
| `payer_notification` | open: belongs to a user, like the subscription | a message about their own subscription, which no organisation has to do with: `user_id`; `kind text`; `subject_id uuid`; `day date`; `data jsonb`; `read_at?`; `cleared_at?` |
| `mail` | open: addressed to a person, often before they belong anywhere | `address`; `organisation_id?`, for a mail about work; `kind text`; `data jsonb`, never a reading or a file; `key text`, unique; `state`; `attempts integer`; `next_attempt_at`; `sent_at?` |
| `export`, `export_file` | organisation | [the full download](accounts.md#the-full-download) |
| `accounts_measure` | open: counts, no content | `day date`; `name text`; `value integer` ([names](operations.md#measures-of-success)) |
| `accounts_change` | organisation, fixed | see [Record of changes](#record-of-changes) |

A user has at most one subscription, and it covers every organisation whose row in `organisation_state` names it ([rules](accounts-subscription.md#which-organisations-a-subscription-covers)). Whether it is on trial, paid, overdue or lapsed follows from its terms.

## Entities of metering

| Entity | Kind | Fields |
| --- | --- | --- |
| `quantity` | open: the same for everybody | `name text`, the key; `resource?` (`heat`, `water`, `electricity`), null for one that every resource has; `unit text`; `adds` (`sum`, `mean`, `total`); `total_of text?`: for a running total, the daily quantity it adds up |
| `metering_point` | organisation | `building_id`; `name text`, "Ввод 1" if nobody names it; `resource`; `archived_at?` |
| `meter` | organisation | `metering_point_id`; `device_id uuid`: the same for all rows of one device; `serial_number text`; `model text`, as chosen or typed; `opening_day date`; `opening jsonb`: running totals by quantity; `opening_source text`: where they were read; `last_day date?`, null while in use; `in_use boolean`: no last day, its point is not archived, and it was not taken back; `removed_at?`: the replacement that made it was taken back |
| `meter_replacement` | organisation, fixed | `metering_point_id`; `kind` (`replaced`, `reset`); `old_meter_id`; `new_meter_id`; `reason text` |
| `reading` | organisation, fixed | `metering_point_id`; `device_id`; `day date`; `hour smallint?`, null for a whole day; `revision integer`; `values jsonb?`: null if a file doesn't have the day any more, or a person takes the file's value; `status_codes text[]`; `source` (`file`, `hand`); `uploaded_at timestamptz?`, `import_id uuid?`, `line integer?` for a file; `decided_on uuid?`, `reason text?` for a person |
| `check_answer` | organisation, fixed | `reading_id`; `check text`: the code of the check; `note text` |
| `metering_change` | organisation, fixed | see [Record of changes](#record-of-changes) |

- `serial_number` is unique in an organisation, without regard to the case of letters, among meters that are `in_use`. The same device can so come back later, or move to another building.
- `opening` and `closing` use the names of the daily quantities: `{"heat": "17.551", "supply_volume": "525.491"}` is what the meter had counted by the end of `opening_day`.
- `reading` is unique by organisation, point, day, hour (null counts as equal) and revision. Which revision counts is settled in [metering.md](metering.md#which-value-counts).
- `hour` is always null in the first version. Hourly archives are not read (`product.md`, What it leaves out), and the column costs nothing now and a rebuilt key later.

## Entities of ingestion

| Entity | Kind | Fields |
| --- | --- | --- |
| `device_model` | open: the same for everybody | `name text`, unique; `also_called text[]`: how people typed it; `resource` |
| `device_profile` | open: the same for everybody | `device_model_id`; `name text`: which of the model's exports it reads, such as "Посуточный архив"; `version integer`; `state` (`draft`, `published`, `replaced`, `withdrawn`); `definition jsonb` ([fields](ingestion.md#what-a-device-profile-describes)); `tried bytea?`: hash of the definition that the last good trial had; `published_at?`; `published_by?` |
| `profile_sample` | open: the trial of a platform administrator, stored with no organisation | `device_profile_id`; `name text`; `bytes bytea`; `delete_after date` |
| `import` | organisation | `import_file_id`; `state`; `reason_code text?`; `reason_data jsonb?`; `serial_number text?`; `meter_id?`; `metering_point_id?`; `device_profile_id?`; `date_pattern text?`, if a keeper chose one; `first_day date?`; `last_day date?`; `result jsonb?`: the counts, refused lines and unknown status codes; `finished_at?`; `dropped_by?` |
| `import_file` | organisation, fixed | `name text`; `size integer`; `sha256 bytea`; `bytes bytea`; unique by organisation and `sha256` |
| `ingestion_change` | organisation, fixed | see [Record of changes](#record-of-changes) |

`meter_connection` of the architecture gets its fields with the first polling driver. The first version does not create it.

## Entities of periods

| Entity | Kind | Fields |
| --- | --- | --- |
| `closing_day` | organisation, fixed | `building_id`; `day smallint`, 1 to 28, or 31 for the last day of the month. The newest row counts |
| `period` | organisation | `metering_point_id`; `building_id`; `meter_id`; `first_day date`; `last_day date`; `closing_date date`: the closing day it belongs to, also if its end was moved; `month date`: the first of that day's month; `end_reason text?`, if the end was moved; `split_reason text?`, if it was split off the one before, with which it then shares the closing date; `state` (`open`, `closed`); `outdated_since timestamptz?`: its newest statement differs from what holds now; `removed_at?`: made void before it was closed |
| `lost_hours_cause` | organisation, fixed | `metering_point_id`; `day date`; `cause` (`heat_off`, `meter_failed`); `note text?`. The newest row of a day counts |
| `supplier_heat` | organisation, fixed | `period_id`; `first_day`, `last_day`: the period's days when it was entered; `heat numeric`, null to take it back; `document text`. The newest row counts, as long as the period still has these days |
| `statement` | organisation, fixed | `period_id`; `version integer`, from 1; `request_id uuid`: the journal it was closed for; `rules_version integer`; `content jsonb` ([below](#the-statement)) |
| `correction` | organisation, fixed | `period_id`; `statement_id`: the statement it contradicts; `kind` (`day`, `cause`, `supplier_heat`, `opening`, `end`); `day date?`; `was jsonb`; `is jsonb`; `key text`: names the new content |
| `meter_change` | organisation | a change of a meter that is under way ([why](data-model-storage.md#changing-a-meter-that-has-periods)): `metering_point_id`; `change_id uuid`; `kind` (`replace`, `take_back`, `opening_day`); `started_at` |
| `activity` | organisation; the one table without `created_by` | a signal that somebody works: `period_id?`; `person text`, a random number that the browser makes for one day; `at`; deleted once counted ([why](operations.md#measures-of-success)) |
| `periods_measure` | open: counts, no content | `organisation_id`; `month date`; `name text`; `period_id uuid?`, for one that is counted period by period; `value numeric` ([names](operations.md#measures-of-success)) |
| `periods_change` | organisation, fixed | see [Record of changes](#record-of-changes) |

A correction is unique by statement, kind, day and `key`, which follows from [what holds now](data-model-storage.md#a-correction). The rows are the record of what was found and when. Whether a period **has open corrections** is `outdated_since`: `periods` sets it when it finds a difference and clears it when there is none any more, because the period was closed again or a change was undone.

### The statement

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

## Entities of journals

| Entity | Kind | Fields |
| --- | --- | --- |
| `supplier` | organisation | `name text`; `resource`; `journal_template_id`; `archived_at?` |
| `supplier_requisite` | organisation, fixed | what a form asks for and no meter knows: `building_id`; `metering_point_id?`, null if it holds for the whole building; `field text`, a name from the template; `value text`. The newest row counts |
| `building_supplier` | organisation | `building_id`, unique; `supplier_id?`; `due_day smallint?`, 1 to 31: the day the supplier wants the journal |
| `journal_template` | open: the same for everybody | `name text`; `standard boolean`; `version integer`; `state` (`draft`, `published`, `replaced`, `withdrawn`); `definition jsonb` ([fields](journals.md#what-a-journal-template-describes)); `workbook bytea`; `tried bytea?`, as for a profile; `published_at?` |
| `template_trial` | open: made from made-up periods | `journal_template_id`; `number smallint`; `xlsx bytea`; `pdf bytea`; `made_at`; unique by template and number |
| `journal` | organisation, fixed | `period_id`; `statement_id`; `correction_number integer`, 0 for the first; `journal_template_id`; `serial_number text`, `model text`; `requisites jsonb`, as they were; `building_address text`; `organisation_name text`; `month date`, `first_day`, `last_day`, for lists |
| `journal_mark` | organisation, fixed | `journal_id`; `state` (`ready`, `failed`, `sent`, `accepted`, `returned`, `replaced`); `on_day date?`; `reason text?` |
| `journal_file` | organisation, fixed | `journal_id`; `format` (`pdf`, `xlsx`); `sha256`; `bytes`; unique by journal and format |
| `old_journal` | organisation | a journal from before the platform: `building_id`; `name text`; `note text?`; `size`; `sha256`; `bytes`; `removed_at?`, which hides it |
| `journals_measure` | open: counts, no content | as `periods_measure` |
| `journals_change` | organisation, fixed | see below |

The state of a journal is its newest mark, so that the journal itself can be a table that nothing changes.

## Record of changes

Each module keeps its own, written in the transaction of the change: `accounts_change`, `metering_change`, `ingestion_change`, `periods_change`, `journals_change`. A record sent to `accounts` by a call would be lost when the process dies between the two, and would stand where the change does not.

All five have `action text` (a code such as `periods.end_moved`), `subject text` and `subject_id uuid` (what was changed), `building_id uuid?` (so that a building's history is one query), `reason text?`, `was jsonb?` and `is jsonb?`. Which actions are recorded is in [accounts.md](accounts.md#record-of-changes).

## Quantities

The list ships with `metering` ([ADR-0004](../adr/0004-configuration-and-drivers.md#decision)). A profile maps a column to one of these names.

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

## States

Who or what moves a thing, and what can't be undone. "Lapsed", "open" and similar words in italics are derived and not stored.

| Thing | States and moves | Can't be undone |
| --- | --- | --- |
| user | (link sent) → active, by opening the link and choosing a password → removed, by the person | removed: email and password are erased, the name stays in the records of organisations |
| invitation | open → accepted, by the invited; → withdrawn, by an administrator or a newer one; → *expired* after 7 days | all but open |
| membership | active → ended, by an administrator or the person | ended; a new invitation makes a new one |
| organisation | active → closed, by an administrator → its data removed after 3 years, by the platform | both |
| subscription | *trial*, *paid*, *overdue* (14 days after the last paid day), *lapsed*; each follows from its terms ([table](accounts-subscription.md#what-a-lapsed-subscription-stops)) | |
| unit | active ↔ locked, by a term with fewer or by the payer; → released, by archiving; → active again, by restoring | |
| building, metering point | active ↔ archived; a building by an administrator, a point by a keeper too | |
| meter | in use → ended with a last day, by a replacement or reset; back, by [taking it back](periods.md#a-meter-that-is-replaced-or-reset) | the last day, once a period that ends there is closed |
| payment | `created` → `paid`, `failed`, by the provider's message or an answer to our question, or by a platform administrator who looked at the bank; `created` → `failed` also when it could not be started; → `abandoned`, by a newer one; `failed`, `abandoned` → `paid`, if the provider says so later; `paid` → `withdrawn`, only an invoice, by a platform administrator | withdrawn; a paid card payment |
| support access | open → ended, by an administrator, or by time | ended |
| import | `received` → `accepted` or `waiting`, by the platform; `waiting` → `received`, by itself or by a keeper; `accepted` → `received`, by a keeper, or by the platform after a corrected serial number; `waiting` → `dropped`, by a keeper or because the organisation was closed; `dropped` → `received`, by uploading the file again | what an accepted one has brought: it can become neither `waiting` nor `dropped` as long as this counts |
| device profile, journal template | `draft` → `published`, by a platform administrator; → `replaced`, by the next version; → `withdrawn`, by a platform administrator | published: a version never changes again. Withdrawn: it doesn't return, and neither does the version before it; a new one can be made |
| reading | nothing moves it: which one counts [follows from all of a day](metering.md#which-value-counts) | nothing is deleted |
| period | `open` → `closed`, by a keeper. A closed one has *open corrections* or none | closed: it never opens again, it gets a further statement |
| journal | (making) → `ready` or `failed`, by the platform; `ready` → `sent`, by a keeper; `sent` → `accepted` or `returned`; `accepted` → `returned`; `ready`, `failed` → `replaced`, by a newer one | sent, and the file |
| mail | `waiting` → `sent`, or `failed` after the last attempt | sent, failed |
| full download | `received` → `ready`, or `failed` if a module failed eight times; then its files are deleted after 7 days, and the row after 30 | both |

A mark set by mistake: a keeper may take back `sent`, `accepted` or `returned` by setting the mark before it again, with a reason, as long as no newer journal of the period exists. `sent` can be taken back only on the calendar day on which it was recorded, in the organisation's time zone, because the paper is out. Both marks stay in the record.

## Invariants

Hold always, after any sequence of requests, events and crashes. The test breaks the rule on purpose and must fail.

| No. | Always true | The test that would break it |
| --- | --- | --- |
| I-01 | A user reads and changes only what belongs to an organisation they are a member of, or that opened access to support. An id of another one is answered like an id that does not exist | every route, event and download, asked with ids of another organisation; again with the filters gone, again with row security open |
| I-02 | A sent journal, its files and its statement stay byte for byte what they were | after new readings, a new template, new rules and a new address, compare the files; try `update` and `delete` as the program's role |
| I-03 | Every day of a statement has exactly one source, and the printed journal marks each day that is not a file's reading | close a period with all four sources, and compare the sheet's marks with the statement |
| I-04 | Closing = opening + the sum of the days, and the next period of the same meter opens with this closing | sum the days of every statement in `tools/reference/expected/`; close October again with other readings and look at November |
| I-05 | Every day of a point after its first opening day, up to the end of its last period, lies in exactly one period or in one gap between two meters | move an end, split, replace, reset, take back, change the closing day, in every order; count the days |
| I-06 | An estimate repeats a day of the same meter with real readings and at most 1 lost hour, and never another estimate | a gap whose neighbours are an idle day, an estimate, and another meter's day |
| I-07 | Every value of a day that counts, and every replaced one, names its file and line, or its person, moment and reason | import, correct, import again; ask for the origin of each |
| I-08 | Units that are neither released nor locked never exceed the paid number because of something added, whatever runs at the same time | two hundred additions at once at the limit (S-08) |
| I-09 | One new fact gives one correction, however often its news arrives, and a change that was undone leaves none open | deliver each event twice, and kill the process between the steps (S-04); type a day of a closed period and take it back |
| I-10 | No period is closed while a cause, a choice, an answer to a check or a needed supplier's heat is missing, while an earlier period of the meter is open, or while a correction or a returned journal of the period before is unsettled | for each of them, a period with exactly this one missing |
| I-11 | A mean counts only days with real readings on which the meter worked | June 2026 gives 72.71 °C, October 75.91 °C |
| I-12 | An import is taken whole or not at all | kill the process in the middle of a file of 1 000 days |
| I-13 | No reading, file, statement, journal or record of an organisation is deleted before 3 years after it was closed. What expires earlier stands under [Personal data](accounts.md#personal-data) and in [operations.md](operations.md#where-data-lives) | run the removal a day early |
| I-14 | A card is charged only by a request of the payer, or by the renewal they agreed to, at most once for each | send the request and the provider's message twice; ask as another administrator |
| I-15 | A platform administrator without open access sees nothing of an organisation, and every use of an access is listed | I-01 with a platform administrator; end the access while they read |
| I-16 | The same files, uploaded at the same moments, and the same decisions give the same statement, in whatever order the files are read between two decisions | read the files in every order and compare |
| I-17 | No account exists without the stored consent of its person, and no card is charged for a payer who has not accepted an offer | sign up, accept an invitation and pay with the field left out |
