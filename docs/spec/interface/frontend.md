# How the interface works

Summary: every address, where one lands after signing in, how data is fetched and brought up to date after an action, what happens when a session ends or the program fails, forms, files, numbers and time, supported browsers and how heavy a page may be.
Read this when: you add a page or a request to one, need to know what a page has to fetch again, handle an error, or change how the interface is built.

What a page shows is in the other documents of this folder, the layers and rules for code are in `.claude/rules/frontend.md`, versions in [Pinned versions](../development/repository.md#pinned-versions). The public pages are a part of their own: [Public pages](../public-site/pages.md). All of this is my own choice unless a source is named.

## Addresses

The proxy answers every address of this table with the same file, `app.html`, and the router does the rest. An address that is in neither this table nor among the [public pages](../public-site/pages.md#pages) is answered with 404 by the proxy.

| Address | Page | For |
| --- | --- | --- |
| `/start` | leads on ([where one lands](#where-one-lands)); without an organisation, the [first steps](month.md#the-first-day) | signed in |
| `/sign-in`, `/sign-up`, `/forgotten-password` | the forms of [signing in](other-pages.md#account-and-signing-in) | nobody signed in; others go to `/start` |
| `/link` | every mailed link: the token stands after `#` | everybody |
| `/organisations/new` | "Создать организацию", also the first of the first steps | signed in |
| `/o/:organisation/month`, `/o/:organisation/month/:month` | [the month](month.md#the-page-of-the-month); without a month the one the server names | members |
| `/o/:organisation/periods/:period` | [a period](period.md#the-page-of-a-period); `?day=2026-10-22` opens a day | members |
| `/o/:organisation/files`, `/o/:organisation/files/:import` | [files](other-pages.md#files); `?state=waiting` | members |
| `/o/:organisation/buildings`, `/o/:organisation/buildings/new`, `/o/:organisation/buildings/:building` | [buildings](other-pages.md#buildings-and-meters) | members; `new` for administrators |
| `/o/:organisation/organisation`, `/o/:organisation/organisation/members`, `/o/:organisation/organisation/suppliers`, `/o/:organisation/organisation/support`, `/o/:organisation/organisation/history` | [organisation](other-pages.md#organisation), a tab for each | members |
| `/subscription`, `/subscription/pay`, `/subscription/payments/:payment` | [subscription](other-pages.md#subscription); paying; one payment, to which the bank leads back | signed in |
| `/account` | name, email, password, sessions, theme | signed in |
| `/messages` | on a phone the messages as a page; from 925 px on it leads to `/start` | signed in |
| `/admin/devices`, `/admin/devices/:profile`, `/admin/forms`, `/admin/forms/:template`, `/admin/payments`, `/admin/support` | [platform administration](other-pages.md#for-platform-administrators) | platform administrators |

- **What stands in the address:** the page, the thing it is about, the open day, the open tab, and in the month `?group=`, `?search=` and `?supplier=`. So a link shows a colleague the same, and the arrow back works. Dialogs, ticks and what is typed are not in it.
- A filter replaces the entry in the browser's history, a page and an open day add one.
- **A mailed link** opens `/link#<token>`. The page takes the token out of the address at once, asks `POST /accounts/link-views` what it is for, and shows: for `sign_up` and `reset_password` the choice of a password, for `change_email` a button "Подтвердить", for an invitation name of the organisation, role, and either the button to join, the form for a new account, or the way to sign in, after which it comes back. Looking at a link uses nothing up, since mail programs open links by themselves.
- A page that needs signing in leads whoever isn't to `/sign-in?next=<address>`, and from there to that address. `next` has to begin with a single `/`; anything else is ignored, so that nobody is led to another site.

### Where one lands

After signing in, `/start` decides, in this order:

1. the address in `next`;
2. the organisation used last in this browser, if the user is still in it; else the one that isn't closed and whose name comes first; else the first closed one: its month;
3. a platform administrator without an organisation: `/admin/devices`;
4. nobody's member: the first steps, with "Создайте организацию" open. After the organisation is made, the same list goes on in its month.

Whoever signed up from an invitation lands in that organisation.

## Data from the server

- **One client,** `shared/api/client.ts`, sends every request. It sets `Origin` by being on the same site, parses each answer with the generated schema, turns an error into a value with `code` and `data`, and notices `X-Version`.
- **TanStack Query** holds everything that comes from the server. A key begins with the organisation: `['o', <organisation>, <module>, <thing>, <parameters>]`, or `['me', …]` and `['admin', …]`. What was fetched counts as old at once (`staleTime: 0`): it is shown while it is fetched again when a page opens, when the window comes to the front, and when the connection returns. Lists that hardly change (`quantities`, `models`, `templates`, `site`) hold for an hour.
- **After every successful change** all keys of this organisation are marked as old, and those on the page are fetched again. One rule instead of a table for each action, because one change reaches several modules: a typed day changes the period, the month, the messages and the record. A change of the account or subscription marks `['me']` and all organisations.
- **What others do** is seen at the next fetch, not at once. A page open for an hour can show old figures, which harms nobody: closing sends the [fingerprint](../modules/periods/data.md#the-fingerprint), changing a day sends `seen`.
- **What background work does** after a change arrives by following the record: an import until it isn't `received`, a journal until it is ready or failed, a payment until it isn't `created`, an export ([pauses](../system/api.md#following-a-task)). When it ends, the keys of the organisation are marked once more. For an import that touched closed periods, and after a correction typed into a closed period, the page fetches again after 2 and after 6 seconds, because `periods.settle` works after that. The same after adding a meter and after restoring a building or point, because their periods are made by an event; until the first one is there, the list says that they are [being made](texts.md#empty-pages).
- **Nothing is shown as saved before the server has said so.** No optimistic change: the numbers come from the server or not at all.
- A read that fails is tried twice more, after 1 and 3 seconds, except for answers with a `code` other than `unavailable` and `internal`. A change is never repeated by the client library; what happens to it is in [What is not saved yet](frame.md#what-is-not-saved-yet).
- When the organisation is changed, its queries are dropped from memory; on signing out, everything is.

## When a session ends

Any answer `platform.sign_in` while a page is open:

1. Over the page appears a dialog with the text of the code, the address already filled in, and the password. The page behind it stays as it is, with everything typed; reads wait.
2. After signing in as the same user, waiting reads go out and changes that weren't saved are sent once more.
3. Whoever signs in as somebody else gets a fresh page at `/start`; what was typed is gone, because it isn't theirs.
4. "Выйти" in the dialog leads to `/sign-in`, with the usual question about unsaved changes.

Signing out in one window is noticed by the others through a `BroadcastChannel`; they go to `/sign-in`.

A role that was taken away, a closed organisation and a lapsed subscription show themselves by a refused request; then `me` and the organisation are fetched again, and buttons and strips follow.

## Forms

- A form is checked by its generated schema when it is sent and, after a first failure, while one types. The rules that need the database are the server's; its `field` leads the text to the same place.
- **Numbers** take comma or point and spaces; the browser turns them into the plain form with a point and sends a string. More than 6 decimals or 12 digits before the point is `format`. **Days** are typed as `ДД.ММ.ГГГГ` or chosen; `1.10.26` is read as 01.10.2026. A field shows what will be sent when one leaves it.
- An id for what a form makes is created when the form opens and used for every attempt, so that sending twice makes one thing. A new form has a new id.
- The button is active except where a document says that it waits for something; what is missing is said after pressing it. While a request is on its way, the button shows it and takes no second click.
- Enter sends a form with one field for text; in a form with several it goes on to the next field, and Ctrl+Enter sends.
- What was typed lives in the page, not in the browser's storage: it may hold somebody's readings, and the computer may be shared.

## Files

- Files are chosen or dropped, any number. The browser refuses an empty one and one above 20 MB itself, with the text of the code, and sends the others three at a time, each with its own id.
- "Загружается" stands beside a file until the answer comes, then the state of the import. There is no percentage: at 20 MB and an ordinary line it takes seconds.
- When the connection breaks, a file is sent again by the rule for [everything unsaved](frame.md#what-is-not-saved-yet), as long as the page is open.
- A download is an ordinary link to the address of the file, so that the browser shows its progress and nothing is held in memory.

## Numbers, time and words

- `shared/lib/format.ts` is the only place that turns a value into text, with the [formats of the screens](frame.md#keyboard-and-accessibility). Values stay strings: the digits of a decimal string are grouped and padded as text and never pass through a JavaScript number. If a value has more decimals than are shown, it is rounded half away from zero on its digits, the [fourth](../system/data.md#units-precision-and-rounding) of the five places.
- A day is a text and stays one. It is never made into a `Date`, which would move it by a time zone. Calculating with days (the days of a month, two days before) works on year, month and day.
- A moment is shown in the time zone of the organisation with `Intl.DateTimeFormat`; the same library gives the names of months and weekdays.
- **Plurals:** the forms of a text are chosen by the Russian rule: 1, 21, 31 … but not 11 the first; 2 to 4, 22 to 24 … but not 12 to 14 the second; everything else, 0 too, the third. The mails in Go use the same rule, and both are tested with 0, 1, 2, 5, 11, 12, 14, 21, 22, 25, 111 and 1 001.
- **Ids** are made by `shared/lib/id.ts`: UUID version 7 from the clock and `crypto.getRandomValues`. The server checks only that it is a UUID; a wrong clock in the browser does no harm.
- **"Написать нам"** opens a letter to `support_email` with a subject such as "Файл не читается: <number of the import>" and nothing else about the organisation.

## When the interface itself fails

- A part of a page that throws an error shows the text of `platform.browser` with "Обновить страницу" in its place; the frame and the other parts go on.
- A file of an older version that is no longer on the server (`vite:preloadError`) leads to the strip "Вышла новая версия". The proxy keeps the files of the release before ([how](../operations/proxy-and-limits.md#what-the-proxy-answers)), so that this is rare.
- An answer that doesn't fit its schema is an error of ours and shown as `platform.internal`.
- Each of the three is reported with [`POST /platform/browser-failures`](../system/api.md#requests), the same one once per page. It holds the kind, the file and line in our bundle, the pattern of the address (`/o/:organisation/periods/:period`) and the version; never the text of the error, which can quote what somebody typed. A new kind wakes [a person](../operations/monitoring.md#what-wakes-a-person-up) like an error of the program.

## Browsers and weight

- Supported are the versions of Chrome, Edge, Yandex Browser, Firefox and Safari of the last two years; Vite builds for `baseline-widely-available`. An older one that knows no modules shows a sentence that is in `app.html`: "Этот браузер устарел. Откройте сайт в новой версии Chrome, Яндекс Браузера, Firefox, Edge или Safari."
- **Weight,** compressed: at most 220 KB of script and 40 KB of style until the month can be used, at most 80 KB more for any other page. Each page is a part of its own that is loaded when it is opened; those of platform administration are loaded by nobody else. `make build` prints the sizes and fails above them.
- Fonts are files of our own, `woff2`, Latin and Cyrillic only, with `font-display: swap`.
- The theme is set by a small script file before anything is drawn, so that nobody sees the wrong one flash.
- Nothing is loaded from another site: the [security policy](../operations/proxy-and-limits.md#headers-of-every-answer) forbids it.
