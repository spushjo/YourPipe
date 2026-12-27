# Contracts

Summary: every event with its fields, publisher and consumers, every consumer with what it does and in which order, and every operation one module offers another, with its fields, its answer, its faults and its callers.
Read this when: you publish or consume an event, call another module, add an operation, or need to know what happens in the other modules after yours has changed something.

How calls and events work is in [ADR-0002](../adr/0002-contracts-and-events.md) and [the path of an event](architecture.md#the-path-of-an-event). What an operation decides is in the document of its module; here is what goes in and comes out. The names in the tables are those in the code. Where no source is named the choice is mine.

## How to read the tables

- Every event and every operation that is about an organisation has `organisation_id`; it is not repeated below. The scope must hold this organisation, otherwise the answer is `accounts.organisation`.
- A field marked `?` may be missing. Fields are named and typed as in [data-model.md](data-model.md); values are decimal strings and days are dates, as in the [API](api.md#conventions).
- An id that isn't found is left out of an answer that lists several, and is the fault `not_found` where the operation is about one.
- **Repeating:** an operation that changes something carries the id of what it makes, or sets a state that is the same the second time. The second call answers like the first.
- **Who may:** an operation doesn't look at roles. The route in front of it has [narrowed the scope](../adr/0007-users-and-organisations.md#decision), or it is background work for one organisation.
- Every operation can also fail with `platform.unavailable` and `platform.internal`.

## Events

| Event | Fields | Published when | Consumers |
| --- | --- | --- | --- |
| `accounts.day_started.v1` | `day`, `closed` | it is past 9:00 in the organisation's time zone, once a day | `accounts.daily`, `periods.begin`, `periods.remind`, `periods.measure`, `journals.notices`, `journals.measure` |
| `accounts.building_archived.v1` | `building_id` | a building was archived | `periods.remind`, `journals.notices` |
| `accounts.building_restored.v1` | `building_id` | a building was restored | `ingestion.import`, `periods.begin` |
| `accounts.units_changed.v1` | `locked`, `unlocked`: ids | units of the organisation were locked or unlocked | `accounts.notices`, `ingestion.import` |
| `accounts.coverage_changed.v1` | `news`, `day`, `until?`, `payer_id?`, `new_payer_id?` ([below](#news-about-the-subscription)) | the subscription of the organisation is not paid, has lapsed, is another one or none, or is paid again | `accounts.notices` |
| `accounts.organisation_closed.v1` | none | the organisation was closed | `ingestion.import` |
| `accounts.export_requested.v1` | `export_id` | somebody asked for the full download | `accounts.export`, `metering.export`, `ingestion.export`, `periods.export`, `journals.export` |
| `metering.meter_added.v1` | `metering_point_id`, `meter_id`, `serial_number` | a point got its first meter, or a replacement brought another device | `ingestion.import`, `periods.begin` |
| `metering.meter_changed.v1` | `metering_point_id`, `device_id`, `serial_number`, `files_removed` | serial number, model, opening readings or opening day were corrected, or a replacement was taken back. `files_removed` says that the number became another device's | `ingestion.import`, `periods.begin`, `periods.settle` |
| `metering.meter_replaced.v1` | `metering_point_id`, `replacement_id`, `last_day` | a meter was replaced or reset | `ingestion.import`, `periods.begin`, `periods.settle` |
| `metering.point_archived.v1` | `metering_point_id` | a point was archived | `periods.remind`, `journals.notices` |
| `metering.point_restored.v1` | `metering_point_id` | a point was restored | `ingestion.import`, `periods.begin` |
| `metering.readings_accepted.v1` | `metering_point_id`, `first_day`, `last_day` | the value that counts changed on a day between these two, or an offer appeared or is gone | `periods.settle`, `periods.remind` |
| `ingestion.import_received.v1` | `import_id` | a file was uploaded, taken up again, or is to be read again | `ingestion.import` |
| `periods.period_closed.v1` | `period_id`, `statement_id`, `version` | a period was closed, for the first time or again | `periods.settle`, `periods.remind` |
| `periods.periods_changed.v1` | `removed`, `moved`: ids of periods | open periods were made void, or got another last day: by a new closing day, a changed meter or opening day, a moved end or a split | `periods.remind`, `journals.notices` |
| `periods.correction_found.v1` | `period_id` | a closed period differs from what holds now, and didn't before | `journals.notices` |
| `periods.correction_settled.v1` | `period_id` | such a period differs no more: it was closed again, or the change was undone | `journals.notices` |
| `journals.journal_requested.v1` | `journal_id`, `period_id` | a journal was ordered | `journals.make`, `journals.notices` |
| `journals.journal_marked.v1` | `journal_id`, `period_id` | a person set or took back a mark: sent, accepted, returned | `journals.notices`, `journals.measure` |

An event tells that something changed and not what holds now: a consumer asks for that. So an event that comes late, or after the opposite has happened, does no harm.

An archived building or point publishes nothing to `periods.begin` or `ingestion.import`: both ask for the state when they have work to do.

## Consumers

Within one consumer, the events of an organisation are handled one after another in the order in which they were published. Between two consumers there is no order, so none may rely on another having run. "Effect" is what `Finish` writes, with the key that makes a second delivery harmless.

| Consumer | Does | Effect and its key |
| --- | --- | --- |
| `accounts.daily` | deletes exports whose time is over, invitations 30 days after they ended, and [cleared messages](accounts.md#what-people-are-told); clears `support_opened` once the access has ended and `export_ready` once the file is gone; sends the mails of the morning about corrections; for a closed organisation, 30 days before `remove_after`, the last reminder | deleted rows; mails by their `key` |
| `accounts.notices` | on `coverage_changed`: the message and mail to the administrators, or for `covered` the clearing of the last one, and the record `subscription_changed` if the payer is another one or none. On `units_changed`: the records `unit_locked` and `unit_unlocked`, one for each building concerned. The timer `accounts.payments` can do neither itself, because it sees [no organisation](../adr/0008-work-at-a-set-time.md#decision) | messages by kind and day; records under an id made from the event's id, and for units the building's |
| `accounts.export`, `metering.export`, `ingestion.export`, `periods.export`, `journals.export` | hands over the files of its module for the [full download](accounts.md#the-full-download) | files by export and path |
| `ingestion.import` | on `import_received`: [reads the file](ingestion.md#how-a-file-finds-its-profile-and-its-meter). On `meter_added`, `meter_changed`, `meter_replaced`, `point_restored`, `building_restored`, `units_changed`: publishes `import_received` for each waiting import that this may help, found by [reason and serial number](#which-waiting-files-an-event-takes-up). On `meter_changed` with `files_removed`: also for each accepted import of this device. On `organisation_closed`: drops what waits | the import's new state, only while it is still the one that was read |
| `periods.begin` | makes the [periods that should exist](periods.md#first-and-last-day): on `day_started` for all points of the organisation, otherwise for the points concerned. Does nothing for a closed organisation | periods by meter and first day |
| `periods.settle` | compares closed periods with what holds now ([rule](periods.md#changes-after-closing)): on `period_closed` this one and the next of the same meter; otherwise those from the first day concerned on | corrections by statement, kind, day and `key`; `outdated_since` |
| `periods.remind` | on `day_started`: a message `readings_missing` for each period of an active point that ended before this day, at most 31 days ago, is open and has no reading at all. On `periods_changed`: clears those of all periods named, because their day is the last day; one that is due again comes the next morning. On `readings_accepted`, `period_closed`, `building_archived`, `point_archived`: clears those whose cause is gone | messages by kind, period and last day |
| `periods.measure`, `journals.measure` | the [measures of success](operations.md#measures-of-success) | rows by organisation, month, name and period |
| `journals.make` | [makes both files](journals.md#closing-a-period-and-making-its-journal) | files by journal and format, and the mark `ready` or `failed`, only while the journal has no mark |
| `journals.notices` | on `day_started`: the [reminder before the due day](accounts.md#the-reminder-before-the-due-day). On `correction_found`: a message, with a mail the next morning if a journal of the period was sent and that mark was not taken back. On `journal_marked`: a message for `returned`, except to whoever marked it; clears `journals_due` once the newest journal is sent, and `journal_returned` once it is not returned any more. On `journal_requested`: clears `journal_returned`. On `correction_settled`: clears `correction_found`. On `building_archived`, `point_archived`: clears `journals_due` of these places; on `periods_changed`: of the periods that were removed | messages by kind, period and day |

- A consumer that is told of its last attempt (`Delivery.Last`) writes the failure where a person looks for it: `ingestion.import` and `journals.make` into their record, the five for the full download into the export. For the others the event is [parked](operations.md#what-wakes-a-person-up), and nothing else waits for it.
- A consumer that needs today's date takes `day` from the event. After an outage it so works with the day the event was made for, and the next one follows.
- `accounts.day`, `accounts.mail`, `accounts.payments` and `accounts.clean` are [timers](../adr/0008-work-at-a-set-time.md), not consumers.

### News about the subscription

`day` is the day of the news in the subscription's time zone, or in the organisation's once it has none. `payer_id` is who paid until now, `new_payer_id` who pays from now on; the texts name them.

| `news` | When | `until` | Payers |
| --- | --- | --- | --- |
| `overdue` | the day after the paid date, if nothing was paid | the last day on which everything works | `payer_id` |
| `lapsed` | day 15 | | `payer_id`, missing if there is no subscription |
| `taken_over` | an administrator put it under their own subscription while another one covered it | | both |
| `given_up` | the payer stopped covering it | as for `overdue` | `payer_id` |
| `covered` | a payment for its subscription became `paid` while it was overdue or lapsed, or an organisation without a subscription got one | | `new_payer_id`, only if it had none before |

`covered` brings no message and no mail. It clears the one that said something was wrong.

### Which waiting files an event takes up

| Event | Imports of the organisation that wait |
| --- | --- |
| `metering.meter_added.v1`, `metering.meter_changed.v1` | with this serial number, for any reason |
| `metering.meter_replaced.v1`, `metering.point_restored.v1` | with a serial number of a meter of this point |
| `accounts.building_restored.v1` | with the reason `accounts.building_archived` |
| `accounts.units_changed.v1` | with the reason `accounts.unit_locked` |

An import that still can't be read goes back to waiting with the reason of now. Serial numbers are compared [without regard to case](metering.md#adding-a-meter).

## Operations of accounts

| Operation | Asked with | Answers | Faults | Called by |
| --- | --- | --- | --- | --- |
| `accounts.authenticate` | `token`, `method`, `path` | the scope: `user_id`, `platform_administrator`, `roles` (organisation and role), `support_access_id?`. Notes the use of the session at most once a minute. For a session tied to a support access it writes the [use](accounts.md#access-for-support), with the last id in the path as its object | `platform.sign_in` | `platform/web` |
| `accounts.organisation` | nothing else | `name`, `time_zone`, `closed_at?` | `accounts.organisation` | all |
| `accounts.buildings` | `building_ids?`, all of the organisation if left out | for each: `building_id`, `address`, `name?`, `archived_at?`, `locked`, `locked_point_ids` | | all |
| `accounts.check_write` | `building_id?`, `metering_point_id?` | nothing | the four of [the list](accounts.md#what-another-module-asks), `accounts.building` | all |
| `accounts.claim_unit` | `unit_id`, `kind`, `building_id` | `claimed`: false if it was claimed already | `accounts.unit_limit`, `accounts.no_subscription`, `accounts.building` | `metering` |
| `accounts.release_unit` | `unit_id` | nothing, also if it was released already | | `metering` |
| `accounts.names` | `user_ids` | for each: `user_id`, `name` | | all |
| `accounts.notify` | `kind`, `items[]` with `subject_id`, `day`, `building_id?`, `data`; `mail` (`now`, `next_morning`, `none`); `except_user_id?` | nothing | | `periods`, `journals` |
| `accounts.clear_notice` | `kind`, `subject_ids` | nothing | | `periods`, `journals` |
| `accounts.add_export_files` | `export_id`, `module`, `files[]` with `path` and `bytes`; `last`, `failed` | nothing. With `last` from all five it is `ready`, with `failed` from one it is `failed`, and later files are ignored | `accounts.export` | all |

- **When the mail goes:** `now` for `journals_due`, `readings_missing` and `journal_returned`; for `correction_found` `next_morning` if a journal of the period was sent, otherwise `none`.
- **`notify`** knows the roles that get a [kind](accounts.md#what-people-are-told). It stores a row for each member with one of them and for each item, unless this organisation has a message with the same kind, subject and day already, whoever has it: so a keeper who joined yesterday isn't told of everything old. An older message with the same kind and subject and another day is cleared in the same step. `now` also stores one mail for each member that names all new items; `next_morning` leaves that to `accounts.daily`.
- **`clear_notice`** marks the messages about these subjects as cleared, for everybody. A mail that waits for the morning isn't sent then. A cleared message stays stored for 90 days, so that the same news doesn't come twice.
- **Sizes:** one call of `add_export_files` carries at most 20 MB. A table that would be larger is handed over in parts, `<name> 2.csv` and so on, each with its head.

## Operations of metering

| Operation | Asked with | Answers | Faults | Called by |
| --- | --- | --- | --- | --- |
| `metering.find_meter` | `serial_numbers` | for each number its meters: `meter_id`, `device_id`, `metering_point_id`, `point_archived`, `building_id`, `serial_number`, `model`, `opening_day`, `last_day?`, `in_use`. Rows that were taken back are left out | | `ingestion` |
| `metering.check` | `days[]` with `day`, `line?`, `values`; `resource`; `uploaded_on`; `metering_point_id?` and `device_id?` | for each day: `outside`, if a point is named; and its checks with `code`, `severity`, `data`. The day before the first one is taken from the point, if one is named | `metering.point` | `ingestion` |
| `metering.accept` | `import_id`, `metering_point_id`, `device_id`, `uploaded_at`, `days[]` with `day`, `line`, `values`, `status_codes` | the numbers `new`, `changed`, `same`, `older`, `offered`, `outside`, `to_check`; `refused[]` with `line`, `day`, `code`, `data`; `first_day?`, `last_day?` of what was taken | `metering.point`, `metering.point_archived` | `ingestion` |
| `metering.points` | one of `building_ids`, `metering_point_ids`, or neither for all | for each: `metering_point_id`, `building_id`, `name`, `resource`, `archived_at?`, and `meters[]`, oldest first, with `meter_id`, `device_id`, `serial_number`, `model`, `opening_day`, `opening`, `opening_source`, `last_day?`, `in_use`, `replacement_id?`, `added_at` | | `periods`, `ingestion` |
| `metering.days` | `ranges[]` with `metering_point_id`, `first_day`, `last_day`: at most 500 points and 100 days for each | for each point its days that have anything: `day`, `meter_id`, `reading_id?`, `values?`, `source?` (`file`, `hand`), `reason?`, `status_codes`, `offer?` with `reading_id` and `values`, and `checks[]` with `code`, `severity`, `data`, `answered` | | `periods` |
| `metering.quantities` | nothing | the [list](data-model.md#quantities) | | `ingestion`, `periods` |
| `metering.replace_meter` | `preview?`, `replacement_id`, `new_meter_id`, `metering_point_id`, `kind`, `last_day`, `opening_day`, `opening`, `opening_source`, `serial_number?`, `model?`, `reason` | both meters, as in `metering.points` | `metering.point`, `metering.last_day`, `metering.opening_day`, `metering.values`, `metering.serial_taken` | `periods` |
| `metering.take_back_replacement` | `preview?`, `replacement_id`, `reason` | the meter that is in use again, and the number of typed days that count no more | `metering.meter`, `metering.serial_taken` | `periods` |
| `metering.change_opening_day` | `meter_id`, `opening_day`, `reason` | the meter | `metering.meter`, `metering.opening_day` | `periods` |

- **An import asks twice.** `ingestion` first calls `metering.check` for all lines and judges the file as a whole with the refused and outside days of the answer ([order](ingestion.md#lines)); only then it calls `metering.accept`. If the meter was changed in between and `accept` takes no day at all, the import waits with `ingestion.days_outside`.
- **`accept` is the whole of what the file says.** A day for which this import had values and that is no longer among `days` gets a revision without values.
- **With `preview`** an operation checks everything, answers what it would answer, and stores nothing. The two requests of `periods` that end in `/preview` use it, so the rules for dates, readings and numbers stay in one place. `periods` adds which periods would end, begin or be lost.
- **`metering.days` gives daily values**, also where the file has running totals ([how](data-model.md#quantities)). A day that has nothing is not in the answer.

## Operations of periods

| Operation | Asked with | Answers | Faults | Called by |
| --- | --- | --- | --- | --- |
| `periods.close` | `period_id`, `request_id`, `fingerprint?` | the statement as below, with `serial_number` and `model` | `periods.period`, every [blocker](periods.md#closing) with its `data`, `periods.changed`, `periods.nothing_to_correct` | `journals` |
| `periods.statements` | `statement_ids`, or `period_ids` for the newest of each; `with_arrived?` | for each: `statement_id`, `period_id`, `version`, `rules_version`, `closed_at`, `content`, `outdated_since?`, `serial_number`, `model`; if asked, `arrived[]`: the days that this statement estimates and that have a file's or a typed value now | | `journals` |
| `periods.overview` | one of `first_month` and `last_month`, `period_ids`, `metering_point_ids` | `earliest_month?`, `running_month`, and for each period: `period_id`, `previous_period_id?` of the same meter, `building_id`, `metering_point_id`, `meter_id`, `first_day`, `last_day`, `month`, `state`, `statement_id?`, `outdated_since?`, `heat`, `estimated_heat`, `fingerprint?`, `blockers[]`, `needs_readings`, the numbers `missing`, `estimated`, `typed`, `suspicious`, `offers` | | `journals` |
| `periods.points` | `building_ids?` | for each point: `metering_point_id`, `building_id`, `name`, `resource`, `archived_at?`, and of its newest meter `serial_number`, `model`, `added_at` | | `journals` |

- **`request_id`** is the journal's id. The statement keeps it, so the same request finds the statement it made and answers with it.
- **`needs_readings`** is the second half of the group ["wait"](screens.md#the-month): none of the last 5 days up to today has a reading, and no supplier's heat is entered. `periods` answers it, because it knows the days.
- **`arrived`** is what the measure of [unsettled days](operations.md#measures-of-success) counts. It looks at the statement that is named, not at the newest one, because the newest may not have been sent.
- `fingerprint` is left out for a closed period without open corrections, since there is nothing to close.

`ingestion` and `journals` offer nothing to others.

## Changing a contract

The [rules](../adr/0002-contracts-and-events.md#decision) allow only additions. A new event, consumer or operation gets its row here in the same pull request, and `make spec-check` compares the tables with what the other documents name.
