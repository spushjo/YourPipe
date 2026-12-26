# Screens

Summary: the map of the interface, the monthly round with 50 or 300 buildings, each screen with purpose, content and states, the DTF parts it is made of, what works on a phone, and the rules for keyboard and accessibility.
Read this when: you design or build a page, add a state to one, or decide where something is shown. All Russian texts are in [screens-texts.md](screens-texts.md).

What an action does is in the module's document, who may do it in [Roles](accounts.md#roles). The look follows DTF (D-08, D-09); the approved pictures will be in `docs/design/`. A choice without a source is mine. In quotes are the labels as the user reads them; longer texts have a key.

## The frame

| Part | Content |
| --- | --- |
| Top bar | name of the product, the organisation (a menu if there are several), search for a building or serial number, the bell with messages, the account menu |
| Left column, 220 px | "Месяц", "Дома", "Файлы", "Организация", "Подписка" (to the payer and administrators). For a platform administrator a second group: "Приборы", "Формы", "Оплаты", "Доступы" |
| Middle | the page. Tables and forms use the whole width that is left, up to 1 600 px. DTF's reading column of 640 px is kept for forms, sign-in and settings |
| Strips under the top bar | one at a time, the most serious: lapsed or overdue subscription, support access is open, "you look as support", a new version |

- The organisation is part of the address (`/o/<id>/…`), so that a link opens the right one and two windows can show two.
- What a role may not do is not shown. What it may do and can't now is shown inactive with the reason beside it, not only in a tooltip.
- A viewer sees the same pages without the actions. Support sees them with a yellow frame and the end of the access.

## The month

`/o/<id>/month/2026-11`. The start page after signing in. Journeys 1 and 2; C-13 to C-17. For somebody with 50 or 300 buildings who has an evening to finish them.

Each period of the month is in the **first group that fits**:

| Group | Label | A period belongs here when |
| --- | --- | --- |
| `decide` | "Нужно решение" | it has one of the blockers `causes`, `choices`, `unanswered_checks`, `supplier_heat`; or an open correction; or its newest journal is `returned` or `failed`; or an import for its meter waits |
| `wait` | "Ждут показаний" | it has ended or ends within 3 days, and none of its last 5 days up to today has a reading |
| `close` | "Можно закрыть" | it has ended and nothing else stands in the way |
| `earlier` | "Ждут прошлый месяц" | its only blockers are about the period before |
| `send` | "Не отправлены" | it is closed and its journal is made and not sent |
| `running` | "Период идёт" | it hasn't ended |
| `done` | "Готово" | its newest journal is sent or accepted |

"5 days": in the sample the last 1 to 4 days were missing when the journal was made (E-01). With those the keeper can go on and let them be estimated. More missing at the end means that the file has not come yet.

