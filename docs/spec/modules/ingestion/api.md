# ingestion: requests and errors

Summary: every request of `ingestion`, and what each error and each reason of a waiting file holds and says.
Read this when: you add or call a request of `ingestion`, or need an error code, a reason or its Russian text.

Conventions are in [API](../../system/api.md). `ingestion` offers no operation to other modules.

## Requests

| Request | Who | Does | Codes |
| --- | --- | --- | --- |
| `POST /ingestion/imports` | AK | a form with id, organisation and one file; 202 | `empty`, `too_large`, `too_many_files`, `accounts.organisation` |
| `GET /ingestion/imports?organisation_id=&state=&building_id=` | AKV | imports, newest first, and `waiting`: how many of the organisation wait | |
| `GET /ingestion/imports/{id}`; `GET /ingestion/imports/{id}/rows`; `GET /ingestion/imports/{id}/file` | AKV | state, reason, result with refused lines, name and version of the profile, name of the file, who uploaded it and when; its first 20 rows as a table, none if it can't be opened; the file as it came | `import` |
| `POST /ingestion/imports/{id}/retry` | AK | has it read again; with a pattern of dates if a keeper chose one; 202 | `import`, `date_pattern` |
| `POST /ingestion/imports/{id}/dropping` | AK | | `import`, `not_waiting` |
| `GET /ingestion/models` | U | names of models that a published profile reads, with the Russian texts of their status codes | |
| `GET /ingestion/changes?organisation_id=&building_id=&subject_id=&user_id=` | AKV | record of changes | |
| `GET /ingestion/device-models`; `POST /ingestion/device-models`; `PATCH /ingestion/device-models/{id}` | PA | all models; name, other names, resource | `model`, `name_taken` |
| `GET /ingestion/device-profiles`; `GET /ingestion/device-profiles/{id}`; `POST /ingestion/device-profiles`; `PUT /ingestion/device-profiles/{id}` | PA | versions with their use; a draft for a model and a name, from the last version if there is one; its definition | `profile`, `model`, `profile_field`, `profile_incomplete`, `published` |
| `POST /ingestion/device-profiles/{id}/samples`; `GET /ingestion/samples/{id}/rows`; `DELETE /ingestion/samples/{id}` | PA | a file; its first 50 rows as the reader gives them | `profile`, `sample`, `empty`, `too_large` |
| `POST /ingestion/device-profiles/{id}/trials` | PA | sample; gives what an import would | `profile`, `sample` |
| `POST /ingestion/device-profiles/{id}/publishing`; `POST /ingestion/device-profiles/{id}/withdrawing` | PA | | `profile`, `not_tried`, `profile_incomplete` |

## Errors

`ingestion.import`, `ingestion.profile`, `ingestion.model`, `ingestion.sample` (not found); `ingestion.too_many_files` (limit); `ingestion.empty`, `ingestion.too_large`, `ingestion.date_pattern`, `ingestion.profile_incomplete`, `ingestion.profile_field` with the field (invalid); `ingestion.not_tried`, `ingestion.published`, `ingestion.name_taken`, `ingestion.not_waiting` (conflict). The reasons of a waiting import are in [What an error says](#what-an-error-says).

### What an error holds

| Code | `data` |
| --- | --- |
| `ingestion.profile_incomplete` | `quantities[]` |
| `ingestion.profile_field` | `field` |
| `ingestion.name_taken` | `model` |

The reasons of a waiting file are no errors of a request; what they hold is in [The reason of a waiting file](data.md#the-reason-of-a-waiting-file).

### What an error says

The sentence on the page of the file. The button in quotes solves it; every such page also has "Прочитать снова" and "Файл не нужен". The texts have keys of their own, `waiting.<code>`, because `accounts.building_archived` says something else when it answers a request.

| Code | Text | Button |
| --- | --- | --- |
| `ingestion.unreadable` | Файл не открывается. Он повреждён, защищён паролем или это не таблица. Подходят CSV, XLS и XLSX. | "Файл не нужен" |
| `ingestion.no_profile` | Такой архив мы ещё не умеем читать. Напишите нам, какой это прибор: настройка займёт немного времени, файл останется здесь. | "Написать нам" |
| `ingestion.unknown_meter` | В файле прибор {model} № {serial}, а в организации его нет. | "Добавить прибор" |
| `ingestion.other_model` | В файле прибор {model}, а у прибора № {serial} записана модель {own}. | "Исправить модель" |
| `ingestion.two_profiles` | Файл читается двумя способами с разным результатом. Мы разберёмся; напишите нам, если срочно. | "Написать нам" |
| `ingestion.point_archived` | Ввод этого прибора в архиве. | "Открыть ввод" |
| `accounts.building_archived` | Дом этого прибора в архиве. | "Открыть дом" |
| `accounts.unit_locked` | Дом или прибор сверх оплаченного числа. Файл будет прочитан, как только место освободится. | "Подписка" |
| `ingestion.no_days` | В файле нет ни одной строки с датой. | "Файл не нужен" |
| `ingestion.date_order` | Непонятно, где день, а где месяц. Это {first_a} – {last_a} или {first_b} – {last_b}? | the two readings |
| `ingestion.not_daily` | На один день приходится много строк: похоже на почасовой архив. Выгрузите посуточный. | "Файл не нужен" |
| `ingestion.mostly_bad` | Больше половины строк не читается ({bad} из {all}). Проверьте, тот ли это файл, или напишите нам. | "Написать нам" |
| `ingestion.days_outside` | Все дни файла ({first} – {last}) раньше начала учёта или позже конца работы прибора {ended: ({from} – {to})}{in_use: (с {from})}. | "Исправить дату начала" |
| `ingestion.failed` | Не получилось прочитать файл из-за ошибки на нашей стороне. Мы её видим. | "Прочитать снова" |

A refused line: `bad_day` "Дата не читается: {text}"; `bad_number` "{column}: не число: {text}"; `no_value` "{column}: пусто"; `same_day_twice` "{day} есть в нескольких строках с разными значениями"; the others are the [checks](../metering/api.md#checks).

| Code | Text |
| --- | --- |
| `ingestion.empty`, `ingestion.too_large` | Файл пустой; Файл больше 20 МБ. |
| `ingestion.too_many_files` | Сегодня загружено уже 1000 файлов. Остальные можно загрузить завтра. |
| `ingestion.not_waiting` | Этот файл уже прочитан, убрать его нельзя. |
| `ingestion.date_pattern` | Выберите один из двух вариантов. |
| `ingestion.import`, `profile`, `model`, `sample` | Этого здесь нет или у вас нет доступа. |
| `ingestion.profile_incomplete` | Для журнала не хватает: {quantities}. |
| `ingestion.profile_field` | Поле «{field}»: такое значение не подходит. |
| `ingestion.not_tried` | Сначала проверьте эту версию на образце. |
| `ingestion.published` | Опубликованная версия не меняется. Создайте новую. |
| `ingestion.name_taken` | Это название уже есть у модели {model}. |
