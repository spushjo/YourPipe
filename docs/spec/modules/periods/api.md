# periods: requests, errors, operations

Summary: every request of `periods`, what each error and blocker holds and says, and what `journals` may ask.
Read this when: you add or call a request of `periods`, need an error code, a blocker or its Russian text, or call `periods` from `journals`.

Conventions are in [API](../../system/api.md), those of the operations in [Events and operations](../../system/events.md#how-to-read-the-tables).

## Requests

| Request | Who | Does | Codes |
| --- | --- | --- | --- |
| `GET /periods/periods?point_id=` | AKV | periods and gaps of a point, newest first, each with state and month | `metering.point` |
| `GET /periods/periods/{id}` | AKV | days, state, blockers, `supplier_heat` if one was entered, what differs since closing; `content` as a [statement](data.md#the-statement): a draft with its `fingerprint` while open, the newest statement once closed, and, with open corrections, also the draft of the next one with its `fingerprint` and `later_periods`: the closed periods after it that will then need a further journal | `period` |
| `GET /periods/corrections?organisation_id=` | AKV | every closed period of the organisation that has open corrections: its id, point, first and last day, month, and `days[]`, those that differ; for the [list of files](../../interface/other-pages.md#files) | |
| `GET /periods/statements/{id}` | AKV | a statement as it was frozen | `statement` |
| `PUT /periods/periods/{id}/end`; `DELETE /periods/periods/{id}/end` | AK | last day, reason; back to the closing date | `period`, `closed`, `end` |
| `POST /periods/periods/{id}/split`; `DELETE /periods/periods/{id}/split` | AK | id of the second part, its first day, reason; joins it with the part before | `period`, `closed`, `split_day`, `end` |
| `POST /periods/causes`; `POST /periods/causes/preview` | AK | point, cause, note, and for each day an id; for the days and a cause: correction and heat of each period concerned as they would be | `metering.point`, `cause_not_needed` |
| `POST /periods/supplier-heats`; `DELETE /periods/supplier-heats/{id}` | AK | id, period, heat, document; takes it back | `period`, `not_over`, `supplier_heat_not_needed` |
| `GET /periods/closing-days?organisation_id=` | AKV | the closing day of each building | |
| `GET /periods/closing-days/{building_id}`; `PUT /periods/closing-days/{building_id}`; `POST /periods/closing-days/{building_id}/preview` | AKV; A | day; what the next periods would be, and whether moves and splits are lost | `accounts.building`, `closing_day`, `end` |
| `POST /periods/meter-replacements`; `POST /periods/meter-replacements/preview` | AK | ids, point, kind, last day, opening day and readings, source, serial number and model, reason; what would follow | `metering.point`, `closed_after`, `metering.last_day`, `metering.opening_day`, `metering.values`, `metering.serial_taken` |
| `POST /periods/meter-replacements/{id}/taking-back`; `POST /periods/meter-replacements/{id}/taking-back/preview` | AK | reason; the moves and splits that would be lost, and the number of typed days that would not count any more | `metering.meter`, `closed_after` |
| `PUT /periods/meters/{id}/opening-day` | AK | day, reason | `metering.meter`, `closed`, `metering.opening_day` |
| `POST /periods/activity` | AK | organisation, the period if the page is about one, and the browser's random number of today; for the [measure of working time](../../operations/monitoring.md#measures-of-success) | |
| `GET /periods/changes?organisation_id=&building_id=&subject_id=&user_id=` | AKV | record of changes | |

A blocker is `{"code", "days", "reason", "subject_id", "data"}` ([contents](#what-an-error-holds)): the days it concerns, for `supplier_heat` [its reason](calculation.md#when-a-person-must-enter-the-suppliers-heat), and the period, journal or import that has to be opened to settle it.

## Errors

Beside the blockers: `periods.period`, `periods.statement` (not found); `periods.closed`, `periods.changed`, `periods.nothing_to_correct`, `periods.closed_after`, `periods.supplier_heat_not_needed` (conflict); `periods.end`, `periods.split_day`, `periods.cause_not_needed`, `periods.closing_day` (invalid). Blockers are of the kind `conflict`.

### What an error holds

A [blocker](closing.md#closing) has `code`, `days[]`, `reason?`, `subject_id?` and `data?`, both in the list on the page and as the `data` of the error when closing is refused:

| Code | `subject_id` | `data` |
| --- | --- | --- |
| `periods.not_over` | | `last_day` |
| `periods.earlier_open`, `periods.earlier_correction`, `periods.earlier_choice` | the period before | `period`: `month`, `first_day`, `last_day` |
| `periods.causes`, `periods.choices`, `periods.unanswered_checks` | | `n`, the number of `days` |
| `periods.supplier_heat` | | its `reason` is `missing`, `failed`, `nothing_to_repeat` or `no_hours` |
| `journals.earlier_unsent`, `journals.earlier_returned` | the journal concerned | `period`, as above, with its `period_id` |

| Code | `data` | Variants |
| --- | --- | --- |
| `periods.changed` | `fingerprint?`: the one of now | |
| `periods.end` | `from`, `to`: the first and last day that would do, only for `range` | `range`; `none`: no day would do, or undoing breaks the limit; `meter`: the period ends with its meter; `closing_day`: a new closing day while an end is moved too far |
| `periods.split_day` | `from`, `to`, only for `range` | `range`; `none`: the period has one day |

### What an error says

What keeps a period from being closed, in the list on its page:

| Code | Text | Button |
| --- | --- | --- |
| `periods.not_over` | Период закончится {last_day}. | |
| `periods.earlier_open` | Сначала закройте период {period}. | "Открыть" |
| `periods.earlier_correction` | В прошлом периоде показания изменились после закрытия. | "Открыть" |
| `periods.earlier_choice` | В прошлом периоде нужно выбрать между введённым и файлом. | "Открыть" |
| `periods.causes` | Назовите причину потери часов: {n} день \| {n} дня \| {n} дней. | "Назвать причину" |
| `periods.choices` | Введённое вручную отличается от файла: {n} день \| {n} дня \| {n} дней. | "Выбрать" |
| `periods.unanswered_checks` | Проверьте значения: {n} день \| {n} дня \| {n} дней. | "Проверить" |
| `periods.supplier_heat`, `missing` | Больше 15 дней без показаний. Загрузите архив прибора или введите тепло, которое рассчитал поставщик. | "Загрузить", "Ввести" |
| … `failed` | Прибор отказывал больше 15 дней. Введите тепло, которое рассчитал поставщик. | "Ввести" |
| … `nothing_to_repeat` | Показаний нет, и перед ними нет дня, который можно повторить. Загрузите архив, введите эти дни или тепло, которое рассчитал поставщик. | "Загрузить", "Ввести" |
| … `no_hours` | Прибор не работал весь период, рассчитать потери не из чего. Введите тепло, которое рассчитал поставщик. | "Ввести" |
| `journals.earlier_unsent` | Исправленный журнал за {period} ещё не отправлен. | "Открыть" |
| `journals.earlier_returned` | Поставщик вернул журнал за {period}. | "Открыть" |

| Code | Text |
| --- | --- |
| `periods.closed` | Период закрыт, это изменить нельзя. |
| `periods.changed` | Пока вы смотрели, цифры изменились. Проверьте новые. |
| `periods.nothing_to_correct` | Исправлять нечего: показания те же. |
| `periods.closed_after` | После этой даты уже есть закрытые периоды. |
| `periods.supplier_heat_not_needed` | Показаний хватает, расчёт поставщика не нужен. |
| `periods.end`, `range` | Период и следующий за ним могут длиться от 1 до 34 дней. Подходит дата с {from} по {to}. |
| `periods.end`, `none` | Так сделать нельзя: период и следующий за ним должны длиться от 1 до 34 дней. |
| `periods.end`, `meter` | Период заканчивается вместе с прибором, перенести его конец нельзя. |
| `periods.end`, `closing_day` | Сначала верните на место перенесённый конец текущего периода: иначе следующий будет длиннее 34 дней. |
| `periods.split_day`, `none` | В периоде один день, разделить его нельзя. |
| `periods.split_day`, `range` | Вторая часть должна начинаться не раньше {from} и не позже {to}. |
| `periods.cause_not_needed` | В этот день потеряно не больше часа, причина не нужна. |
| `periods.closing_day` | Выберите день от 1 до 28 или последний день месяца. |
| `periods.period`, `periods.statement` | Этого здесь нет или у вас нет доступа. |

## Operations for other modules

| Operation | Asked with | Answers | Faults | Called by |
| --- | --- | --- | --- | --- |
| `periods.close` | `period_id`, `request_id`, `fingerprint?` | the statement as below, with `serial_number` and `model` | `periods.period`, every [blocker](closing.md#closing) with its `data`, `periods.changed`, `periods.nothing_to_correct` | `journals` |
| `periods.statements` | `statement_ids`, or `period_ids` for the newest of each; `with_arrived?` | for each: `statement_id`, `period_id`, `version`, `rules_version`, `closed_at`, `content`, `outdated_since?`, `serial_number`, `model`; if asked, `arrived[]`: the days that this statement estimates and that have a file's or a typed value now | | `journals` |
| `periods.overview` | one of `first_month` and `last_month`, `period_ids`, `metering_point_ids` | `earliest_month?`, `running_month`, and for each period: `period_id`, `previous_period_id?` of the same meter, `building_id`, `metering_point_id`, `meter_id`, `first_day`, `last_day`, `month`, `state`, `statement_id?`, `outdated_since?`, `heat`, `estimated_heat`, `fingerprint?`, `blockers[]`, `needs_readings`, the numbers `missing`, `estimated`, `typed`, `suspicious`, `offers` | | `journals` |
| `periods.points` | `building_ids?` | for each point: `metering_point_id`, `building_id`, `name`, `resource`, `archived_at?`, and of its newest meter `serial_number`, `model`, `added_at` | | `journals` |

- **`request_id`** is the journal's id. The statement keeps it, so the same request finds the statement it made and answers with it.
- **`needs_readings`** is the second half of the group ["wait"](../../interface/month.md#the-page-of-the-month): none of the last 5 days up to today has a reading, and no supplier's heat is entered. `periods` answers it, because it knows the days.
- **`arrived`** is what the measure of [unsettled days](../../operations/monitoring.md#measures-of-success) counts. It looks at the statement that is named, not at the newest one, because the newest may not have been sent.
- `fingerprint` is left out for a closed period without open corrections, since there is nothing to close.

### What the operations decide

Only `journals` asks. `periods.points` passes on what `metering` says, so that `journals` can ask for the settings of a point without calling a third module.
