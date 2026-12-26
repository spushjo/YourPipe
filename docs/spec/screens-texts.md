# Screen texts

Summary: how the interface speaks, and its Russian texts: every error code, blocker, check and reason of a waiting file, what follows from an action that can't be undone, messages and mail, and the names inside the full download.
Read this when: you add an error code, a message, a mail or a dialog, or need the exact words of one. The labels on a page stand beside it in [screens.md](screens.md), the texts of the printed form in [journals.md](journals.md#the-second-sheet).

The texts live in `frontend/src/shared/i18n/ru/<module>.json`, a code under its own name; `make gen-check` fails if a code has none. Mails are texts of `accounts`, in `backend/internal/modules/accounts/mail/`. All wording is my own choice.

## How it speaks

- To the user as "вы", in small letters, in short sentences, without exclamation marks. First what is the matter, then what to do.
- It says "дом", "прибор", "ввод", "журнал", "поставщик" and never "объект", "сущность", "валидация", "обработка". A file is "файл", never "импорт".
- It doesn't guess a person's gender: "Закрыто: И. Петрова, 23.11.2026", not "закрыл(а)".
- `{…}` is filled in. Where a number changes the word, all three forms are given: `{n} день | {n} дня | {n} дней`.
- Below, a text with two sentences of which the second begins with a verb usually has that verb as its button.

## Everywhere

| Code | Text |
| --- | --- |
| `platform.sign_in` | Вы вышли из системы. Войдите снова, введённое сохранится. |
| `platform.forbidden` | Это действие недоступно для вашей роли. |
| `platform.not_found` | Страница не найдена. |
| `platform.invalid`, `missing` | Заполните это поле. |
| `platform.invalid`, `too_long`; `too_short` | Не больше {limit} знаков; Не меньше {limit} знаков. |
| `platform.invalid`, `format` | Проверьте, что здесь введено. |
| `platform.invalid`, `unknown` | Страница устарела. Обновите её. |
| `platform.too_many` | Слишком много запросов. Подождите минуту. |
| `platform.unavailable` | Эта часть системы сейчас недоступна. Остальное работает. Попробуйте через несколько минут. |
| `platform.internal` | Ошибка на нашей стороне. Мы её уже видим. Если срочно, напишите нам и назовите номер {request_id}. |

The fields of `format`: a number is "Введите число, например 2,88", a day "Введите дату, например 23.10.2026", an email "Проверьте адрес: в нём нет знака @ или домена".

## Accounts

| Code | Text |
| --- | --- |
| `accounts.credentials` | Неверный адрес или пароль. |
| `accounts.too_many_attempts` | Слишком много попыток. Вход с этим адресом откроется в {time}. Можно задать новый пароль по ссылке из письма. |
| `accounts.password` | Нужен пароль от 10 знаков, не совпадающий с адресом почты. |
| `accounts.origin` | Запрос пришёл не с нашего сайта. Обновите страницу. |
| `accounts.link_expired` | Ссылка уже не действует. Запросите новую. |
| `accounts.name_differs` | Название введено не так, как в системе. |
| `accounts.time_zone` | Выберите часовой пояс из списка. |
| `accounts.last_administrator` | Вы единственный администратор «{organisation}». Сначала назначьте другого или закройте организацию. |
| `accounts.already_member` | {name} уже в этой организации. |
| `accounts.invitation_other_email` | Приглашение отправлено на {email}, а вы вошли как {own}. Выйдите и откройте ссылку снова. |
| `accounts.too_many_members` | В организации уже 200 участников, больше добавить нельзя. |
| `accounts.address_taken` | Дом с таким адресом уже есть{, archived: в архиве. Его можно вернуть}. |
| `accounts.building_archived` | Дом в архиве. Верните его, чтобы вносить изменения. |
| `accounts.organisation_closed` | Организация закрыта {date}. Данные можно смотреть и скачивать до {remove_after}. |
| `accounts.support_days` | Доступ можно открыть на срок от 1 до 7 дней. |
| `accounts.export_not_ready` | Выгрузка ещё готовится. Мы напишем, когда её можно будет скачать. |
| `accounts.user`, `session`, `organisation`, `member`, `invitation`, `building`, `support_access`, `notification`, `export` | Этого здесь нет или у вас нет доступа. |
| `accounts.unit_limit` | Оплачено: {paid}, занято: {used}. Чтобы добавить ещё, увеличьте подписку{, not the payer: . Её оплачивает {payer}}. |
| `accounts.unit_locked` | Сверх оплаченного числа, только просмотр. Плательщик может выбрать, что оставить, или докупить. |
| `accounts.subscription_lapsed` | Подписка закончилась {date}. Всё можно смотреть и скачивать. Чтобы работать дальше, нужно оплатить. |
| `accounts.no_subscription` | У организации нет подписки. До {date} можно работать, но не добавлять новое. Переведите её на свою подписку. |
| `accounts.no_price` | Цена ещё не назначена. Напишите нам: {support_email}. |
| `accounts.pay_term_first` | Сначала оплатите новый срок, потом можно добавить. |
| `accounts.payment_open` | Предыдущая оплата не завершена. Продолжите её или начните заново. |
| `accounts.quote_changed` | Сумма изменилась. Проверьте её и подтвердите ещё раз. |
| `accounts.payment_provider` | Банк не отвечает или отклонил оплату: {reason}. Деньги не списаны. |
| `accounts.choice_over` | Выбор можно было менять до {date}. Следующий раз — при продлении. |
| `accounts.units` | Укажите число от 1{, keep: . Отмечено больше, чем оплачено}. |
| `accounts.amount`, `accounts.dates` | Проверьте сумму; Проверьте даты: срок пересекается с оплаченным. |
| `accounts.payment`, `accounts.payer` | Такого платежа нет; Пользователя с таким адресом нет. |

A part in braces with a condition, such as `{, archived: …}`, appears only then.

## Metering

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
| `metering.no_offer` | По этому дню выбор уже сделан. |
| `metering.not_typed` | За этот день ничего не введено вручную. |
| `metering.no_check` | Этот вопрос уже снят: значения изменились. |
| `metering.meter`, `point`, `reading` | Этого здесь нет или у вас нет доступа. |

### Checks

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

## Why a file waits

The sentence on the page of the file. The button in quotes solves it.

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
| `ingestion.days_outside` | Все дни файла ({first} – {last}) раньше начала учёта или позже конца работы прибора ({from} – {to}). | "Исправить дату начала" |
| `ingestion.failed` | Не получилось прочитать файл из-за ошибки на нашей стороне. Мы её видим. | "Прочитать снова" |

A refused line: `bad_day` "Дата не читается: {text}"; `bad_number` "{column}: не число: {text}"; `no_value` "{column}: пусто"; `same_day_twice` "{day} есть в нескольких строках с разными значениями"; the others are the checks above.

| Code | Text |
| --- | --- |
| `ingestion.empty`, `ingestion.too_large` | Файл пустой; Файл больше 20 МБ. |
| `ingestion.not_waiting` | Этот файл уже прочитан, убрать его нельзя. |
| `ingestion.date_pattern` | Выберите один из двух вариантов. |
| `ingestion.import`, `profile`, `model`, `sample` | Этого здесь нет или у вас нет доступа. |
| `ingestion.profile_incomplete` | Для журнала не хватает: {quantities}. |
| `ingestion.profile_field` | Поле «{field}»: такое значение не подходит. |
| `ingestion.not_tried` | Сначала проверьте эту версию на образце. |
| `ingestion.published` | Опубликованная версия не меняется. Создайте новую. |
| `ingestion.name_taken` | Это название уже есть у модели {model}. |

## Periods

What keeps a period from being closed, in the list on its page:

| Code | Text | Button |
| --- | --- | --- |
| `periods.not_over` | Период закончится {last_day}. | |
| `periods.earlier_open` | Сначала закройте период {period}. | "Открыть" |
| `periods.earlier_correction` | В прошлом периоде показания изменились после закрытия. | "Открыть" |
| `periods.causes` | Назовите причину потери часов: {n} день \| {n} дня \| {n} дней. | "Назвать причину" |
| `periods.choices` | Введённое вручную отличается от файла: {n} день \| {n} дня \| {n} дней. | "Выбрать" |
| `periods.unanswered_checks` | Проверьте значения: {n} день \| {n} дня \| {n} дней. | "Проверить" |
| `periods.supplier_heat` | Больше 15 дней без показаний. Введите тепло, которое рассчитал поставщик. / Прибор не работал больше 15 дней. … / Перед перерывом нет дня, который можно повторить. … / Прибор не работал весь период. … | "Ввести" |
| `journals.earlier_unsent` | Исправленный журнал за {period} ещё не отправлен. | "Открыть" |
| `journals.earlier_returned` | Поставщик вернул журнал за {period}. | "Открыть" |

| Code | Text |
| --- | --- |
| `periods.closed` | Период закрыт, это изменить нельзя. |
| `periods.changed` | Пока вы смотрели, цифры изменились. Проверьте новые. |
| `periods.nothing_to_correct` | Исправлять нечего: показания те же. |
| `periods.closed_after` | После этой даты уже есть закрытые периоды. |
| `periods.supplier_heat_not_needed` | Показаний хватает, расчёт поставщика не нужен. |
| `periods.end` | Период и следующий за ним могут длиться от 1 до 34 дней. Подходит дата с {from} по {to}. |
| `periods.split_day` | Вторая часть должна начинаться не раньше {from} и не позже {to}. |
| `periods.cause_not_needed` | В этот день потеряно не больше часа, причина не нужна. |
| `periods.closing_day` | Выберите день от 1 до 28 или последний день месяца. |
| `periods.period`, `periods.statement` | Этого здесь нет или у вас нет доступа. |

## Journals

| Code | Text |
| --- | --- |
| `journals.being_made` | Журнал уже готовится, это займёт несколько секунд. |
| `journals.nothing_new` | Журнал передан, и с тех пор ничего не изменилось. |
| `journals.not_ready` | Журнал ещё не готов. |
| `journals.outdated` | После закрытия изменились показания, этот журнал устарел. Закройте период заново. Если журнал передан до {date}, укажите тот день. |
| `journals.mark` | Эту отметку сейчас поставить или снять нельзя: журнал {state}. |
| `journals.on_day` | День должен быть не раньше {from} и не позже сегодняшнего. |
| `journals.field` | Такого поля в форме нет. |
| `journals.too_large`, `journals.old_journals_full` | Файл больше 20 МБ; Место для старых журналов закончилось (5 ГБ). |
| `journals.template_field` | Ячейка {cell}: неизвестное поле {name}. |
| `journals.template_workbook` | В файле формы не должно быть: {what}. |
| `journals.not_tried` | Сначала проверьте эту версию. |
| `journals.template_published` | Опубликованная версия не меняется. Создайте новую. |
| `journals.journal`, `supplier`, `template`, `old_journal` | Этого здесь нет или у вас нет доступа. |

States of a journal: "готовится", "не получился", "готов, не отправлен", "отправлен {day}", "принят {day}", "возвращён {day}: {reason}", "заменён".

## Before something that can't be undone

| Action | Text of the dialog | Button |
| --- | --- | --- |
| Close a period | После закрытия цифры не меняются. Если показания изменятся, понадобится исправленный журнал. | "Закрыть и сделать журнал" |
| Mark as sent | Период: {period}. Журнал передан поставщику {day}. После этого он останется таким навсегда. | "Отметить" |
| Archive a building or point | Он уйдёт из обзора и перестанет считаться в подписке. Показания и журналы останутся. Вернуть можно, если в подписке есть место. | "В архив" |
| Remove a member | {name} сразу потеряет доступ. Сделанное останется в истории под этим именем. | "Удалить из организации" |
| New closing day | Текущий период закончится {day}, как раньше. Дальше: {period_1}, {period_2}. / Все периоды дома будут построены заново. Перенесённые концы и разделения пропадут. | "Изменить день" |
| Replace or reset a meter | Период {period} закончится {last_day}. Перерыв {gap}: {n} дней без журнала. Новый период начнётся {first_day}. | "Записать замену" |
| Take a replacement back | Прибор № {serial} снова станет работающим, периоды будут построены заново. Введено вручную для нового прибора: {n} дней, они перестанут учитываться. | "Отменить замену" |
| Close the organisation | Вернуть её будет нельзя. Все, кроме администраторов, сегодня потеряют доступ. Данные можно смотреть и скачивать до {date}, потом они удаляются навсегда. Введите название и пароль. | "Закрыть навсегда" |
| Remove the account | Почта, пароль и карта будут стёрты. Ваше имя останется в истории организаций. {payer: Оплаченное действует до {date}, продления не будет.} | "Удалить аккаунт" |
| Stop covering an organisation | Через 14 дней в «{organisation}» останется только просмотр, если её не переведут на другую подписку. | "Больше не оплачивать" |
| Withdraw a profile or form | Новые файлы этого вида будут ждать. / Форму больше нельзя выбрать, у кого она есть, тому она служит дальше. | "Отозвать" |

## Messages and mail

The bell shows the subject as one line. A mail has the subject, the text, one link, and at the end: "Это письмо отправил {product}. Письма о работе отключаются на странице «Участники»." The second sentence is only in mails about work. Links lead to the page named in the last column.

| Kind | Subject | Text | Link |
| --- | --- | --- | --- |
| `journals_due` | Послезавтра срок журналов: {n} дом \| {n} дома \| {n} домов | {address}, срок {date}: {state}. (one line for each) | the month |
| `readings_missing` | Нет показаний за {month}: {n} дом \| {n} дома \| {n} домов | За период не пришло ни одного показания: {addresses}. Загрузите архив прибора. | the month |
| `correction_found` | Показания изменились после закрытия: {n} дом \| {n} дома \| {n} домов | {address}, {period}: пришли другие показания. Закройте период заново и передайте исправленный журнал. | the period, or the month |
| `journal_returned` | Поставщик вернул журнал: {address} | {period}. Причина: {reason}. | the period |
| `support_opened` | Открыт доступ для поддержки | {name} открывает доступ до {date}. Причина: {note}. Каждое действие видно в разделе «Поддержка». | the list of uses |
| `export_ready` | Выгрузка «{organisation}» готова | Её можно скачать до {date}. | the organisation |
| `organisation_removed_soon` | Данные «{organisation}» удаляются {date} | Организация закрыта {closed}. Через 30 дней все данные будут удалены навсегда. Скачайте то, что нужно сохранить. | the organisation |
| `subscription`, trial 7 days and 1 day before | Пробный период заканчивается {date} | Чтобы работать дальше, оплатите подписку. После {date} ещё 14 дней всё работает, потом останется только просмотр. | the subscription |
| … 14 days before, doesn't renew | Подписка заканчивается {date} | Автоматического продления нет. Оплатите новый срок, чтобы не прерываться. | the subscription |
| … 3 days before | {date} подписка продлится: {amount} ₽ | {units}, {length}. Спишем с карты {card}. Изменить число или отключить продление можно до {date}, 10:00. | the subscription |
| … a charge failed | Не удалось продлить подписку | Банк отклонил оплату {amount} ₽ картой {card}. Попробуем ещё раз {next}. Можно оплатить другой картой. | the subscription |
| … overdue | Подписка не оплачена | Всё работает до {date}, потом останется только просмотр. {payer: Оплатите.}{administrator: Оплачивает {payer}. Организацию можно перевести на свою подписку.} | the subscription, or the organisation |
| … lapsed | Подписка закончилась | В «{organisations}» остался только просмотр. Данные не удаляются. | as above |
| … paid | Оплата получена: {amount} ₽ | {units}, оплачено до {date}. Чек: {receipt}. | the subscription |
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

## The full download

One ZIP, `<organisation> <day>.zip`. Names with characters that file systems refuse get `_` for each. Lists are CSV with `;`, a decimal comma and a mark for UTF-8 at the beginning, so that Excel opens them; days are `22.10.2026`.

| Path | Content |
| --- | --- |
| `Прочтите.txt` | what is in it, the day and hour, and that numbers are in Gcal, m³, °C and hours |
| `Дома.csv`, `Участники.csv` | buildings with closing day, supplier, due day; members with role, without email unless an administrator asked |
| `<address>/Договорные данные.csv` | contract data and device settings |
| `<address>/<point>/Приборы.csv` | meters with opening readings, last days, gaps |
| `<address>/<point>/Показания.csv` | every revision of every day: values, source, file and line or person and reason, which one counts |
| `<address>/<point>/Журналы/` | every journal in both formats, and `Журналы.csv` with the marks |
| `<address>/<point>/Расчёты/` | the statements as JSON |
| `<address>/Старые журналы/` | the files as they came |
| `Файлы/<year>-<month>/` | uploaded files as they came, and `Файлы.csv` with state, meter and result |
| `История/<module>.csv` | the records of changes, and the uses by support |
