# Events and operations

Summary: every event with its fields, publisher and consumers, every consumer with what it does and in which order, and how to read the operations of the modules.
Read this when: you publish or consume an event, add an operation, or need to know what happens in the other modules after yours has changed something.

How calls and events work is in [ADR-0002](../../adr/0002-contracts-and-events.md) and [the path of an event](architecture.md#the-path-of-an-event). The operations are written with the code that offers them. Where no source is named the choice is mine. Events and consumers are a proposal for whoever builds [the month](../month.md), whose rules count: a real reading in place of an estimate is settled by a line in the next journal and finds no correction (D-41). For messages and mails [What people are told](../told-unasked.md) counts: two modules know what belongs in the one mail of a morning, and it may go neither twice nor without what one of them knows.

## How to read the tables

- Every event and every operation that is about an organisation has `organisation_id`; it is not repeated in the tables. The scope must hold this organisation, otherwise the answer is `accounts.organisation`.
- The names in the tables are those in the code. A field marked `?` may be missing. Values are decimal strings and days are dates, as in the [API](api.md#conventions).
- An id that isn't found is left out of an answer that lists several, and is the fault `not_found` where the operation is about one.
- **Repeating:** an operation that changes something carries the id of what it makes, or sets a state that is the same the second time. The second call answers like the first.
- **Who may:** an operation doesn't look at roles. The route in front of it has [narrowed the scope](../../adr/0007-users-and-organisations.md#decision), or it is background work for one organisation.
- Every operation can also fail with `platform.unavailable` and `platform.internal`.

## Where the operations are

| Module | Offers | Asked by |
| --- | --- | --- |
| `accounts` | who is asking, buildings, whether something may be changed, units, names, messages, the full download | all |
| `metering` | meters, checks, accepting readings, the days of a point, replacing a meter | `ingestion`, `periods` |
| `periods` | closing, statements, the overview of a month, points | `journals` |

`ingestion` and `journals` offer nothing to others.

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
| `periods.correction_found.v1` | `period_id` | a closed period [needs a corrected journal](../month.md#readings-that-arrive-after-sending), and didn't before | `journals.notices` |
| `periods.correction_settled.v1` | `period_id` | such a period differs no more: it was closed again, or the change was undone | `journals.notices` |
| `journals.journal_requested.v1` | `journal_id`, `period_id`, `month`: the one its period is named after | a journal was ordered | `journals.make`, `journals.notices`, `accounts.trial` |
| `journals.journal_marked.v1` | `journal_id`, `period_id` | a person set or took back a mark: sent, accepted, returned | `journals.notices`, `journals.measure` |

An event tells that something changed and not what holds now: a consumer asks for that. So an event that comes late, or after the opposite has happened, does no harm.

An archived building or point publishes nothing to `periods.begin` or `ingestion.import`: both ask for the state when they have work to do.

## Consumers

Within one consumer, the events of an organisation are handled one after another in the order in which they were published. Between two consumers there is no order, so none may rely on another having run. "Effect" is what `Finish` writes, with the key that makes a second delivery harmless.

| Consumer | Does | Effect and its key |
| --- | --- | --- |
| `accounts.daily` | deletes exports whose time is over, invitations 30 days after they ended, and cleared messages; clears `support_opened` once the access has ended and `export_ready` once the file is gone; sends the mail of the morning; for a closed organisation, 30 days before `remove_after`, the last reminder | deleted rows; mails by their `key` |
| `accounts.notices` | on `coverage_changed`: the message and mail to the administrators, or for `covered` the clearing of the last one, and the record `subscription_changed` if the payer is another one or none. On `units_changed`: the records `unit_locked` and `unit_unlocked`, one for each building concerned. The timer `accounts.payments` can do neither itself, because it sees [no organisation](../../adr/0008-work-at-a-set-time.md#decision) | messages by kind and day; records under an id made from the event's id, and for units the building's |
| `accounts.export`, `metering.export`, `ingestion.export`, `periods.export`, `journals.export` | hands over the files of its module for the [full download](../leaving.md#the-full-download) | files by export and path |
| `accounts.trial` | ends [the trial](../paying-and-leaving.md#the-trial) with the first journal of a second month | the trial's last day, set once |
| `ingestion.import` | on `import_received`: [reads the file](../new-meter.md#which-profile-and-which-meter). On `meter_added`, `meter_changed`, `meter_replaced`, `point_restored`, `building_restored`, `units_changed`: publishes `import_received` for each waiting import that this may help, found by [reason and serial number](#which-waiting-files-an-event-takes-up). On `meter_changed` with `files_removed`: also for each accepted import of this device. On `organisation_closed`: drops what waits | the import's new state, only while it is still the one that was read |
| `periods.begin` | makes the [periods that should exist](../hard-months.md#which-days-a-period-has): on `day_started` for all points of the organisation, otherwise for the points concerned. Does nothing for a closed organisation | periods by meter and first day |
| `periods.settle` | compares closed periods with what holds now ([rule](../month.md#readings-that-arrive-after-sending)): on `period_closed` this one and the next of the same meter; otherwise those from the first day concerned on | corrections by statement, kind, day and `key`; `outdated_since` |
| `periods.remind` | on `day_started`: a message `readings_missing` for each period of an active point that has ended, is open and [lacks days at its end](../told-unasked.md#messages-and-the-mail-of-the-morning). On `periods_changed`: clears those of all periods named, because their day is the last day; one that is due again comes the next morning. On `readings_accepted`, `period_closed`, `building_archived`, `point_archived`: clears those whose cause is gone | messages by kind, period and last day |
| `periods.measure`, `journals.measure` | the [measures of success](../operations/monitoring.md#measures-of-success) | rows by organisation, month, name and period |
| `journals.make` | [makes both files](../month.md#closing) | files by journal and format, and the mark `ready` or `failed`, only while the journal has no mark |
| `journals.notices` | on `day_started`: the [reminder before the date](../told-unasked.md#the-reminder-before-the-date). On `correction_found`: a message, and a line in the next mail if a journal of the period was sent and that mark was not taken back. On `journal_marked`: a message for `returned`, except to whoever marked it; clears `journals_due` once the newest journal is sent, and `journal_returned` once it is not returned any more. On `journal_requested`: clears `journal_returned`. On `correction_settled`: clears `correction_found`. On `building_archived`, `point_archived`: clears `journals_due` of these places; on `periods_changed`: of the periods that were removed | messages by kind, period and day |

- A consumer that is told of its last attempt (`Delivery.Last`) writes the failure where a person looks for it: `ingestion.import` and `journals.make` into their record, the five for the full download into the export. For the others the event is [parked](../operations/monitoring.md#what-wakes-a-person-up), and nothing else waits for it.
- A consumer that needs today's date takes `day` from the event. After an outage it so works with the day the event was made for, and the next one follows.
- `accounts.day`, `accounts.mail`, `accounts.payments` and `accounts.clean` are [timers](../../adr/0008-work-at-a-set-time.md), not consumers.

### News about the subscription

`day` is the day of the news in the subscription's time zone, or in the organisation's once it has none. `payer_id` is who paid until now, `new_payer_id` who pays from now on; the texts name them.

| `news` | When | `until` | Payers |
| --- | --- | --- | --- |
| `overdue` | the day after the paid date, if nothing was paid | the last day on which everything works | `payer_id` |
| `lapsed` | the first day of [reading only](../paying-and-leaving.md#until-when-everything-works) | | `payer_id`, missing if there is no subscription |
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

An import that still can't be read goes back to waiting with the reason of now. Serial numbers are compared [without regard to case](../buildings-and-meters.md#the-place-and-the-device).

## Changing a contract

The [rules](../../adr/0002-contracts-and-events.md#decision) allow only additions. A new event, consumer or operation gets its row here in the same pull request, and `make spec-check` compares the tables with what the other documents name.
