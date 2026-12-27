# Record of changes

Summary: which actions of all modules are recorded, with which fields, the sentence for each, and the list of what support has opened.
Read this when: you build something that a person can change, in any module.

All wording is my own choice.

## What is recorded

Every change by a person is recorded by the module that makes it, in the same transaction ([fields](#fields)). Any member reads the record. It is kept as long as the organisation's data (D-24), and nobody can change it.

| Module | Actions |
| --- | --- |
| `accounts` | `organisation_created`, `organisation_changed`, `organisation_closed`, `member_invited`, `invitation_withdrawn`, `member_joined`, `role_changed`, `member_removed`, `building_added`, `building_changed`, `building_archived`, `building_restored`, `support_opened`, `support_ended`, `subscription_changed` (which subscription covers it), `unit_locked`, `unit_unlocked`, `export_requested` |
| `metering` | `meter_added`, `meter_changed`, `meter_replaced`, `meter_reset`, `point_renamed`, `point_archived`, `point_restored`, `day_entered`, `day_taken_back`, `day_chosen`, `check_answered` |
| `ingestion` | `file_uploaded`, `import_retried` (also with another order of the date), `import_dropped` |
| `periods` | `closing_day_set`, `replacement_taken_back`, `opening_day_changed`, `end_moved`, `end_moved_back`, `period_split`, `split_removed`, `cause_named`, `supplier_heat_entered`, `supplier_heat_removed`, `period_closed`, `correction_found` (by the platform) |
| `journals` | `supplier_changed` (added, renamed, archived, another template), `building_supplier_set` (supplier and due day), `requisite_changed`, `journal_made`, `journal_sent`, `journal_accepted`, `journal_returned`, `mark_taken_back`, `old_journal_added`, `old_journal_hidden` |

The `action` in the table is the module's name, a full stop and this word: `periods.end_moved`. `member_invited` keeps the role and no address, because an [address is erased](users.md#personal-data) and a record is not. Reading and downloading by members is not recorded; by support it is. Payments are their own record. What a platform administrator changes in profiles, templates and prices is visible in their versions, each with person and time.

## Fields

Each module keeps its own, written in the transaction of the change: `accounts_change`, `metering_change`, `ingestion_change`, `periods_change`, `journals_change`. A record sent to `accounts` by a call would be lost when the process dies between the two, and would stand where the change does not.

All five have `action text` (a code such as `periods.end_moved`), `subject text` and `subject_id uuid` (what was changed), `building_id uuid?` (so that a building's history is one query), `reason text?`, `was jsonb?` and `is jsonb?`. Which actions are recorded is in [What is recorded](#what-is-recorded).

## Before and after

`was` and `is` hold the fields that changed, under their names in the data model, and only those; for something new there is no `was`, for something that is gone no `is`. An id of another thing stands beside the name it had at that moment (`supplier_id` and `supplier`), because the name may change later. Whatever the [sentence](#sentences) needs beyond that stands in `is` under the name it has there in braces.

## Sentences

One line for each [action](#what-is-recorded): when, who ("платформа" if nobody did it), and this sentence. A reason follows as "Причина: {reason}". A click shows before and after in full.

| Action | Sentence |
| --- | --- |
| `accounts.organisation_created`; `organisation_changed`; `organisation_closed` | Организация создана; {field}: {was} → {is}; Организация закрыта |
| `accounts.member_invited`; `invitation_withdrawn` | Отправлено приглашение: {role}; Приглашение отозвано: {role} |
| `accounts.member_joined`; `role_changed`; `member_removed` | Новый участник: {name}, {role}; Роль: {name}, {was} → {is}; Доступ прекращён: {name} |
| `accounts.building_added`; `building_changed`; `building_archived`; `building_restored` | Добавлен дом: {address}; Дом: {was} → {is}; Дом в архиве: {address}; Дом возвращён из архива: {address} |
| `accounts.support_opened`; `support_ended` | Доступ для поддержки открыт до {date}: {note}; Доступ для поддержки закрыт |
| `accounts.subscription_changed` | {payer: Подписку оплачивает {payer}}{none: Организация осталась без подписки} |
| `accounts.unit_locked`; `unit_unlocked` | Сверх оплаченного числа, только просмотр: {address}{points: , {n} ввод \| , {n} ввода \| , {n} вводов}; Снова доступно: {address} with the same end. `accounts` doesn't know the names of points; the building's page shows which ones |
| `accounts.export_requested` | Запрошена полная выгрузка |
| `metering.meter_added`; `meter_changed` | Добавлен прибор {model} № {serial}, ввод «{point}», показания на {day}; Прибор № {serial}, {field}: {was} → {is} |
| `metering.meter_replaced`; `meter_reset` | Прибор заменён: № {old} до {last_day}, № {new} с {first_day}; Прибор № {serial} начал счёт заново: до {last_day}, затем с {first_day} |
| `metering.point_renamed`; `point_archived`; `point_restored` | Ввод: {was} → {is}; Ввод «{point}» в архиве; Ввод «{point}» возвращён из архива |
| `metering.day_entered`; `day_taken_back`; `day_chosen` | {day}: введено вручную; {day}: введённое убрано; {day}: {typed: оставлено введённое}{file: взято из файла} |
| `metering.check_answered` | {day}: значение подтверждено. {note} |
| `ingestion.file_uploaded`; `import_retried`; `import_dropped` | Загружен файл «{name}»; Файл «{name}» прочитан снова{dates: , даты {first} – {last}}; Файл «{name}» не нужен |
| `periods.closing_day_set` | Последний день периода: {was} → {is} |
| `periods.replacement_taken_back`; `opening_day_changed` | Замена прибора отменена: снова № {serial}; День показаний на начало: {was} → {is} |
| `periods.end_moved`; `end_moved_back` | Конец периода {period}: {was} → {is}; Конец периода {period} снова {is} |
| `periods.period_split`; `split_removed` | Период {period} разделён с {day}; Части периода {period} соединены |
| `periods.cause_named` | {days}: {cause} |
| `periods.supplier_heat_entered`; `supplier_heat_removed` | Тепло за {period} рассчитано поставщиком: {heat} Гкал, {document}; Расчёт поставщика за {period} убран |
| `periods.period_closed`; `correction_found` | Период {period} закрыт{again: ещё раз}: {heat} Гкал; Показания изменились после закрытия: {period} |
| `journals.supplier_changed`; `building_supplier_set` | Поставщик «{name}»: {what}; Поставщик дома: {was} → {is}, срок: {due_day} |
| `journals.requisite_changed` | {label}: {was} → {is} |
| `journals.journal_made` | Журнал за {period}{number: , исправленный № {number}} |
| `journals.journal_sent`; `journal_accepted`; `journal_returned` | Журнал за {period} передан {day}; … принят {day}; … возвращён {day} |
| `journals.mark_taken_back` | Журнал за {period}: отметка «{state}» снята |
| `journals.old_journal_added`; `old_journal_hidden` | Загружен старый журнал «{name}»; Старый журнал «{name}» скрыт |

`{field}` and the names beside before and after are these words. If one step changes several fields, the parts follow each other with "; ". Quantities have the names of the form (Q, V1, t1 …), days and numbers their usual format, a missing value is "–".

| Of | Words |
| --- | --- |
| organisation, building | "название", "часовой пояс", "адрес", "последний день периода" ("последний день месяца" for 31) |
| point, meter | "ввод", "номер прибора", "модель", "день показаний на начало", "показания на начало", "где сняты", "последний день", "причина" |
| supplier `{what}` | "добавлен", "новое название «{is}»", "форма «{template}»", "в архиве" |
| supplier of a building | "поставщик", "срок" |
| period, journal | "первый день", "последний день", "причина потери часов", "тепло от поставщика", "документ", "отметка" |
| member | "роль" |

## Where support has been

One line for each use: when, who, the part of the platform, and "открыто" or "скачано", with a link if the object has a page. The part follows from the module of the request: "Организация и дома" (`accounts`), "Показания" (`metering`), "Файлы" (`ingestion`), "Периоды" (`periods`), "Журналы" (`journals`). Entering and leaving are "вход" and "выход".
