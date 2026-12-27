# Messages, record of changes and full download

Summary: the Russian texts that leave the page or stay for years: messages and mail, the record of changes, the list of what support has opened, and the names and columns inside the full download.
Read this when: you add a kind of message or mail, an action to the record of changes, or a file to the full download.

How the interface speaks and what `{…}` means is in [screens-texts.md](screens-texts.md#how-it-speaks). Who gets which message, and when, is in [accounts.md](accounts.md#what-people-are-told). All wording is my own choice.

## Messages and mail

The bell shows the subject as one line. A mail has the subject, the text, one link, and at the end: "Это письмо отправил {product}. Письма о работе отключаются на странице «Участники»." The second sentence is only in mails about work. Links lead to the page named in the last column.

| Kind | Subject | Text | Link |
| --- | --- | --- | --- |
| `journals_due` | Скоро срок журналов: {n} дом \| {n} дома \| {n} домов | {address}, срок {date}: {state}. (one line for each; the state follows from the [group](screens.md#the-month): "нет показаний", "нужно решение", "можно закрыть", "ждёт прошлый месяц", "не отправлен", and "возвращён" for a returned one) | the month |
| `readings_missing` | Нет показаний за {month}: {n} дом \| {n} дома \| {n} домов | За период не пришло ни одного показания: {addresses}. Загрузите архив прибора. | the month |
| `correction_found` | Показания изменились после закрытия: {n} дом \| {n} дома \| {n} домов | {address}, {period}: пришли другие показания. Закройте период заново и передайте исправленный журнал. | the period, or the month |
| `journal_returned` | Поставщик вернул журнал: {address} | {period}. Причина: {reason}. | the period |
| `support_opened` | Открыт доступ для поддержки | {name} открывает доступ до {date}. Причина: {note}. Каждое действие видно в разделе «Поддержка». | the list of uses |
| `export_ready` | Выгрузка «{organisation}» готова | Её можно скачать до {date}. | the organisation |
| `organisation_removed_soon` | Данные «{organisation}» удаляются {date} | Организация закрыта {closed}. Через 30 дней все данные будут удалены навсегда. Скачайте то, что нужно сохранить. | the organisation |
| `subscription`, trial 7 days and 1 day before | Пробный период заканчивается {date} | Чтобы работать дальше, оплатите подписку. После {date} ещё 14 дней всё работает, потом останется только просмотр. | the subscription |
| … 14 and 3 days before, doesn't renew | Подписка заканчивается {date} | Автоматического продления нет. Оплатите новый срок, чтобы не прерываться. | the subscription |
| … 3 days before, renews | {date} подписка продлится: {amount} ₽ | {units}, {length}. Спишем с карты {card}. Изменить число или отключить продление можно до {date}, 10:00. | the subscription |
| … a charge failed | Не удалось продлить подписку | Банк отклонил оплату {amount} ₽ картой {card}. {next: Попробуем ещё раз {next}.}{last: Больше попыток не будет.} Можно оплатить другой картой. | the subscription |
| … overdue | Подписка не оплачена | Всё работает до {date}, потом останется только просмотр. {payer: Оплатите новый срок.}{administrator: Оплачивает {payer}. Организацию можно перевести на свою подписку.} | the subscription, or the organisation |
| … lapsed | Подписка закончилась | В «{organisations}» остался только просмотр. Данные не удаляются. | as above |
| … paid | Оплата получена: {amount} ₽ | {units}, оплачено до {date}. Чек появится на странице подписки, когда его сделает банк. | the subscription |
| … given up or taken over | «{organisation}» больше не в подписке {payer} | {given_up: До {date} всё работает. Переведите организацию на свою подписку.}{taken_over: Её оплачивает {name}.} | the organisation |

Mails that no message goes with:

| Mail | Subject | Text |
| --- | --- | --- |
| sign up | Завершите регистрацию | {name}, откройте ссылку и придумайте пароль. Ссылка действует 24 часа. Если вы не регистрировались, ничего не делайте. |
| sign up with a known address | У вас уже есть аккаунт | Кто-то ввёл этот адрес при регистрации. Аккаунт уже есть. Если вы забыли пароль, задайте новый по ссылке. |
| forgotten password | Новый пароль | Откройте ссылку, чтобы задать новый пароль. Она действует 1 час. Если вы этого не просили, ничего не делайте. |
| password changed | Пароль изменён | Пароль изменён {date} в {time}, на других устройствах вы вышли. Если это были не вы, задайте новый пароль по ссылке. |
| new address, to the new one | Подтвердите адрес | Откройте ссылку, чтобы входить с этим адресом. Она действует 24 часа. |
| new address, to the old one | Адрес для входа меняется | Новый адрес: {masked}. Если это были не вы, задайте новый пароль по ссылке. |
| new address that has an account | Этот адрес уже занят | Кто-то хотел указать этот адрес для своего аккаунта, но у него уже есть аккаунт. Ничего не изменилось. |
| invitation | {name} приглашает вас в «{organisation}» | Роль: {role}. Откройте ссылку, чтобы присоединиться. Она действует 7 дней. |

Roles are "администратор", "ведёт журналы", "только просмотр".

## The record of changes

One line for each [action](accounts.md#record-of-changes): when, who ("платформа" if nobody did it), and this sentence. A reason follows as "Причина: {reason}". A click shows before and after in full.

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

## The full download

One ZIP, `<organisation> <day>.zip`. Characters that file systems refuse become `_`. Lists are CSV with `;`, a decimal comma and a mark for UTF-8 at the beginning, so that Excel opens them; days are `22.10.2026`, moments `22.10.2026 14:05` in the organisation's time zone, yes and no `да` and `нет`. A folder has the name that the building or point has when its module hands over the files.

| Path | From | Columns or content |
| --- | --- | --- |
| `Прочтите.txt` | `accounts` | the text below |
| `Дома.csv` | `accounts` | `Адрес;Название;В архиве с` |
| `Участники.csv` | `accounts` | `Имя;Роль;С;По`, everybody who is or was a member, and `Почта` if an administrator asked for it |
| `Последние дни периодов.csv` | `periods` | `Адрес;Последний день периода;Установлен;Кто`, every one there ever was |
| `Поставщики.csv` | `journals` | `Адрес;Поставщик;Форма;Срок` |
| `<address>/Договорные данные.csv` | `journals` | `Ввод;Поле;Значение;Введено;Кто`, every value there ever was |
| `<address>/<point>/Приборы.csv` | `metering` | `Модель;Заводской номер;День показаний на начало`, the opening readings, `Где сняты;Последний день` |
| `<address>/<point>/Показания.csv` | `metering` | `День;Версия;Учитывается;Источник;Файл;Строка;Кто;Когда;Причина`, one column for each quantity such as `Тепло, Гкал`, and `Коды`: every revision of every day. `Файл` is the number in `Файлы.csv` |
| `<address>/<point>/Расчёты/` | `periods` | the statements as JSON, `<first day>–<last day> <version>.json` |
| `<address>/<point>/Журналы/` | `journals` | every journal in both formats, and `Журналы.csv`: `Первый день;Последний день;Исправленный;Отметка;День;Причина;Кто;Когда;Файл`, one row for each mark |
| `<address>/Старые журналы/` | `journals` | the files as they came |
| `Файлы/<year>-<month>/` | `ingestion` | uploaded files as they came, and in `Файлы/` the list `Файлы.csv`, whose `Номер` is the import's id: `Номер;Название;Загружен;Кто;Состояние;Заводской номер;Первый день;Последний день;Файл в выгрузке` |
| `История/<module>.csv` | each | `Когда;Кто;Действие;Причина;Было;Стало`, with the action's code and the values as JSON; from `accounts` also `Поддержка.csv` with the uses of support |

> Все данные организации «{organisation}» на {date}, {time}.
>
> Тепло — в Гкал, объём — в м³, масса — в тоннах, температура — в °C, время — в часах. Таблицы открываются в Excel. В «Показаниях» есть каждая версия каждого дня; «да» в графе «Учитывается» стоит у той, которая действует сейчас. Что вошло в каждый журнал, записано в папке «Расчёты».
