# Many buildings

Summary: the round of someone with 50 buildings: which one needs them first, many files at once, and closing, printing and marking many journals.
Read this when: you build or judge the page of the month, an upload of several files, or an action on several journals.
Status: settled

## Purpose

**The problem.** One journal takes 4 minutes on average, by the owner's estimate, and a larger company has 50 buildings, all due within a few days.

**Whose job.** The journal keeper's, for all their buildings in the few days between the end of a period and the supplier's date. It is done when every journal is handed in on time and nobody had to keep a list beside the product.

[A month](month.md) holds for each building, [Working pages](../pages/working-pages.md) for each page. What the product says by itself is in [Messages and reminders](notifications.md).

**One rule runs through all of it: no building is ever out of sight, and each says the one thing it needs next.** A building nobody mentions is believed to be finished, and [a missed date costs it the month's measured heat](../../research/metering-rules.md#reading-window-deadline-and-missing-days).

## Out of scope

| What | Where it comes |
| --- | --- |
| The first steps on an empty page | [The first day](../customers/first-day.md#the-first-steps) |
| Archiving, due day and supplier, dates of verification | [Buildings and meters](../customers/buildings-and-meters.md) |
| Buildings locked by the subscription | [The subscription](../customers/subscription.md#fewer-buildings-from-the-next-term-on) |
| Fetching archives without a person | after launch (D-11) |

## The monthly round

| Day | The keeper | What is true afterwards |
| --- | --- | --- |
| 24 November, 9:00 | gets one mail: periods ended yesterday, journals are due on the 26th, archives fetched from now on hold every day | |
| | drops a folder with 50 files | one answer in buildings: how many have every day, whose archive ends too early, which have nothing |
| | fetches the few that are missing, settles the few that ask, one after the other | |
| | ticks the rest, looks at what is unusual, closes them | one list, closed on the server, one journal each |
| 25 November | prints one PDF, has the pile signed, takes it to the supplier | |
| | ticks them again and marks them as sent, with one date | the month says that it is finished, and by when it had to be |

## The page of the month

**Job:** name the building to begin with, and see how much is left. One lands here [after signing in](../customers/signing-in.md#signing-in).

### Which periods it shows

- `MANY-01` Those that carry the month's name ([rule](period-days.md#the-days-a-period-has)). Two parts of a split month, or two meters, are two rows.
- `MANY-02` **Before them, with their month written out, periods of earlier months that aren't finished.** So the work is in one place, and October's returned journal isn't forgotten in November.
- `MANY-03` **It must open on the newest month in which a period has ended.** Once nothing in it or before it is left to do, on the running one.
- `MANY-04` **A building without a period this month must be named too**, below the groups: no meter yet, or days between two meters. Otherwise nobody would miss it. An archived building isn't shown and gets no message; what it still owes is [said before archiving](../customers/buildings-and-meters.md#archiving-and-bringing-back).

### The groups

Each period is in the first group that fits.

| Group | Label | It belongs here when |
| --- | --- | --- |
| `decide`, closed | "Нужно решение" | it needs [correcting](corrections.md#readings-that-arrive-after-sending), its journal was returned, or making its files failed |
| `done` | "Готово" | its newest journal is sent or accepted |
| `send` | "Не отправлены" | it is closed otherwise |
| `running` | "Период идёт" | its last day hasn't come, and no question is open; with one it is in `decide` |
| `wait` | "Ждут показаний" | none of its last five days has a reading; for a meter read by hand, there is no reading from the last day or later. Not if the supplier's figure is entered |
| `decide`, open | "Нужно решение" | something in it [keeps it open](month.md#what-keeps-a-period-open) |
| `earlier` | "Ждут прошлый месяц" | only the period before keeps it open |
| `close` | "Можно закрыть" | nothing does |

They are shown in the order `decide`, `wait`, `close`, `earlier`, `send`, `running`, `done`.

- `MANY-05` **Why five days:** with one to four missing at the end the sample's journals were made (E-01), and one can go on with an estimate. More missing means that the file hasn't come. `wait` goes before the questions, because a new file may answer them.
- `MANY-06` An estimate that the next journal settles (D-41) is no reason for `decide`. Otherwise three buildings in four would stand there each month.
- `MANY-07` A missing contract number, an estimate or an expired verification must change no group. The row says it.

<!-- BEGIN GENERATED: groups -->
| On 24 October 2026 | Group |
| --- | --- |
| read up to the 21st, and a check asks about the 10th | `decide` |
| September: returned by the supplier | `decide` |
| sent, then a file with another value for the 10th | `decide` |
| ends on the 28th, and a check asks about the 10th | `decide` |
| read up to the 18th | `wait` |
| read up to the 18th, and a check asks about the 10th | `wait` |
| read by hand, the last time on 21 October | `wait` |
| no file has come | `wait` |
| every day is read | `close` |
| read up to the 21st | `close` |
| read up to the 19th | `close` |
| read up to 3 October, and the supplier's figure is entered | `close` |
| every day is read except the 12th, which is estimated | `close` |
| split: the second part is read up to the 21st | `close` |
| read by hand on 24 October | `close` |
| October of the same meter: every day is read | `earlier` |
| closed, the journal is made | `send` |
| ends on the 28th, read up to the 23rd | `running` |
| sent with two estimated days, whose readings have come since | `done` |
| split: the first part is sent | `done` |
<!-- END GENERATED -->

All of it is made up; `month_round.json` has the facts.

### What must be visible

- `MANY-08` **At the top: how many journals aren't handed in, how many of them are late, the next date and the days left.** Each number leads to its buildings, whichever group they are in. The date isn't a group of its own: with one supplier all 50 are due on the same day, and it would sort nothing. Inside a group the nearest date comes first, then the address.
- `MANY-09` The number of each group, for the chosen supplier and search, and always of all its rows, not of those loaded.
- `MANY-10` **On a row:** the address, and the metering point if there are several; heat and heat per day; the last day read, so that one knows which archive to ask for; days missing, estimated, typed; the date; the note; and **the first thing to do**, as a link that opens its place. It is the first row that applies in [What keeps a period open](month.md#what-keeps-a-period-open); in `wait` it is a file, after closing the next step of the journal.
- `MANY-11` Files that wait for a decision, with their number, because no building may know them yet.
- `MANY-12` **After the last question of a building the next one of the same group is offered by name**: "Дальше: ул. Садовая, 4. Ещё 3". [Going back to the list](../../research/working-pages.md#seeing-what-needs-me) for each of 50 is what makes the evening long.

`MANY-13` **A note** (D-48) is one line on a period, open or closed, such as "Петров пришлёт акт в четверг". Every member sees it on the row with name and date, and it is never printed. Any keeper may change or remove it.

**Pictures:** [decisions first](../../design/screens/month/month.png), [waiting](../../design/screens/month/month-wait.png), [nothing in a group](../../design/screens/month/month-empty.png), [phone](../../design/screens/month/month-phone.png). [In the owner's window](../../design/screens/frame/low-month.png), [a note](../../design/screens/month/note-dialog.png), [the next building](../../design/screens/month/period-next.png).

## Many files at once

- `MANY-14` Files, or a folder with them, can be dropped anywhere on the page of the month and that of the files. Each is [read by itself](month.md#reading-the-file): a bad one must never hold up a good one.
- `MANY-15` **An upload must be kept as one thing with one answer** (D-48), which everybody in the organisation finds again: who, when, which files, and what became of each. What the files did stays as it was. What is still missing is always shown as it is now.
- `MANY-16` **The answer must be given in buildings, not in files.** Every building is counted once, with the worst of its periods, so that the numbers add up to all buildings, also those no file came for:

<!-- BEGIN GENERATED: after-upload -->
19 buildings: for 1 nothing is read, for 7 the archive ends too early, 1 lacks a day in between, 3 have every day, 4 need no file, for 2 the period still runs, 1 has no period.
<!-- END GENERATED -->

- `MANY-17` "Every day" means up to the period's last day. While that day still runs no meter has it: then the answer goes up to yesterday, and says from when the last day can be had.
- `MANY-18` **Archives that end too early must be named together, while there is still time to fetch them again.** The way out comes in [the order of the three ways](month.md#missing-days-at-the-end), a newer file first, if the meter has the days by now. The list has address, serial number and last day read, and can be taken along to the basements ([our guess](../../research/people-and-alternatives.md#the-last-days-of-the-month) that somebody walks there).
- `MANY-19` **Of two files of one meter in the same upload, the one that reaches further must count as the later one** (our choice). D-31 lets the later upload win, but here both came with one move of the hand, and the browser's order would decide what people pay. If both end on the same day and say different things about a day, the second waits and asks which is newer. The same file twice is named once.
- `MANY-20` If the connection breaks, files that arrived are read, and the page names the others and sends them again.

**The page of the files** lists every file with building, days, state and result, and on top those that wait. [What a file has done](month.md#what-a-file-has-done) is one click away.

**Pictures:** [dropping](../../design/screens/month/month-drop.png), [files](../../design/screens/files/files.png), [phone](../../design/screens/files/files-phone.png). [After an upload](../../design/screens/month/month-uploaded.png), [which of two files is newer](../../design/screens/files/import-newer.png).

## Closing many

- `MANY-21` Only periods in `close` may be ticked. A period that is closed anew is not among them, because [what changes there](corrections.md#a-closed-period-that-needs-correcting) has to be looked at one by one.
- `MANY-22` **The question before it must put the unusual ones first and say why**: a supplier's figure or a correction for lost hours, a [note of a check](../numbers.md#checks), an expired verification, estimated days (most estimated heat first), typed days, missing contract data. The rest follow as one line that opens. [Nobody reads forty equal rows](../../research/working-pages.md#closing-many-things-at-once).
- `MANY-23` **What is true of all must be said once, above the list.** On the evening of the 23rd every building has an estimated day, and in the sample no contract data exist. As a mark on each row it would hide the one that differs.
- `MANY-24` **If a newer file could still bring the estimated days before the date, it must say so**, with the number of buildings and from which day on.
- `MANY-25` Each row has its heat per day, that of the period before and the change, and the list can be sorted by it. Beside it stands the median change of the buildings, because they all had the same weather. [No percentage raises an alarm](../../research/working-pages.md#checking-a-table-of-numbers).
- `MANY-26` **Each period may be closed only with the figures the question showed** ([rule](month.md#closing)). One whose figures have moved since stays open and says so; the others go on.
- `MANY-27` The list is closed on the server (D-48), in the name of the one who confirmed it. **Before each period their role must be checked again**: if they have lost it, the rest stays open (our choice). A subscription that lapses meanwhile stops nothing, because what was accepted is finished. The list can be stopped; what is closed stays closed. The result names each period that wasn't closed, and why, until somebody has seen it.

**Pictures:** [ticked](../../design/screens/month/month-ticked.png), [the question](../../design/screens/month/month-close-dialog.png), [under way](../../design/screens/month/month-closing.png). [The same sorted by change](../../design/screens/month/month-close-sorted.png), [the result](../../design/screens/month/month-closed.png).

## Printing, handing over, marking

D-48. Without this a keeper with 50 buildings has [250 clicks](../../research/working-pages.md#closing-many-things-at-once) after the last period is closed. Journals can be ticked in `send` and `done`.

- `MANY-28` **One PDF for the printer**, with every ticked journal and its second sheet, in the order of the list. It must be put together from the stored files and make nothing anew (I-02). **On a printer that prints both sides no two journals share a sheet of paper.**
- `MANY-29` **One folder with the Excel files**, one folder inside for each supplier, [names as always](printed-journal.md#the-files).
- `MANY-30` **Sent on one date.** Every journal must get a mark of its own, and the rules for [the date](month.md#the-journal-and-its-marks) hold for each. One that was made anew after the list was shown stays unmarked, with its reason. "Accepted" can be set for several in the same way (our choice); a return needs a reason and is recorded one by one.
- `MANY-31` Downloading must mark nothing as sent: days, a signature and another person may lie between.
- `MANY-32` What is ticked and has no files yet must be named, not left out silently.
- `MANY-33` Viewers may download several at once too, support may not, for the same reason as [the full download](../customers/access.md#support-access) (our choice).

**Pictures:** [ticked](../../design/screens/month/month-send.png), [the PDF](../../design/screens/month/month-print.png), [the date](../../design/screens/month/month-sent-dialog.png), [the answer](../../design/screens/month/month-sent.png).

## Must never happen

- `MANY-34` A period closed or a journal marked that the person didn't have in the list they confirmed.
- `MANY-35` A building that is in no group, no count and no list, without a word.

## Good when

| What a person can tell us | Until then, a session checks |
| --- | --- |
| A keeper with 50 buildings needs less than 50 × 4 minutes for the month | 50 made-up buildings, copies of the sample, go from their files to the last mark; less than one click for each journal after closing |
| Ten seconds after opening the page they name the building to begin with | at 1100 by 530 the top, the groups and the first rows are in the picture |
| A minute after dropping 50 files they name the buildings that still need something | among them one file twice, one of an unknown meter and three that end early; the answer adds up to all buildings |
| Of three planted oddities they have looked at all three before closing | a building with four estimated days, one with half the heat per day of the others, one with a supplier's figure: the first and third stand on top, the second is first when sorted by change |
| Nobody closes, prints or marks a building twice, or forgets one | cut the connection in the middle of closing 40, take the role away in the middle, close one of them in a second window |

With 300 buildings the page keeps [its two seconds](../pages/working-pages.md#speed-and-browsers), and one organisation's evening doesn't slow down [the others](../system/scenarios.md).

## Build order

| Part | One sees | Must match in `month_round.json` |
| --- | --- | --- |
| 1. The month | the groups, with earlier months and buildings without a period | `periods`, `without_period` |
| 2. Many files | a folder goes in, one answer in buildings | `after_upload`, `files_of_one_meter` |
| 3. Closing many | a ticked list, with something that moved in the meantime | |
| 4. Handing over | one PDF, one folder, one date | |
| 5. [Messages](notifications.md) | the mornings of a month's end | `due` |

## Open questions

- Whether journals are printed, signed and handed over in one pile, and whether a supplier wants a list of them to sign. [Nobody has been asked](../../research/working-pages.md#questions-only-people-can-answer).
- How a keeper gets a newer archive, and whether that is a click or a walk.
- How long 50 buildings really take: the times above are ours, and the four minutes the owner's estimate.
