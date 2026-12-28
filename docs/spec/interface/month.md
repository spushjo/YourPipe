# The month

Summary: the monthly round with 50 or 300 buildings, and the first day of a new organisation.
Read this when: you design or build the page of the month.

What surrounds every page is in [The frame](frame.md).

## The page of the month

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
- A split period and one with a moved end stay in the month whose name they carry ([rule](../modules/periods/dates.md#closing-day-and-periods)). A gap between two meters has no row here; it is on the building's page.
- **A row:** address and name; point, if there are several; days of the period; heat; missing, estimated, typed and suspicious days as numbers with a mark; the first thing to do, as a link that opens the right place; due day, with "просрочено" once it has passed and no journal was sent; state of the journal.
- **The first thing to do** is "Загрузить архив" in the group `wait`, and otherwise the first blocker in the order of [Closing](../modules/periods/closing.md#closing), those of `journals` last. `periods.not_over` is passed over, because nobody can do anything about it. For a closed period: "Закрыть заново", "Выбрать" for an offer, "Сделать журнал", "Отметить отправку".
- **Above the table:** month with arrows, the groups as tabs with their numbers, search, supplier. The numbers are those of the whole month for this search and supplier, not of what is loaded. The table is sorted by due date, those without one last, then by address, and loads 50 more at its end.
- **Uploading** works from here: files can be dropped anywhere on the page, and on that of the [files](other-pages.md#files), nowhere else. A strip counts them: "Принято 12", "Ждут решения 2", "Читается 1", each a link. It stays until it is closed or one leaves the page. Files that wait are not in a group, because most of them belong to no known meter; above the tabs stands "Файлы ждут решения: 2" as a link to them.
- Several rows can be ticked in `close` to close them one after another. Before that a dialog lists every building with heat, estimated and typed days, so that nobody closes 40 periods without having seen them. Each is closed by a request of its own with the figures the dialog showed (`fingerprint`); what fails stays, with its reason, and the others go on.
  - A tick belongs to a row one can see: another month, group, search or supplier removes all ticks. Otherwise one would close what is no longer on the screen (mine).
  - The browser sends the requests one after another. Closing can't be undone, so a slip must not decide which periods are closed: until the last answer, Esc and a click outside do nothing, the dialog's button for closing it is inactive, and the browser asks before the page is left. Whoever leaves all the same stops it after the request on its way; what wasn't reached stays open (mine). [Text](texts.md#sentences-on-the-pages)

States: loading; no building yet ([first day](#the-first-day)); nothing in this group; the month lies before the first period; error.

## The first day

Everything is empty after signing up. No page shows an empty table; each says what it is for and has one button. The way is a list that ticks itself off. Until there is an organisation it stands at `/start`, in one column of 640 px without the left column and without the bar at the bottom of a phone, and its first step is open; then on the month page:

1. "Создайте организацию"
2. "Добавьте дом"
3. "Добавьте прибор и показания на начало"
4. "Загрузите архив прибора"
5. "Закройте первый период"

Beside it on the month page: "Пригласить коллег" and "30 дней бесплатно, до 24.01.2027". The list disappears after the first closed period, or by a click.

At `/start` neither is true yet, because [the trial](../modules/accounts/subscription.md#the-trial) begins with the first organisation. There "30 дней бесплатно начнутся, когда вы создадите организацию." stands below the title, but not for somebody who has used their trial. The open step has the form of `/organisations/new`: "Название" with "Так оно будет стоять в журнале." below it, "Часовой пояс" as the browser has it, and "Создать организацию".
