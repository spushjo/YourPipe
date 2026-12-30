# The frame of the product

Summary: what surrounds every page, the states every page has, the DTF parts it is made of, what works on a phone, and the rules for keyboard and accessibility.
Read this when: you design or build any page, or decide where something is shown.

What an action does is in the module's documents, who may do it in [Roles](../modules/accounts/organisations.md#roles). The look is that of our own design system, [Approved design](../../design/README.md), which is built on DTF's (D-08, D-09); where the two differ, ours counts. A choice without a source is mine. On all pages, in quotes are the labels as the user reads them; longer texts have a key. A short label that stands in no document is taken from the picture.

## What surrounds a page

| Part | Content |
| --- | --- |
| Top bar | name of the product, the arrow back, the organisation (a menu of all organisations of the user, with "Создать организацию" at its end), at the right a button for the search, the bell with messages, the account menu |
| Left column, 220 px | "Месяц", "Дома", "Файлы" with the number of those that wait, "Организация", and "Подписка" for whoever has one. For a platform administrator a second group: "Приборы", "Формы", "Оплаты", "Доступы" |
| Middle | the page. Tables and forms use the whole width that is left, up to 1 600 px. DTF's reading column of 640 px is kept for the account; the pages for signing in have one surface of 400 px |
| Strips under the top bar | one at a time, the most serious, in this order: "you look as support"; the organisation is closed; lapsed; overdue or without a subscription, for every member, with the day it lapses; access for support is open, for administrators; a new version ([texts](texts.md#strips-and-notices)) |

- **The search** is a button, as in DTF. It opens a field over the darkened page with the results below it; `/` and Ctrl+K open it too, Ctrl+K by the key's place, so that it works in the Russian layout. Up and down choose a result, Enter opens it, Esc, the cross and a click outside close the search and return the focus. It knows address, name and serial number of every building and metering point, filters in the browser what `GET /accounts/buildings` and `GET /metering/points` gave, and leads to the building.
- **The arrow back** stands on every page that is no entry of the left column or, on a phone, of the bar at the bottom. It leads to the page one came from, with its scroll and its tab; if there is none, because a link was opened directly, to the entry of the left column the page belongs to, and from the account or an unknown address to the month (mine).
- The organisation is part of the address (`/o/<id>/…`), so that a link opens the right one and two windows can show two.
- What a role may not do is not shown. What it may do and can't now is shown inactive with the reason beside it, not only in a tooltip.
- Moments are shown in the organisation's time zone, on the pages of the account in the browser's.
- What only changes the view is kept in the browser: the theme, a closed list of first steps, the folded chart.
- A viewer sees the same pages without the actions. Support sees them with a yellow frame and the end of the access.

## What the product tells unasked

The kinds of messages, when they go out and to whom are in [What people are told](../modules/accounts/messages.md#what-people-are-told), the texts in [Texts](../modules/accounts/messages.md#texts). The bell shows a number and a list; each message leads to the page where something can be done. It disappears when the cause is gone, read or not.

The numbers of the bell and beside "Файлы" are asked for with each change of page, after each action, and when the window comes to the front again; not on a timer (mine). A new version is noticed by [any answer](../system/api.md#conventions), a closed or lapsed organisation by the first one that is refused.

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

The browser keeps a request that got no answer or an `internal` as long as the page of the product is open; sending it twice [does no harm](../system/api.md#repeating-a-request) (my own choice, so that no change is lost without a word).

- **No connection:** the request is sent again by itself as soon as there is one, and every 5 seconds until then. That is what "Введённое сохранится" promises.
- **Any other failure** waits for "Повторить".
- One notice stands for all of them, with the text of the newest; "Повторить" sends them in their order. It goes when the last one is saved, and has no button to close it: as long as it stands there, something is missing on the server.
- Whoever saves the same thing again replaces the older request, so that it can't overwrite the newer value.
- Leaving the product with such a request asks, as with a form that isn't saved.

How one state follows another, and when a sign of waiting appears, is in [While one waits](motion.md#while-one-waits).

A form keeps what was typed after an error, puts the text beside the field, and moves the focus to the first one. Whoever leaves with unsaved changes is asked.

## Motion

Motion shows where a part came from, that a click was taken, and what has just changed; the digits of a reported number never run. Times, curves and the order of steps are in [Motion](motion.md). A page has none of its own.

## DTF parts

DTF was made for a site with posts. What it has is used as it is, [taken from its files](../../design/parts.md) in [its own sizes](../../design/sizes.md); what it lacks is made from its parts and recorded in [New components](../../design/components.md) first.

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
- Everything works without a mouse. Tab goes from part to part; inside a table of days the arrows move, Home and End go to the ends of a row, Enter opens the day. The focus stays on the row, so that the arrows lead on through the days; Tab goes from it into the panel, where the arrows belong to the fields. Esc closes the day from both and returns the focus to the row of the day that was open last. Where the day is a dialog, the focus goes into it as into every dialog. `/` or Ctrl+K opens the [search](#what-surrounds-a-page).
- One `h1`, which has the focus after each change of page; its text is also the title of the window: "Ноябрь 2026, ул. Барбюса, 18".
- Table heads are real heads; a mark is text for a screen reader too. A change that happens by itself, such as "Файл принят", is announced politely.
- Contrast of text 4.5 to 1, of signs and lines that mean something 3 to 1. No meaning by colour alone.
- Numbers, dates and units look the same everywhere: `1 234,50 Гкал`, `22.10.2026`, `24.10–23.11.2026`, a no-break space (U+00A0) between thousands and before the unit.