- A building is **finished** when all its periods of the month are `done`: two parts of a split month are two rows, and so are two meters.
- A split period and one with a moved end stay in the month whose name they carry ([rule](periods.md#first-and-last-day)). A gap between two meters is a grey row with its days and no action.
- **A row:** address and name; point, if there are several; days of the period; missing, estimated, typed and suspicious days as numbers with a mark; the first thing to do, as a link that opens the right place; due day, with "просрочено" once it has passed and no journal was sent; state of the journal.
- **Above the table:** month with arrows, the groups as tabs with their numbers, search, supplier. The numbers are of the whole month, not of the page. The table is sorted by due day, then address.
- **Uploading** works from here: files can be dropped anywhere on the page. A strip counts them: "Принято 12, ждут 2", each a link.
- Several rows can be ticked in `close` to close them one after another. Each is closed for itself, with the figures the row showed; what fails stays with its reason. Before that a dialog lists every building with heat and estimated days, so that nobody closes 40 periods without having seen them.

States: loading; no building yet ([first day](#the-first-day)); nothing in this group; the month lies before the first period; error.

## A period

`/o/<id>/periods/<id>`. Journeys 1, 2 and 5; C-07 to C-16.

1. **Head:** address, "Ноябрь 2026, 24.10–23.11", meter with model and number, state, and arrows to the period before and after.
2. **"Что мешает закрыть"**: every blocker with its days and a button that leads to its solution: name the cause, choose between two values, answer the check, enter the supplier's heat, go to the period before. Then what is only missing (contract data), as one line that can be opened. If nothing is left: "Всё готово. Можно закрыть." The main button "Закрыть период" is inactive until then.
3. **The days,** the table below.
4. **Totals:** opening and closing readings, the period, means "по 30 дням с показаниями", correction, supplier's heat, heat of the period. The same order as on the form.
5. **The journal,** once closed: state, "Скачать PDF", "Скачать Excel", "Отметить отправку", "Принят", "Возвращён", earlier journals and what changed between them.
6. **More:** move the end, split, history of this period.

### The table of days

Up to 34 rows. Of the 18 value columns of the form it shows the 11 that can have a value, in the form's order, under the form's heading with the full name below in small type; what nobody measures is left to the paper.

| Дата | Отметка | Тш | Тн | V1 | V2 | М1 | М2 | V1−V2 | t1 | t2 | dt | Q |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| day and weekday | [mark](#marks-of-a-day) | h | h | m³ | m³ | t | t | m³ | °C | °C | °C | Gcal |

- Head, date and mark stay in view, the last row holds the totals. All 13 columns fit into 1 000 px, so nothing scrolls sideways from 1 280 px on.
- Numbers are right-aligned with equal digits and always 2 decimals. An empty value is an empty cell, never 0 or a dash.
- A small line chart of heat and volume stands above the table and can be folded away. It shows a change of mode or a gap at a glance, and says nothing that the table doesn't.
- A click on a row, or Enter, opens **the day** at the right side.

### Marks of a day

Each mark is a word and a shape beside the date; colour only adds to it. A day can have several.

| Mark | Text | Row |
| --- | --- | --- |
| estimate | "расчёт" | italics, light grey |
| typed | "вручную" | pen |
| no value | "нет данных" | hatched, empty cells |
| lost hours without a cause | "нужна причина" | orange line at the left |
| cause named | "отключено", "отказ" | |
| a check asks | "проверить" | orange line at the left |
| two values | "выбрать" | orange line at the left |
| changed after closing | "изменено" | old value struck through under the new |
| a note | "есть замечание" | small sign |

### The day

A panel at the side; the table stays usable.

- The values with their origin in one sentence: "Из файла «archive.csv», строка 26. Загрузил(а) И. Петрова 23.11.2026 в 14:05", "Введено вручную …, причина …", or "Показаний нет. Повторены показания за 22.11.2026". The file name is a link to the import.
- All earlier values, newest first, each with origin.
- Lost hours: the status codes as the meter wrote them and in Russian, the temperatures, and the choice of the cause.
- Checks: what is wrong, in numbers ("Тепло 11,77 Гкал, по объёму и температурам выходит 2,80"), "Значение верное" with a note, "Исправить".
- Two values: both side by side with the difference; "Оставить введённое", "Взять из файла".
- "Исправить вручную": six fields filled with what counts, and the reason.

Arrow up and down go to the next day while the panel is open.

### Naming a cause

From the blocker or the day. A list of all days that need one, with hours lost, status codes and temperatures. Days are ticked, all at first; then "Тепло было отключено" or "Прибор не работал", with what follows from it under each: "Корректировки не будет", "Добавится 8,82 Гкал по формуле п. 61". The platform doesn't propose one of them.

### Closing

A dialog: period, heat, closing readings, number of estimated and typed days, empty contract data, and what follows: "После закрытия цифры не меняются. Если показания изменятся, понадобится исправленный журнал." "Закрыть и сделать журнал". If the figures changed meanwhile, the dialog says so and shows the new ones. Afterwards the page shows the journal being made, for a few seconds.

### Correcting a closed period

If a period has open corrections, its page opens with them: "Показания изменились после закрытия". A table shows, for each changed day and each changed total, "Было", "Стало" and the difference, and where the new value came from. Below: which later periods will need a corrected journal too. The button is "Закрыть заново"; the text beside it says whether the new journal takes the place of the old one or stands beside it.

## Files

`/o/<id>/files`, and one import at `/o/<id>/files/<id>`. Journeys 1 and 4; C-05, C-06.

- **List:** file, when and by whom, building and meter if found, days, state, result in one line: "34 дня: 30 новых, 2 изменены, 2 без изменений". Filter "Ждут решения" with its number. "Загрузить файлы" and dropping anywhere.
- **One import, accepted:** days, numbers of each kind with links to the periods, refused lines with their number, the reason and the text of the row, and which profile read it.
- **One import, waiting:** the reason in one sentence, and the button that solves it ([texts](screens-texts.md#why-a-file-waits)): "Добавить прибор" with number and model filled in, "Исправить модель", choose between two readings of the dates, "Прочитать снова", "Написать нам", "Файл не нужен". The first rows of the file are shown, so that one sees what it is.
- While it is read, the page says so and follows it. It can be left.

## Buildings and meters

`/o/<id>/buildings`, one at `/o/<id>/buildings/<id>`. Journeys 3 and 5; C-03, C-04, C-18.

- **List:** address, name, meters, supplier, due day, what is missing, locked or archived. Search; "Добавить дом".
- **One building:**
  - address, name, closing day ("Последний день периода"), due day, supplier. A new closing day shows the next three periods before it is saved;
  - each metering point with its meter, earlier meters and gaps on a line of time; "Заменить или сбросить прибор", "Исправить данные прибора", "В архив";
  - contract data and device settings, with "Для журнала не хватает: …";
  - periods, newest first, with state and journal;
  - old journals: upload, list, download;
  - history.
- **Adding a building** is one page in three parts, saved one after another: the building with its closing day; the meter (may be skipped); supplier and contract data (may be skipped). The opening readings have a hint for people with an Excel journal: which cell each figure stands in, that the date is the last day of the old journal, and that its "tonnes" go into the fields for volume (E-06).
- **Replacing or resetting:** first the question "Поставили другой прибор" or "Тот же прибор начал счёт заново", then dates and readings. Beside the form it shows what follows: the period that ends, the gap with its days, the new first period. "Отменить замену" takes one back that was a mistake, as long as [nothing rests on it](periods.md#a-meter-that-is-replaced-or-reset).

## Organisation

`/o/<id>/organisation`, with tabs. C-02, C-21, C-22.

| Tab | Content |
| --- | --- |
| "Общее" | name, time zone, full download, closing the organisation |
| "Участники" | members with role, invitations, switch for mails about work |
| "Поддержка" | open an access (days, note), end it, the list of its uses |
| "История" | record of changes: who, when, what, before and after; filter by building, person and kind. Each module's part is loaded for itself and sorted into one list by time |

## Subscription

`/subscription`. Journey 3; C-20. Belongs to the user, not to an organisation.

- What is paid: "10 домов, оплачено до 31.12.2027", used units, the organisations it covers, renewal with date and amount, the card's last digits, payments with receipts.
- **Paying:** buildings or meters, number, month or year. Beside it the amount, the days it covers, the used number of both kinds, and which units would be locked. The amount comes from the server. A ticked box "Продлевать автоматически". Then "Оплатить картой", and in small type "Нет карты? Напишите нам, выставим счёт".
- After the provider's page: "Проверяем оплату", then the result. While a payment is open: "Продолжить оплату", "Начать заново".
- "Добавить", "Уменьшить при продлении" with the choice of what stays, "Отключить продление", "Удалить карту".
- Administrators who don't pay see in the organisation only number and date, and "Перевести на мою подписку".

## Account and signing in

Sign in, sign up (name and email, then the password after the letter), forgotten password, new password, accept an invitation: each one form of 400 px in the middle of the page. `/account`: name, email, password, open sessions, theme, removing the account. C-01.

## For platform administrators

- **"Приборы"** (`/admin/devices`): models with their other names; for each the versions of its profile with state and use. The **profile page** has the sample at the left, as rows of cells, and the fields at the right: clicking a column's title in the sample puts it into the field. "Проверить на образце" shows what an import would give: number, days, values, codes, refused lines, checks. "Опубликовать" is active after a trial of exactly this version. C-23.
- **"Формы"** (`/admin/forms`): templates with versions; upload the workbook, fields, "Проверить" gives PDF and Excel of the made-up period, "Опубликовать". C-24.
- **"Оплаты"** (`/admin/payments`): four prices with history; find a payer by email; enter an invoice; note a refund. C-25.
- **"Доступы"** (`/admin/support`): organisations that opened access, with note and end; "Войти".

## The first day

Everything is empty after signing up. No page shows an empty table; each says what it is for and has one button. The month page shows the way as a list that ticks itself off:

1. "Создайте организацию"
2. "Добавьте дом"
3. "Добавьте прибор и показания на начало"
4. "Загрузите архив прибора"
5. "Закройте первый период"

Beside it: "Пригласить коллег" and "30 дней бесплатно, до 24.01.2027". The list disappears after the first closed period, or by a click.

## What the product tells unasked

The kinds of messages, when they go out and to whom are in [accounts.md](accounts.md#what-people-are-told), the texts in [screens-texts.md](screens-texts.md#messages-and-mail). The bell shows a number and a list; each message leads to the page where something can be done. It disappears when the cause is gone, read or not.

## States of a page

| State | Shown |
| --- | --- |
| Loading | after 300 ms the page's outline in grey (DTF: SkeletonContent); the head stays |
| Empty | one sentence on what belongs here, and one button |
| Error | the text of the code, "Повторить", and for `internal` the number of the request |
| Not found, no access | the same page: "Страница не найдена", with the way to the month |
| Unavailable | what works and what doesn't at the moment, "Повторить" |
| Old version | a strip: "Вышла новая версия", "Обновить страницу"; nothing that was typed is lost without a question |
| Saving | the button works once and shows it; after success a short notice at the bottom, for 5 seconds |

A form keeps what was typed after an error, puts the text beside the field, and moves the focus to the first one. Whoever leaves with unsaved changes is asked.

## DTF parts

DTF was made for a site with posts. What it has is used as it is; what it lacks is made from its parts and recorded in `docs/design/` first.

| Part of our screens | Made from |
| --- | --- |
| Frame | Header, SidebarNavigation, Search, PopoverMenu for the account and the organisation; on a phone TabBar |
| Buttons, links | Button (`primary` once on a page, `secondary`, `minimal`, `negative` for what can't be undone), IconButton, LinkButton |
| Forms | Field, Textarea, Select, Radio, Checkbox. A field for numbers is a Field that takes comma and point and shows its unit at the right |
| Tabs of groups and pages | Tabs in a Navbar |
| Dialogs, side panel | Modal; the panel has Modal's surface without the darkened page |
| Notices, strips | Alert; strips with `--theme-color-background-warning` |
| Messages | the Bell of Header, and PopoverMenu |
| Loading | SkeletonContent |
| **Table** (missing) | an own component on `--theme-color-background-content` with lines of `--theme-color-border`, text 15 px/22 px, heads 13 px/18 px in `--theme-color-text-secondary` |
| **File upload** (missing) | a surface with a dashed border and a Button; while something is dragged, the page's edge in `--theme-color-accent` |
| **Date and month** (missing) | a Field with the mask `ДД.ММ.ГГГГ` and a calendar on PopoverMenu's surface, from Reka UI's calendar |
| **Line chart, line of time, progress** (missing) | drawn as SVG with DTF's colours |
| Icons | our own sprite; DTF's icon paths stay out (D-09) |

There is a **light and a dark theme**, because DTF has both. It follows the system and can be set in the account. The marks of days have the same contrast in both.

## On a phone

From 360 px on these work completely: signing in; the month with its groups; the state of a period with blockers and totals; marking a journal as sent, accepted or returned; downloading; the messages; uploading a file; members and invitations; ending an access for support. The table of days scrolls sideways inside its frame, with the date in view. Everything else is laid out for 1 280 px and wider and stays usable below by scrolling. In between DTF's widths hold: the left column disappears below 925 px and the bar at the bottom takes its place.

## Keyboard and accessibility

- WCAG 2.2, level AA. Every page is tested with axe, in both themes.
- Everything works without a mouse. Tab goes from part to part; inside a table of days the arrows move, Home and End go to the ends of a row, Enter opens the day, Esc closes it and returns the focus. `/` puts the focus into the search.
- One `h1`, which has the focus after each change of page; its text is also the title of the window: "Ноябрь 2026, ул. Барбюса, 18".
- Table heads are real heads; a mark is text for a screen reader too. A change that happens by itself, such as "Файл принят", is announced politely.
- Contrast of text 4.5 to 1, of signs and lines that mean something 3 to 1. No meaning by colour alone.
- Numbers, dates and units look the same everywhere: `1 234,50 Гкал`, `22.10.2026`, `24.10–23.11.2026`, a narrow no-break space between thousands and before the unit.
