# metering: requests, errors, operations

Summary: every request of `metering`, what each error and check holds and says, and what the other modules may ask.
Read this when: you add or call a request of `metering`, need an error code or its Russian text, or call `metering` from another module.

Conventions are in [API](../../system/api.md), those of the operations in [Events and operations](../../system/events.md#how-to-read-the-tables).

## Requests

| Request | Who | Does | Codes |
| --- | --- | --- | --- |
| `GET /metering/quantities` | U | the list | |
| `GET /metering/points?building_id=` or `?organisation_id=` | AKV | points with all their meters and gaps; a meter that began by a replacement has its `replacement_id` | |
| `POST /metering/points` | AK | ids of point and meter, building, name, resource (heat if left out), serial number, model, opening day and readings, source | `serial_taken`, `name_taken`, `too_many_points`, `opening_day`, `values`, `accounts.unit_limit`, `accounts.no_subscription`, `accounts.building` |
| `PATCH /metering/points/{id}`; `POST /metering/points/{id}/archiving`; `POST /metering/points/{id}/restoring` | AK | name | `point`, `name_taken`, `serial_taken`, `too_many_points`, `accounts.unit_limit`, `accounts.no_subscription` |
| `PATCH /metering/meters/{id}`; `POST /metering/meters/{id}/preview` | AK | serial number, model, opening readings, source; reason; how many days from files would go with a corrected number, and the first of them: every closed period from that day on is named in the dialog | `meter`, `serial_taken`, `values` |
| `GET /metering/points/{id}/days?from=&to=` | AKV | each day: the values that count, source, offer, checks; at most 100 days | `point` |
| `GET /metering/points/{id}/days/{day}` | AKV | all revisions of a day, newest first, with their origin; which counts and why; the open offer; checks with their answers | `point` |
| `GET /metering/readings/{id}` | AKV | one revision with its origin: import and line, or person, moment and reason. File name and uploader come with `GET /ingestion/imports/{id}` | `reading` |
| `POST /metering/readings` | AK | id, point, day, values, reason, `seen` | `point`, `point_archived`, `day_outside`, `day_in_future`, `values`, `day_changed` |
| `POST /metering/readings/{id}/taking-back` | AK | id, reason, `seen`; the typed value that counts goes | `reading`, `not_typed`, `day_changed` |
| `POST /metering/choices` | AK | id, the reading that is chosen, `seen` | `reading`, `no_offer`, `day_changed` |
| `POST /metering/check-answers` | AK | id, reading, check, note | `reading`, `no_check` |
| `GET /metering/changes?organisation_id=&building_id=&subject_id=&user_id=` | AKV | record of changes | |

`seen` is the id of the newest revision of the day that the user had before them, left out if there was none ([why](readings.md#which-value-counts)).

## Errors

`metering.meter`, `metering.point`, `metering.reading` (not found); `metering.serial_taken`, `metering.name_taken`, `metering.point_archived`, `metering.day_changed`, `metering.no_offer` when there is nothing to choose, `metering.not_typed` when no typed value counts, `metering.no_check` when the day has no such question (conflict); `metering.too_many_points` (limit); `metering.opening_day`, `metering.last_day`, `metering.day_outside`, `metering.day_in_future`, `metering.values` with the check's code and the field (invalid). A text that is missing or too long is `platform.invalid` with its field, as [everywhere](../../system/api.md#conventions).

### What an error holds

| Code | `data` |
| --- | --- |
| `metering.serial_taken` | `address`, `point`, `metering_point_id`, `building_id` |
| `metering.name_taken` | `name` |
| `metering.opening_day`, `metering.last_day` | `from`, `to` |
| `metering.day_outside` | `day` |
| `metering.values` | `check`: the code of the check; `field`; and the names below |
| `metering.day_changed` | `reading_id`: the newest revision |

A check has the same names whether it refuses a typed day, stands at a day, or at a line of a file:

| Check | `data` |
| --- | --- |
| `hours_range` | `hours` |
| `negative`, `temperature_range` | `quantity`, `value` |
| `future_day`, `repeated_day` | `day` |
| `heat_mismatch` | `heat`, `computed` |
| `return_above_supply` | `return`, `supply` |
| `total_restarted` | `quantity`, `before`, `value` |
| `supply_above_return` | `percent`, rounded to one decimal |
| `heat_without_hours`, `colder_supply` | none |

### What an error says

| Code | Text |
| --- | --- |
| `metering.serial_taken` | Прибор с этим номером уже есть: {address}, {point}. |
| `metering.name_taken` | В этом доме уже есть ввод «{name}». |
| `metering.point_archived` | Ввод в архиве. Верните его, чтобы вносить изменения. |
| `metering.opening_day` | Дата показаний должна быть не раньше {from} и не позже {to}. |
| `metering.last_day` | Последний день старого прибора должен быть не раньше {from} и не позже {to}. |
| `metering.day_outside` | {day} этот прибор здесь не работал. |
| `metering.day_in_future` | Этот день ещё не наступил. |
| `metering.values` | the sentence of the check, below |
| `metering.day_changed` | Пока вы смотрели, у этого дня появились другие значения. Проверьте их. |
| `metering.too_many_points` | В доме уже 50 вводов, больше добавить нельзя. |
| `metering.no_offer` | По этому дню выбор уже сделан. |
| `metering.not_typed` | За этот день ничего не введено вручную. |
| `metering.no_check` | Этот вопрос уже снят: значения изменились. |
| `metering.meter`, `point`, `reading` | Этого здесь нет или у вас нет доступа. |

#### Checks

| Code | At the day |
| --- | --- |
| `hours_range` | Наработка {hours} ч: в сутках от 0 до 24. |
| `negative` | {quantity}: отрицательное значение {value}. |
| `temperature_range` | {quantity}: {value} °C. Ожидается от 0 до 150. |
| `future_day` | Дата {day} позже дня загрузки. Проверьте часы прибора и порядок дня и месяца. |
| `heat_mismatch` | Тепло {heat} Гкал, а по объёму и температурам выходит {computed}. |
| `return_above_supply` | В обратке {return} м³, больше, чем в подаче: {supply} м³. |
| `heat_without_hours` | Прибор не работал, но тепло или объём не равны нулю. |
| `total_restarted` | Накопленные показания уменьшились: {before} → {value}. Прибор сброшен или заменён? |
| `repeated_day` | Все значения совпадают с {day}. |
| `supply_above_return` | В обратке меньше, чем в подаче, на {percent} %. Возможна утечка или разбор воды. |
| `colder_supply` | Подача холоднее обратки. |

## Operations for other modules

| Operation | Asked with | Answers | Faults | Called by |
| --- | --- | --- | --- | --- |
| `metering.find_meter` | `serial_numbers` | for each number its meters: `meter_id`, `device_id`, `metering_point_id`, `point_archived`, `building_id`, `serial_number`, `model`, `opening_day`, `last_day?`, `in_use`. Rows that were taken back are left out | | `ingestion` |
| `metering.check` | `days[]` with `day`, `line?`, `values`; `resource`; `uploaded_on`; `metering_point_id?` and `device_id?` | for each day: `outside`, if a point is named; and its checks with `code`, `severity`, `data`. The day before the first one is taken from the point, if one is named | `metering.point` | `ingestion` |
| `metering.accept` | `import_id`, `metering_point_id`, `device_id`, `uploaded_at`, `days[]` with `day`, `line`, `values`, `status_codes` | the numbers `new`, `changed`, `same`, `older`, `offered`, `outside`, `to_check`; `refused[]` with `line`, `day`, `code`, `data`; `first_day?`, `last_day?` of what was taken | `metering.point`, `metering.point_archived` | `ingestion` |
| `metering.points` | one of `building_ids`, `metering_point_ids`, or neither for all | for each: `metering_point_id`, `building_id`, `name`, `resource`, `archived_at?`, and `meters[]`, oldest first, with `meter_id`, `device_id`, `serial_number`, `model`, `opening_day`, `opening`, `opening_source`, `last_day?`, `in_use`, `replacement_id?`, `added_at` | | `periods`, `ingestion` |
| `metering.days` | `ranges[]` with `metering_point_id`, `first_day`, `last_day`: at most 500 points and 100 days for each | for each point its days that have anything: `day`, `meter_id`, `reading_id?`, `values?`, `source?` (`file`, `hand`), `reason?`, `status_codes`, `offer?` with `reading_id` and `values`, and `checks[]` with `code`, `severity`, `data`, `answered` | | `periods` |
| `metering.quantities` | nothing | the [list](../../system/data.md#quantities) | | `ingestion`, `periods` |
| `metering.replace_meter` | `preview?`, `replacement_id`, `new_meter_id`, `metering_point_id`, `kind`, `last_day`, `opening_day`, `opening`, `opening_source`, `serial_number?`, `model?`, `reason` | both meters, as in `metering.points` | `metering.point`, `metering.last_day`, `metering.opening_day`, `metering.values`, `metering.serial_taken` | `periods` |
| `metering.take_back_replacement` | `preview?`, `replacement_id`, `reason` | the meter that is in use again, and the number of typed days that count no more | `metering.meter`, `metering.serial_taken` | `periods` |
| `metering.change_opening_day` | `meter_id`, `opening_day`, `reason` | the meter | `metering.meter`, `metering.opening_day` | `periods` |

- **An import asks twice.** `ingestion` first calls `metering.check` for all lines and judges the file as a whole with the refused and outside days of the answer ([order](../ingestion/files.md#lines)); only then it calls `metering.accept`. If the meter was changed in between and `accept` takes no day at all, the import waits with `ingestion.days_outside`.
- **`accept` is the whole of what the file says.** A day for which this import had values and that is no longer among `days` gets a revision without values.
- **With `preview`** an operation checks everything, answers what it would answer, and stores nothing. The two requests of `periods` that end in `/preview` use it, so the rules for dates, readings and numbers stay in one place. `periods` adds which periods would end, begin or be lost.
- **`metering.days` gives daily values**, also where the file has running totals ([how](../../system/data.md#quantities)). A day that has nothing is not in the answer.

### What the operations decide

`metering.accept` may be repeated and takes the days of one import for one point as the whole of what this file says; in its numbers, "changed" also counts days that the file has no more, "the same" also a value that was turned down before.

A day of a file that is no [day of the device](meters.md#replacing-or-resetting-a-meter) at this point (on or before the opening day, in a gap, after the last day) is not stored. The import says how many there were. If the opening day is corrected later, the import can be [read again](../ingestion/files.md#reading-an-import-again).
