# Working pages

Summary: what holds on every page for signed-in people: what stands there first, how figures are shown and typed, how the product speaks, what is never lost, keyboard, phone, motion and speed.
Read this when: you build, draw or judge any page behind the sign-in.

**Whose job.** The journal keeper's, in the last days of a month. We picture them at a desk, with Excel or a paper beside the browser, and [called away in the middle](../research/working-pages.md#coming-back-after-an-interruption). They want to see at once what is still missing, trust every figure, and lose nothing they typed.

What a page is for stands in its area, how it looks in [the design](../design/README.md). "Our choice" marks a rule without another source.

## What every page shows

1. **The first screen answers the page's question**: which building and month, its state, and the one next thing to do, in the owner's window of 1100 by 530 pixels. [In a low window the frame gives way](../design/screens/frame/low-period.png): it used to take [up to two thirds of it](../research/working-pages.md#seeing-what-needs-me).
2. **Missing is never 0.** The old sheets counted empty rows as 0 and printed 42.70 °C for 75.91 (E-03). No reading, not known yet, still loading and failed each look different, and none of them like a figure.
3. **No figure stands under a name it doesn't belong to.** On the way to another building, month or organisation the old figures leave with the old name, also while the new ones are on their way.
4. **Nothing is hidden silently.** A filtered or shortened list says so and how many there are in all. What is ticked for an action is always in sight: another filter removes the ticks, or somebody closes a period they can't see.
5. **An empty list says whether that is good**: "Показания есть у всех домов", not "Ничего нет".
6. What a role may not do isn't shown. What it may do but can't now is shown, with the reason beside it as text. "Not found" and "no access" are one page (I-01).
7. If one part of a page fails, it says so in its place, and the rest works.
8. The organisation's name is always in sight, because a user can have several, and so is the way to any building by address, name or serial number.

## Addresses

An address names the organisation, the thing, and what is open in it: the day, the tab, the filter. So a link shows a colleague the same, "back" leads to where one was, and two windows can show two organisations. Links stand in mails that people open weeks later: an address once released goes on working (our choice).

The [proxy](installation.md#what-the-proxy-answers) opens the product for these, and a public page or "not found" for others: `/start`, `/sign-in`, `/sign-up`, `/forgotten-password`, `/link`, `/account`, `/messages`, `/subscription`, and everything below `/subscription/`, `/organisations/`, `/o/` and `/admin/`.

## Figures and dates

- **A page shows the digits of the paper.** Two decimals, [rounded as everywhere](numbers.md#units-and-rounding), the unit beside the figure or in the head of its column, and the [words for marks](printed-journal.md#marks) that the journal prints. A sum, mean or difference of reported figures comes from the server; the browser computes none.
- **A day is a date, never a moment.** Seen from Moscow, 23 October in Vladivostok is still 23 October. A moment, such as that of an upload, is shown in the organisation's time zone.
- **A field shows how it understood what was typed as soon as one leaves it, and asks where it doesn't** (our choice). It may be stricter than [the reading of a file](numbers.md#from-a-cell-to-a-value), because the person is there to ask. It never drops a digit or rounds one:

<!-- BEGIN GENERATED: screen -->
| Typed | Is |
| --- | --- |
| `2,81` | 2,81 |
| `2.81` | 2,81 |
| `30 087,5` | 30 087,50 |
| `30087.50` | 30 087,50 |
| `1.292,3` | 1 292,30 |
| `1,292` | asks |
| `1 29,2` | asks |
| `2,8l` | asks |
| nothing | asks |
| `23.10.2026` | 23.10.2026 |
| `1.10.26` | 01.10.2026 |
| `11.05.2026` | 11.05.2026 |
| `11/5/2026` | asks |
| `31.11.2026` | asks |
| `23.10` | asks |

| Stored | Is shown as |
| --- | --- |
| 2.81 | 2,81 |
| 30087.5 | 30 087,50 |
| 1.005 | 1,01 |
| -50.16 | −50,16 |
| -0.004 | 0,00 |
| 0 | 0,00 |
| none | no figure but a word, for a day `нет данных` |
| 2026-10-24 to 2026-11-23 | 24.10–23.11.2026 |
| 2026-10-06 to 2026-10-23 | 06.10–23.10.2026 |
| 2026-12-24 to 2027-01-23 | 24.12.2026–23.01.2027 |
<!-- END GENERATED -->

- `1,292` may be 1.292 or 1 292 m³, and a reading has [at most two decimals](numbers.md#which-value-counts). An [opening reading](first-day.md#the-opening-readings) may have three, so there the comma is always the decimal sign.
- `11/5/2026` is 5 November in a file of the meter and would be 11 May in a field. The message says that it wants the day first, with points.
- All of this is made up; the cases are in `tools/reference/expected/screen.json`.

## How it speaks

To the user as "вы", in Russian, in short sentences without exclamation marks. First what is the matter, then what to do.

| Rule | Not | But |
| --- | --- | --- |
| The keeper's words: дом, прибор, ввод, файл, журнал, поставщик | Импорт объекта завершён | Файл прочитан: ул. Барбюса, 18 |
| A fault names the field or the day, and the way out | Неверное значение | Подача, м³: введите число, например 296,20 |
| A button says what it does | ОК, Да | Закрыть период |
| What is still there is said, when something failed | Ошибка 500 | Ошибка на нашей стороне. Введённое на месте. Если повторится, напишите нам и назовите номер {n} |
| Nobody's gender is guessed | Закрыла И. Петрова | Закрыто: И. Петрова, 23.11.2026 |
| Words follow their number | 21 дней | 1 день, 2 дня, 5 дней, 11 дней, 21 день, 112 дней |

**A sentence is a promise.** "Введённое сохранится" stands only where the program sees to it, "Сохранено" only after the server has said so.

## What is never lost

1. **Nothing looks saved before it is.** No page shows a change as done while the request is on its way.
2. **What was typed stays in its field until it is saved or the person gives it up**: after a refusal, a lost connection, a fault of ours, a new version of the product, or the end of the session. Every way out of a form with something unsaved asks first, including another day in the panel and Esc.
3. **No connection.** The page says so, keeps what was sent to be saved, and sends it again by itself once there is one. A [repeat changes nothing](invariants.md#a-repeat). If a field was saved twice meanwhile, the later value counts. If [somebody else changed it](invariants.md#two-at-once), theirs and one's own stand side by side.
4. **No answer is not a "no".** If the connection breaks while a period is closed, a journal is marked or a payment is made, nobody knows yet whether it happened. The page says that, looks as soon as it can, and shows what is true. It never repeats such a step by itself: the keeper may have thought again (our choice). [Pictures](../design/screens/frame/README.md).
5. **The session ended.** One signs in over the page, and [what was typed is still there](../research/working-pages.md#typing-without-losing-it). If somebody else signs in, nothing of it is left.
6. **Long work belongs to the server**: reading files, making a journal, closing a ticked list (D-48). One may leave, and the page shows on return how far it is and what failed. Only a file that is still on its way needs the page, and the page says so.
7. **What was typed lies in the page and not in the browser's storage**, because it is the organisation's and the computer may be shared (our choice). So closing the window loses it, and the browser's warning [can't be relied on](../research/working-pages.md#typing-without-losing-it). That is bearable only while little is at stake: nothing larger than one day, one meter or one part of a building is saved in one go.

**Must never happen:** a value that somebody saw as saved and that isn't there; a figure sent by one user under the name of another.

## Before something that can't be undone

- Ask only before what can't be taken back, and never for routine: [a question asked forty times isn't read](../research/working-pages.md#closing-many-things-at-once). Everything else is done at once and can be taken back where it was done.
- The question names the thing, its figures, what follows and what stays: "Октябрь 2026, ул. Барбюса, 18: 48,00 Гкал, из них 5,50 расчёт за 22 и 23.10. Закрыть период?" What is unusual comes first.
- The Enter that sent a form or opened the question never answers it. A second click does nothing twice.

## What comes without being asked

- **What needs a person stays until it is done**, at the place where it is done. A message that goes by itself only repeats [what the page shows anyway](../research/working-pages.md#coming-back-after-an-interruption); an error never goes by itself.
- **Nothing that comes by itself moves what one is about to press.** A strip above the page, a file that has been read, a row that now belongs elsewhere: they wait until the pointer and the keys rest.
- A new version is offered and never loads itself over something unsaved.

## Keyboard and screen readers

WCAG 2.2, level AA, in both themes. What a builder misses easily:

- **A day is typed without the mouse**, eyes on the paper: Enter goes on to the next field, as in Excel, and never saves half a day. After saving, the next day that needs something is one key away.
- **The table of days is one stop of the Tab key**; [the arrows move inside it](../research/working-pages.md#keyboard). When a day is closed, the focus is back on its row, and the head that stays in view never covers it.
- No shortcut of a single character. The approved `/` for the search breaks [rule 2.1.4](../research/working-pages.md#seeing-what-needs-me); Ctrl+K stays, also in the Russian layout.
- No meaning by colour alone: each mark has a sign and a word, on the screen as on a black and white copy.
- What changes without a click, such as "Файл прочитан", is announced. The window's title names page, month and address, because keepers have many tabs open.

## On a phone

Everything can be reached and used from a width of 320 pixels, which [level AA asks for](../research/working-pages.md#on-a-phone-and-magnified); that is also a desk at 400 % zoom. Only a table of days may scroll sideways, with its date in view.

Laid out for the phone is what happens away from the desk (our guess, nobody has been watched):

- see how the month stands, and what keeps a period open;
- upload a file that came by messenger, download a journal, mark it as sent, accepted or returned at the supplier's counter;
- read messages; let a colleague in or take their access away; end support's access;
- sign in.

There, state and totals come before the days, and in the table the heat comes first.

## Motion

Motion shows where something came from, that a click was taken, and what has just changed. The owner's rules of 28 December 2026, and what follows from them:

- **Nobody waits for it.** The click counts at once, and the next one is taken while something still moves.
- **The digits of a reported number never run.** Half-way they would show a figure no meter gave. The new one is there at once and is lit for a moment.
- Short, straight and calm: nothing under 150 ms, because then nobody sees what moved, and nothing one waits for over 250. What comes with a motion leaves with one. Every change under the pointer has a transition.
- **The row one clicked stays under the pointer** when its day opens beside the table, and when it closes.
- If the system asks for less motion, fades and colours stay, and nothing glides, grows or turns except the sign of work in progress.

The [table of motions](../design/motion.md#the-motions) has the values; each can be played.

## Speed and browsers

- With 300 buildings, the month's groups and first rows are there within 2 seconds, and what the browser has already is shown at once. The first page one works with loads at most 260 KB, compressed (our choice).
- The browsers of the last two years: Chrome, Yandex Browser, Edge, Opera, Firefox and Safari, [99 % of desks in Russia](../research/working-pages.md#browsers-and-windows). An older one shows a sentence that names newer ones, not a white page.

## Good when

| What a person can tell us | Until then, a session checks |
| --- | --- |
| A keeper who was called away says within ten seconds what is done and what comes next | at 1100 by 530, address, month, state and the next step of each page are in the picture without scrolling |
| Three missing days are typed from paper without touching the mouse or looking up | a journey types three days by keyboard alone, and the stored values are those of the paper |
| Nobody ever has to type something a second time | cut the connection, end the session, let the server fail, and release a new version, each with a half-typed day; then save it |
| After a broken connection the keeper knows whether the period is closed | cut the connection after the request has left, once before and once after the server got it: the page says what is true, and there is one journal |
| A keeper explains every message in their own words | none has a word from the "Not" column, and each error names a way out |
| Somebody at the supplier's counter marks a journal as sent on their phone | the same at 320 pixels, and the whole month by keyboard |

## Not here

| What | Where it comes |
| --- | --- |
| Who may do what, signing in, where one lands, support's view | [Access](access.md) |
| The page of the month, closing and marking many, the messages | [Many buildings](many-buildings.md), [What people are told](told-unasked.md) |
| Readings from the basement: written down there, [typed upstairs](other-meters.md#a-meter-read-by-hand) | [Meters that count otherwise](other-meters.md) |
| Hints beside fields, the first steps | [The first day](first-day.md) |
| A strip about payment, and what lapsing stops | [Paying](paying-and-leaving.md#what-stops-when-nobody-has-paid) |
| The public pages, which share the parts and may do more | [Public site](public-site.md) |

## Not known

- What stands beside the browser on a keeper's screen, and how large that is. 1100 by 530 is the owner's window.
