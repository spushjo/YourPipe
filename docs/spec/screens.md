# Screens

Summary: the map of the interface, the monthly round with 50 or 300 buildings, each screen with purpose, content and states, the DTF parts it is made of, what works on a phone, and the rules for keyboard and accessibility.
Read this when: you design or build a page, add a state to one, or decide where something is shown. Addresses, fetching, forms and failures are in [frontend.md](frontend.md), the pages for whoever isn't signed in in [public-site.md](public-site.md). The Russian texts are in [screens-texts.md](screens-texts.md) and [screens-messages.md](screens-messages.md), what moves and how in [screens-motion.md](screens-motion.md).

What an action does is in the module's document, who may do it in [Roles](accounts.md#roles). The look follows DTF (D-08, D-09); the approved pictures and every new component are in [approved.md](../design/approved.md). A choice without a source is mine. In quotes are the labels as the user reads them; longer texts have a key. A short label that stands in no document is taken from the picture.

## The frame

| Part | Content |
| --- | --- |
| Top bar | name of the product, the arrow back, the organisation (a menu of all organisations of the user, with "Создать организацию" at its end), at the right a button for the search, the bell with messages, the account menu |
| Left column, 220 px | "Месяц", "Дома", "Файлы" with the number of those that wait, "Организация", and "Подписка" for whoever has one. For a platform administrator a second group: "Приборы", "Формы", "Оплаты", "Доступы" |
| Middle | the page. Tables and forms use the whole width that is left, up to 1 600 px. DTF's reading column of 640 px is kept for the account; the pages for signing in have one surface of 400 px |
| Strips under the top bar | one at a time, the most serious, in this order: "you look as support"; the organisation is closed; lapsed; overdue or without a subscription, for every member, with the day it lapses; access for support is open, for administrators; a new version ([texts](screens-texts.md#strips-and-notices)) |

- **The search** is a button, as in DTF. It opens a field over the darkened page with the results below it; `/` and Ctrl+K open it too, Ctrl+K by the key's place, so that it works in the Russian layout. Up and down choose a result, Enter opens it, Esc, the cross and a click outside close the search and return the focus. It knows address, name and serial number of every building and metering point, filters in the browser what `GET /accounts/buildings` and `GET /metering/points` gave, and leads to the building.
- **The arrow back** stands on every page that is no entry of the left column or, on a phone, of the bar at the bottom. It leads to the page one came from, with its scroll and its tab; if there is none, because a link was opened directly, to the entry of the left column the page belongs to, and from the account or an unknown address to the month (mine).
- The organisation is part of the address (`/o/<id>/…`), so that a link opens the right one and two windows can show two.
- What a role may not do is not shown. What it may do and can't now is shown inactive with the reason beside it, not only in a tooltip.
- Moments are shown in the organisation's time zone, on the pages of the account in the browser's.
- What only changes the view is kept in the browser: the theme, a closed list of first steps, the folded chart.
- A viewer sees the same pages without the actions. Support sees them with a yellow frame and the end of the access.

## The month

`/o/<id>/month/2026-11`. The start page after signing in ([where one lands](frontend.md#where-one-lands)). Journeys 1 and 2; C-13 to C-17. For somebody with 50 or 300 buildings who has an evening to finish them.

Each period of the month is in the **first group that fits**. "Has ended" means that its last day is today or past, because from then on it can be closed (D-32).

| Group | Label | A period belongs here when |
| --- | --- | --- |
| `decide` | "Нужно решение" | it is open, has one of the blockers `causes`, `choices`, `unanswered_checks`, `supplier_heat`, and `wait` doesn't fit; or it is closed and has an open correction or an open offer, or its newest journal is `returned` or `failed` |
| `wait` | "Ждут показаний" | it is open, has ended or ends within 3 days, none of its last 5 days up to today has a reading, and no supplier's heat is entered |
| `close` | "Можно закрыть" | it is open, has ended and has no blocker |
| `earlier` | "Ждут прошлый месяц" | it is open, has ended, and all its blockers are about the period before |
| `send` | "Не отправлены" | it is closed and its journal is ready, being made, or missing |
| `running` | "Период идёт" | it is open and hasn't ended |
| `done` | "Готово" | its newest journal is sent or accepted |

"5 days": in the sample the last 1 to 4 days were missing when the journal was made (E-01). With those the keeper can go on and let them be estimated. More missing at the end means that the file has not come yet.

- **The month to start with** is the earliest one, at most 3 before the running one, in which a period has ended and is not `done`; otherwise the running one: the earliest month that a period with today in it belongs to, or the calendar's if there is none. The tab that is open is the first group in the order of the table that has a period.
- A building is **finished** when all its periods of the month are `done`: two parts of a split month are two rows, and so are two meters.
- A split period and one with a moved end stay in the month whose name they carry ([rule](periods.md#first-and-last-day)). A gap between two meters has no row here; it is on the building's page.
- **A row:** address and name; point, if there are several; days of the period; heat; missing, estimated, typed and suspicious days as numbers with a mark; the first thing to do, as a link that opens the right place; due day, with "просрочено" once it has passed and no journal was sent; state of the journal.
- **The first thing to do** is "Загрузить архив" in the group `wait`, and otherwise the first blocker in the order of [Closing](periods.md#closing), those of `journals` last. `periods.not_over` is passed over, because nobody can do anything about it. For a closed period: "Закрыть заново", "Выбрать" for an offer, "Сделать журнал", "Отметить отправку".
- **Above the table:** month with arrows, the groups as tabs with their numbers, search, supplier. The numbers are those of the whole month for this search and supplier, not of what is loaded. The table is sorted by due date, those without one last, then by address, and loads 50 more at its end.
- **Uploading** works from here: files can be dropped anywhere on the page, and on that of the [files](#files), nowhere else. A strip counts them: "Принято 12", "Ждут решения 2", "Читается 1", each a link. It stays until it is closed or one leaves the page. Files that wait are not in a group, because most of them belong to no known meter; above the tabs stands "Файлы ждут решения: 2" as a link to them.
- Several rows can be ticked in `close` to close them one after another. Before that a dialog lists every building with heat, estimated and typed days, so that nobody closes 40 periods without having seen them. Each is closed by a request of its own with the figures the dialog showed (`fingerprint`); what fails stays, with its reason, and the others go on.
  - A tick belongs to a row one can see: another month, group, search or supplier removes all ticks. Otherwise one would close what is no longer on the screen (mine).
  - The browser sends the requests one after another. Closing can't be undone, so a slip must not decide which periods are closed: until the last answer, Esc and a click outside do nothing, the dialog's button for closing it is inactive, and the browser asks before the page is left. Whoever leaves all the same stops it after the request on its way; what wasn't reached stays open (mine). [Text](screens-texts.md#sentences-on-the-pages)

States: loading; no building yet ([first day](#the-first-day)); nothing in this group; the month lies before the first period; error.

## A period

`/o/<id>/periods/<id>`. Journeys 1, 2 and 5; C-07 to C-16.

1. **Head:** address, "Ноябрь 2026, 24.10–23.11", meter with model and number, state, and arrows to the period before and after, inactive where there is none.
2. **"Что мешает закрыть"**: every blocker with its days and a button that leads to its solution: name the cause, choose between two values, answer the check, enter the supplier's heat, go to the period before. "Выбрать" and "Проверить" open the first [day](#the-day) they are about, the others a dialog or the page before. Then what is only missing (contract data), as one line that can be opened. If nothing is left: "Всё готово. Можно закрыть." The main button "Закрыть период" is inactive until then.
3. **The days,** the table below.
4. **Totals:** opening and closing readings, the period, means "по 30 дням с показаниями", correction, supplier's heat, heat of the period and, under it, how much of it is estimated. The same order as on the form.
5. **The journal,** once closed: state, "Скачать PDF", "Скачать Excel", "Отметить отправку", "Принят", "Возвращён", earlier journals and what changed between them. "Сделать журнал" if there is none, "Сделать журнал заново" if the newest is ready, failed or returned; the text beside it says whether the new one takes the place of the old or stands beside it.
6. **"Ещё":** move the end, split, undo either, history of this period ([labels](#where-smaller-actions-are)).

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

Each mark is a word and a shape beside the date; colour only adds to it. A day can have several. The line is red because DTF's only orange has a contrast of about 1.9 to 1 on white, too little for a line that means something.

| Mark | Text | Row |
| --- | --- | --- |
| estimate | "расчёт" | italics, light grey |
| typed | "вручную" | pen |
| no value | "нет данных" | hatched, empty cells |
| lost hours without a cause | "нужна причина" | red line at the left |
| cause named | "отключено", "отказ" | |
| a check asks | "проверить" | red line at the left |
| two values | "выбрать" | red line at the left |
| changed after closing | "изменено" | old value struck through under the new |
| a note | "есть замечание" | small sign |

### The day

A panel of 400 px at the side. It stays in view below the top bar while the page is scrolled, is at most as high as the window, and scrolls inside. The table stays usable, and the row one clicked [stays under the pointer](screens-motion.md#opening-a-day). While it is open, the table keeps date, mark, Тш, Тн, V1, dt and Q, and the panel shows all 11 values. Below 925 px there is no room beside the table: the day is a dialog there, on a phone one from the lower edge.

- The values with their origin in one sentence: "Из файла «archive.csv», строка 26. Загружен 23.11.2026 в 14:05, И. Петрова", "Введено вручную …, причина …", or "Показаний нет. Повторены показания за 22.11.2026". The file name is a link to the import.
- All earlier values, newest first, each with origin.
- Lost hours: the status codes as the meter wrote them and in Russian, the temperatures, and the choice of the cause.
- Checks: what is wrong, in numbers ("Тепло 11,77 Гкал, по объёму и температурам выходит 2,80"), "Значение верное" with a note, "Исправить".
- Two values: both side by side with the difference, also in a closed period, whose page then says so at its top; "Оставить введённое", "Взять из файла".
- "Исправить вручную": six fields filled with what counts, and the reason.

Arrow up and down in the table go to the next day while the panel is open; in the panel two buttons do.

### Naming a cause

From the blocker or the day. A list of all days that need one, with hours lost, status codes and temperatures. Days are ticked, all at first; then "Тепло было отключено" or "Прибор не работал", with what follows from it under each: "Корректировки не будет", "Добавится 8,82 Гкал по формуле п. 61". The sum is asked from the server for the ticked days. The platform doesn't propose one of them: neither is chosen at first, and the button is inactive until one is.

### Closing

A dialog: period, heat, closing readings, number of estimated and typed days, empty contract data, and what follows: "После закрытия цифры не меняются. Если показания изменятся, понадобится исправленный журнал." "Закрыть и сделать журнал". If the figures changed meanwhile, the dialog says so and shows the new ones. Afterwards the page shows the journal being made, for a few seconds.

### Correcting a closed period

If a period has open corrections, its page opens with them: "Показания изменились после закрытия". A table shows, for each changed day and each changed total, "Было", "Стало" and the difference, and where the new value came from. Below: which later periods will need a further journal too. The button is "Закрыть заново"; the text beside it says whether the new journal takes the place of the old one or stands beside it.

## Files

`/o/<id>/files`, and one import at `/o/<id>/files/<id>`. Journeys 1 and 4; C-05, C-06.

- **List:** file, when and by whom, building and meter if found, days, state, and the result, one line for each number: what needs a person first, with its sign, then "29 новых, 2 без изменений". The changed periods come from `GET /periods/corrections`: a period counts for a file that brought new or changed values if one of its differing days lies between the first and last day of the file, for the same point. So the line says what is still open and is gone once the period was closed again. Filter "Ждут решения" with its number. "Загрузить файлы" and dropping anywhere.
- **One import, accepted:** days, numbers of each kind with links to the periods, refused lines with their number, the reason and the text of the row, and which profile read it. What needs a person comes first, in this order: a closed period whose figures changed, with "Посмотреть и закрыть заново", which opens the period; refused lines; days to check. A refused line names the column as the file does and underlines the part at fault. "Прочитать снова"; if a person chose the order of the dates, the other reading.
- **One import, waiting:** the reason in one sentence, and the button that solves it ([texts](screens-texts.md#why-a-file-waits)): "Добавить прибор" with number and model filled in, "Исправить модель", choose between two readings of the dates, "Написать нам". Every waiting file also has "Прочитать снова" and "Файл не нужен". The first 20 rows of the file are shown, so that one sees what it is.
- While it is read, the page says so and follows it. It can be left.

## Buildings and meters

`/o/<id>/buildings`, one at `/o/<id>/buildings/<id>`. Journeys 3 and 5; C-03, C-04, C-18.

- **List:** address, name, meters, supplier, due day, what is missing, locked or archived. Search; "Добавить дом". Missing can be: closing day, meter, supplier, due day, contract data that the form needs.
- **One building:**
  - address, name, closing day ("Последний день периода"), due day, supplier. A new closing day shows the next three periods before it is saved;
  - each metering point with its meter, earlier meters and gaps on a line of time; "Заменить или сбросить прибор", "Исправить данные прибора", "В архив";
  - contract data and device settings, with "Для журнала не хватает: …", and after a new meter "Прибор заменён: проверьте настройки и сохраните их";
  - periods, newest first, with state and journal;
  - old journals: upload, list, download;
  - history.
- **Adding a building** is one page in three parts, saved one after another: the building with its closing day; the meter (may be skipped); supplier and contract data (may be skipped). The opening readings have a hint for people with an Excel journal: which cell each figure stands in, that the date is the last day of the old journal, and that its "tonnes" go into the fields for volume (E-06).
- **Replacing or resetting:** first the question "Поставили другой прибор" or "Тот же прибор начал счёт заново", then dates and readings. Beside the form it shows what follows: the period that ends, the gap with its days, the new first period. "Отменить замену" takes one back that was a mistake, as long as [nothing rests on it](periods.md#a-meter-that-is-replaced-or-reset).

## Organisation

`/o/<id>/organisation`, with tabs. C-02, C-21, C-22.

| Tab | Content |
| --- | --- |
| "Общее" | name, time zone, the full download, closing the organisation. For administrators who don't pay for it: paid number, used units and date, who pays, and "Перевести на мою подписку" |
| "Участники" | members with role, invitations, the own switch for mails about work, "Выйти из организации" |
| "Поставщики" | the list with form and number of buildings; add, rename, another form, archive |
| "Поддержка" | open an access (days, note), end it, the list of its uses: when, who, and what was opened or downloaded, in words ([labels](screens-messages.md#where-support-has-been)) |
| "История" | record of changes: who, when, what, before and after; filter by building and person. Each module's part is loaded for itself and sorted into one list by time |

## Subscription

`/subscription`. Journey 3; C-20. Belongs to the user, not to an organisation.

- What is paid: "10 домов, оплачено до 31.12.2027", used units, the organisations it covers, renewal with date and amount, the card's last digits, payments with receipts.
- **Paying** (`/subscription/pay`): buildings or meters, number, month or year. Beside it the amount, the days it covers, the used number of both kinds, and which units would be locked. The amount comes from the server. A ticked box "Продлевать автоматически". Then "Оплатить картой", under it the sentence on the [offer](screens-texts.md#consent-and-offer) with its link, and in small type "Нет карты? Напишите нам, выставим счёт".
- After the provider's page: "Проверяем оплату", then the result. While a payment is open: "Продолжить оплату", "Начать заново".
- "Добавить", "Уменьшить при продлении" with the choice of what stays, "Отключить продление", "Удалить карту".
- Whoever has none, and is an administrator, finds the way to one in their organisation under "Общее".

## Account and signing in

Sign in, sign up (name, email and the box for the [consent](screens-texts.md#consent-and-offer), then the password after the letter), forgotten password, new password, accept an invitation (for a new account with the same box): each one form of 400 px in the middle of the page. The name of the product leads to the public first page. `/account`: name, email, password, open sessions, theme, removing the account. C-01.

## For platform administrators

- **"Приборы"** (`/admin/devices`): models with their other names; for each the versions of its profile with state and use. The **profile page** has the sample at the left, as rows of cells, and the fields at the right: clicking a column's title in the sample puts it into the field. "Проверить на образце" shows what an import would give: number, days, values, codes, refused lines, checks. "Опубликовать" is active after a trial of exactly this version. C-23.
- **"Формы"** (`/admin/forms`): templates with versions; upload the workbook, fields, "Проверить" gives PDF and Excel of the three made-up journals, "Опубликовать". C-24.
- **"Оплаты"** (`/admin/payments`): four prices with history; find a payer by email, see their terms and payments; enter an invoice; note a refund; have the bank asked about a payment without a result, or settle it by hand. C-25.
- **"Доступы"** (`/admin/support`): organisations that opened access, with note and end; "Войти".

## Where smaller actions are

| Action | Where | Label |
| --- | --- | --- |
| Move the end of a period, undo it; split, undo it | period, "Ещё" | "Перенести конец", "Вернуть конец"; "Разделить", "Соединить части" |
| Take a typed value back | the day | "Убрать введённое" |
| Change or take back the supplier's heat | period, totals, beside the figure | "Изменить", "Убрать" |
| Take a mark back | period, beside the newest mark | "Снять отметку" |
| Add a second metering point; rename or archive one | building, below and beside the points | "Добавить ввод"; "Переименовать", "В архив" |
| Restore a building or point | its page, in the strip that says it is archived | "Вернуть из архива" |
| Take a replacement back | building, line of time, beside the newest replacement | "Отменить замену" |
| Hide an old journal | building, in the list | "Скрыть" |
| Leave an organisation | organisation, "Участники" | "Выйти из организации" |
| Stop covering an organisation | subscription, beside its name | "Больше не оплачивать" |
| Swap kept and locked units | subscription, while it is [possible](accounts-subscription.md#renewing-for-fewer-units) | "Выбрать, что оставить" |
| Withdraw an invoice; ask the bank; settle by hand | "Оплаты", beside the payment | "Отозвать счёт"; "Спросить банк"; "Оплачен", "Не прошёл" |

## The first day

Everything is empty after signing up. No page shows an empty table; each says what it is for and has one button. The way is a list that ticks itself off. Until there is an organisation it stands at `/start`, without the left column; then on the month page:

1. "Создайте организацию"
2. "Добавьте дом"
3. "Добавьте прибор и показания на начало"
4. "Загрузите архив прибора"
5. "Закройте первый период"

Beside it: "Пригласить коллег" and "30 дней бесплатно, до 24.01.2027". The list disappears after the first closed period, or by a click.

## What the product tells unasked

The kinds of messages, when they go out and to whom are in [accounts.md](accounts.md#what-people-are-told), the texts in [screens-messages.md](screens-messages.md#messages-and-mail). The bell shows a number and a list; each message leads to the page where something can be done. It disappears when the cause is gone, read or not.

The numbers of the bell and beside "Файлы" are asked for with each change of page, after each action, and when the window comes to the front again; not on a timer (mine). A new version is noticed by [any answer](api.md#conventions), a closed or lapsed organisation by the first one that is refused.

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
| Not saved | a refusal with a reason stands beside the field or in the dialog. Otherwise a notice with "Повторить", which stays until everything is saved ([rules](#what-is-not-saved-yet)) |

### What is not saved yet

The browser keeps a request that got no answer or an `internal` as long as the page of the product is open; sending it twice [does no harm](api.md#repeating-a-request) (my own choice, so that no change is lost without a word).

- **No connection:** the request is sent again by itself as soon as there is one, and every 5 seconds until then. That is what "Введённое сохранится" promises.
- **Any other failure** waits for "Повторить".
- One notice stands for all of them, with the text of the newest; "Повторить" sends them in their order. It goes when the last one is saved, and has no button to close it: as long as it stands there, something is missing on the server.
- Whoever saves the same thing again replaces the older request, so that it can't overwrite the newer value.
- Leaving the product with such a request asks, as with a form that isn't saved.

How one state follows another, and when a sign of waiting appears, is in [screens-motion.md](screens-motion.md#while-one-waits).

A form keeps what was typed after an error, puts the text beside the field, and moves the focus to the first one. Whoever leaves with unsaved changes is asked.

## Motion

Motion shows where a part came from, that a click was taken, and what has just changed; the digits of a reported number never run. Times, curves and the order of steps are in [screens-motion.md](screens-motion.md). A page has none of its own.

## DTF parts

DTF was made for a site with posts. What it has is used as it is, in [its own sizes](../design/approved.md#sizes-of-dtfs-parts); what it lacks is made from its parts and recorded in [approved.md](../design/approved.md#new-components) first.

| Part of our screens | Made from |
| --- | --- |
| Frame | Header, SidebarNavigation, Search, PopoverMenu for the account and the organisation; on a phone TabBar |
| Buttons, links | Button (`primary` once on a page, `minimal` for the others, `secondary` on coloured ground such as a strip and on a grey box, where the grey one can't be seen, `negative` for what can't be undone), IconButton, LinkButton |
| Forms | Field, Textarea, Select, Radio, Checkbox. A field for numbers is a Field that takes comma and point and shows its unit at the right |
| Title of a page or a surface, tabs of groups and pages | Navbar: a strip with the title or Tabs at the left and the controls at the right, joined to what it belongs to |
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

From 360 px every page can be used: nothing overlaps, every action can be reached, and a table that is too wide scrolls inside its frame with its first column in view. Laid out for the phone are the things done away from the desk: signing in; the month with its groups; the state of a period with blockers and totals; marking a journal as sent, accepted or returned; downloading; the messages; uploading a file; members and invitations; ending an access for support. The rest is laid out for 1 280 px and wider. On a phone the totals of a period come before its days and the chart last; in the table of days the mark stands under the date, heat comes first, and the other columns follow in the form's order. In between DTF's widths hold: the left column disappears below 925 px and the bar at the bottom takes its place.

## Keyboard and accessibility

- WCAG 2.2, level AA. Every page is tested with axe, in both themes.
- Everything works without a mouse. Tab goes from part to part; inside a table of days the arrows move, Home and End go to the ends of a row, Enter opens the day. The focus stays on the row, so that the arrows lead on through the days; Tab goes from it into the panel, where the arrows belong to the fields. Esc closes the day from both and returns the focus to the row of the day that was open last. Where the day is a dialog, the focus goes into it as into every dialog. `/` or Ctrl+K opens the [search](#the-frame).
- One `h1`, which has the focus after each change of page; its text is also the title of the window: "Ноябрь 2026, ул. Барбюса, 18".
- Table heads are real heads; a mark is text for a screen reader too. A change that happens by itself, such as "Файл принят", is announced politely.
- Contrast of text 4.5 to 1, of signs and lines that mean something 3 to 1. No meaning by colour alone.
- Numbers, dates and units look the same everywhere: `1 234,50 Гкал`, `22.10.2026`, `24.10–23.11.2026`, a no-break space (U+00A0) between thousands and before the unit.
