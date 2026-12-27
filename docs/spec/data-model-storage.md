# Keys, shapes and concurrent writes

Summary: the second part of the data model: which keys are unique, which indexes the first version needs, what stands inside every `jsonb` field, how a fingerprint is made, and what happens when two requests or a request and background work change the same thing at once.
Read this when: you write a migration, store or read a `jsonb` field, compare two states of a period, or write code that reads something first and changes it afterwards.

Entities and fields are in [data-model.md](data-model.md). All of this is my own choice, so that two sessions don't choose differently; where it follows from an ADR, the ADR is named.

## Numbers and texts inside JSON

- A number is a string in its **plain form**: no exponent, no sign for zero, no zeros at the end: `"24"`, `"2.88"`, `"-0.1"`, `"0"`. So equal values are equal texts, which the fingerprint and every comparison rely on. The decimals that a person sees are added [when it is printed](data-model.md#units-precision-and-rounding).
- Days are `2026-10-22`, moments RFC 3339 in UTC. A key without a value is left out, never `null`.
- A reader ignores keys it doesn't know: a version may add one while the version before still runs (S-11).

## Unique keys

Beside the id. A key on a protected table begins with `organisation_id` ([why](../adr/0007-users-and-organisations.md#decision)); it is left out in the table. "Where" makes it a partial index.

| Table | Unique | Where |
| --- | --- | --- |
| `user_account` | `email` | it is not null |
| `session`, `user_link` | `token_hash` | |
| `sign_in_failure` | `address_hash` | |
| `accepted_document` | `user_id`, `document`, `version` | |
| `membership` | `user_id` | `ended_at` is null and `support_access_id` is null |
| `invitation` | `email` | it is neither accepted nor withdrawn |
| `building` | `address_key`: the address in lower case with single spaces | |
| `subscription` | `user_id` | |
| `unit` | `unit_id` | |
| `payment` | `provider`, `provider_payment_id` | the second is not null |
| `payment_card` | `subscription_id` | |
| `price` | `counts`, `length`, `valid_from` | |
| `notification`, `payer_notification` | `user_id`, `kind`, `subject_id`, `day` | |
| `mail` | `key` | |
| `export_file` | `export_id`, `path` | |
| `metering_point` | `building_id`, `lower(name)` | |
| `meter` | `lower(serial_number)` | `in_use` |
| `reading` | `metering_point_id`, `day`, `hour`, `revision`, nulls not distinct | |
| `device_model` | `lower(name)` | |
| `device_profile` | `device_model_id`, `name`, `version`; and `device_model_id`, `name` | the second for `published`, and once more for `draft` |
| `import` | `import_file_id` | |
| `import_file` | `sha256` | |
| `period` | `meter_id`, `first_day` | `removed_at` is null |
| `statement` | `period_id`, `version`; `request_id` | |
| `correction` | `statement_id`, `kind`, `day`, `key`, nulls not distinct | |
| `meter_change` | `metering_point_id` | |
| `periods_measure`, `journals_measure` | `month`, `name`, `period_id`, nulls not distinct | |
| `accounts_measure` | `day`, `name` | |
| `building_supplier` | `building_id` | |
| `journal_template` | `name`, `version`; `name`; `standard` | the second for `published`, and once more for `draft`; the third for `published` and `standard` |
| `template_trial` | `journal_template_id`, `number` | |
| `journal_file` | `journal_id`, `format` | |
| `old_journal` | `building_id`, `sha256` | `removed_at` is null |

- **"The newest row counts"** (`closing_day`, `lost_hours_cause`, `supplier_heat`, `supplier_requisite`, `journal_mark`) means the highest pair of `created_at` and id. Such rows are written under a [lock](#who-waits-for-whom), so two of them never have the same rank.
- A point that is archived keeps its name, so a new one takes another. Its serial number is free, because `in_use` is false.

## Indexes

The keys above serve most queries. Further ones for the first version, each beginning with `organisation_id` on a protected table:

| Table | Index | For |
| --- | --- | --- |
| `membership` | `user_id` alone | who is asking |
| `organisation_state` | `subscription_id` | the organisations of a subscription |
| `unit` | `organisation_id`; `building_id` | counting, archiving |
| `term`, `payment` | `subscription_id` | what holds today |
| `payment` | `state` where `created` | the timer |
| `mail` | `next_attempt_at` where `waiting`; `address`, `created_at` | sending; the limit of [letters to one address](accounts.md#users) |
| `notification`, `payer_notification` | `user_id`, `created_at` where `cleared_at` is null | the bell |
| each `<module>_change` | `created_at`, id; `building_id`, `created_at` | the record of changes |
| `support_use` | `support_access_id`, `at` | the list of uses |
| `meter` | `metering_point_id`, `opening_day`; `lower(serial_number)`; `device_id` | the meters of a point, of a file, of a device |
| `import` | `created_at`, id; `state` where `waiting` | the list, taking up again |
| `period` | `month`; `metering_point_id`, `first_day` | the month, settling |
| `journal` | `period_id`; `building_id`, `first_day` | the page of a period and of a building |
| `journal_mark` | `journal_id`, `created_at` | the state |

Another index needs a query of the real program that is slow without it.

## Shapes of the `jsonb` fields

| Field | Shape |
| --- | --- |
| `meter.opening` | quantity and value: `{"heat": "17.551", "supply_volume": "525.491", "return_volume": "519.86", "hours_worked": "480"}` |
| `reading.values` | quantity and value, daily quantities and running totals side by side, only what the file or the person gave |
| `import.result` | `lines`: all that were read; `new`, `changed`, `same`, `older`, `offered`, `outside`, `to_check`, `refused_number`: numbers; `first_day`, `last_day`; `refused[]`: at most 1 000 [refused lines](#a-refused-line); `unknown_codes[]`: `code` and `days[]` |
| `import.reason_data` | by its code, [below](#the-reason-of-a-waiting-file) |
| `statement.content` | [The statement](data-model.md#the-statement) |
| `correction.was`, `correction.is` | by its kind, [below](#a-correction) |
| `<module>_change.was`, `.is` | [below](#a-recorded-change) |
| `notification.data`, `mail.data` | the values that the [text](screens-messages.md#messages-and-mail) of its kind has in braces, under the same names, and `building_id`, `period_id`, `import_id` or `payment_id` where the link needs one. A mail about several buildings has them in `items[]` |
| `journal.requisites` | `building` and `point`: each a field's name and its value, as in `supplier_requisite`; empty ones are left out |
| `operation.data` | what the command of this name has to remember; read by this command alone |
| `device_profile.definition`, `journal_template.definition` | [What a device profile describes](ingestion.md#what-a-device-profile-describes), [What a journal template describes](journals.md#what-a-journal-template-describes) |

### A refused line

`line`, counted from 1 as the file has it; `code`; `day?`, if it could be read; `column?`, the title in the file; `text`, the cell at fault or, without a column, the row, cut after 200 characters; `data?`, the values that the [text of the code](screens-texts.md#checks) needs.

### The reason of a waiting file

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

### A correction

`was` is what the newest statement has, `is` what holds now, both with the same keys:

| Kind | Keys |
| --- | --- |
| `day` | `source`, `copied_from?`, and the values of the day as the statement names them. For a missing day only `source` |
| `cause` | `cause?`; none if nobody named one, or if it doesn't count |
| `supplier_heat` | `heat?`, `document?`; none if it doesn't count |
| `opening` | the running totals |
| `end` | `last_day` |

`key` is the SHA-256 of `is`, written [like the fingerprint](#the-fingerprint). So news that comes twice, or a second fact with the same content, gives no second row.

### A recorded change

`was` and `is` hold the fields that changed, under their names in the data model, and only those; for something new there is no `was`, for something that is gone no `is`. An id of another thing stands beside the name it had at that moment (`supplier_id` and `supplier`), because the name may change later. Whatever the [sentence](screens-messages.md#the-record-of-changes) needs beyond that stands in `is` under the name it has there in braces.

## The fingerprint

It says which figures a keeper had before them when they [closed a period](periods.md#closing).

1. Take the draft statement: the same object that closing would store as `content`.
2. Leave out `reading_id` and `status_codes` of every day: the same figures from another file are the same figures.
3. Write it as JSON with the keys of every object sorted by their bytes, no spaces, and UTF-8 as it is, without `\u` for letters.
4. The fingerprint is the SHA-256 of these bytes in base64url without `=`, 43 characters.

It is computed whenever it is needed and stored nowhere. It is not a secret and proves nothing about who sent it.

## Who waits for whom

A step that reads something and then writes because of what it read takes a lock first, at the beginning of its transaction. The lock is `pg_advisory_xact_lock` over the hash of a name and an id, which `platform/db` offers as `tx.Lock(name, id)`; it ends with the transaction. A lock on a row (`for update`) is not possible on most tables here: the program has no right to change rows of an append-only table, and PostgreSQL asks for this right.

| Lock | Taken by | Protects |
| --- | --- | --- |
| `metering.point` | `accept`, typing, taking back, choosing, answering a check, everything that changes a meter or point | the number of the next revision; `seen` and what is stored belong together |
| `metering.serial`, over organisation and number in lower case | adding, correcting, replacing, restoring | one device for each serial number |
| `periods.point` | closing, settling, moving, splitting, naming a cause, supplier's heat, making periods | the chain of periods and their statements |
| `journals.period` | ordering a journal, marks, `journals.make` when it writes | `correction_number`, the state of the newest journal |
| `ingestion.import` | reading, reading again, dropping | the state of an import |
| the row of `subscription`, `for update` ([ADR-0007](../adr/0007-users-and-organisations.md#decision)) | claiming and releasing units, terms, payments, putting an organisation under it | the number of used units |
| `accounts.organisation` | changing roles, removing members, closing | that one administrator remains |

- A step that needs several takes them in the order of the table, and several of one kind in the order of their ids, so that two steps never wait for each other. A closing day locks every point of its building.
- A read takes no lock.
- **What was read from another module can be old** by the time it is stored, because [no call happens inside a transaction](../adr/0002-contracts-and-events.md#decision). For a statement this is repaired by itself: readings that arrive while a period is being closed publish their event, `periods.period_closed.v1` follows, and `periods.settle` compares again after it.

### Changing a meter that has periods

Replacing, resetting, taking back and a new opening day change two modules. So that nobody closes a period in between, `periods` announces the change in the table `meter_change` (kind `organisation`: `metering_point_id`, `change_id`, `kind`, `started_at`):

1. Under `periods.point` it checks its own [conditions](periods.md#a-meter-that-is-replaced-or-reset) and stores the row. If there is a row of another change that is younger than 2 minutes, the answer is `periods.changed`.
2. It calls `metering`. If that refuses, the row is deleted and the refusal is the answer.
3. Under the lock again, it makes the periods [anew](periods.md#making-periods-anew) and deletes the row.

While the row is there and younger than 2 minutes, closing, moving, splitting and a new closing day answer `periods.changed` for this point. If the process dies after step 1, the same request goes on; if nobody repeats it, `periods.begin` makes the periods anew when the event of `metering` arrives and deletes the row, and without an event nothing had changed and the row stops counting by its age.

### Two people at once

| They do | Result |
| --- | --- |
| type or choose for the same day | the second gets `metering.day_changed`, because [`seen`](metering.md#which-value-counts) is no longer the newest |
| close the same period | the second gets `journals.being_made`: the figures are the same, and the journal is on its way |
| mark the same journal | the second mark counts if it is [possible after the first](data-model.md#states), otherwise `journals.mark` |
| name a cause for the same day, enter a supplier's heat, a closing day | the last one counts, and the record of changes shows both |
| change contract data, a building, an organisation | the same. The interface sends only the fields that were changed, so two people who fill different fields don't undo each other |
| remove each other as the last two administrators | the second gets `accounts.last_administrator` |
| pay twice from two windows | the second gets `accounts.payment_open` |
