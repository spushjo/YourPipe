# A month, from the export to the sent journal

Summary: one keeper takes one building from the meter's file to the sent journal, twice: October 2026 with two estimated days, then November, which settles them.
Read this when: you build or judge anything between uploading a file and marking a journal as sent.

**Whose job.** The journal keeper's, at the end of a month. It is done when the journal is with the supplier before the due day, every number on it can be explained, and the next month starts without typing.

**Assumed here:** one organisation, one user who may do everything, one building with one closed heating system. [What always holds](invariants.md) applies all the same.

[Numbers](numbers.md) says how figures are made, [The printed journal](printed-journal.md) what the supplier reads. "Our choice" marks a rule that has no other source.

## The journey

**What is there at the start.** The building with the closing day 23 and the due day 26; the meter Эльф-03 no. 19503113; its opening readings of 5 October 2026, typed from the last Excel journal (D-30):

<!-- BEGIN GENERATED: start -->
heat 146.22 Gcal, supply 30 087.50 m³, return 30 079.62 m³, 3 170.46 hours, masses 0
<!-- END GENERATED -->

The contract data are empty, as in the sample. See [The first day](first-day.md#the-way).

| Day | The keeper | What is true afterwards |
| --- | --- | --- |
| 24 October | uploads the archive, whose last day is the 21st (`tools/reference/expected/history.csv`) | 6 to 21 October are there. Earlier days are not taken, because the platform counts from the 6th, and the keeper is told so |
| | sees that two days are missing | the 22nd and 23rd are estimated and marked |
| | closes, downloads PDF and Excel, has the paper signed, hands it over, marks it as sent | October is frozen, and November opens with its closing reading |
| 23 November | uploads the next archive (`docs/discovery/sources/one_input_example1.csv`) | 34 days: 30 of November, 4 of October. The 22nd and 23rd are now measured |
| | reads what the file has done | November has a line for October; 23 November is still missing |
| | closes November with one estimated day, or waits a day and uploads again | November is frozen |
| | hands the journal over, marks it as sent, later as accepted or returned | December will settle 23 November |

<!-- BEGIN GENERATED: journey -->
|  | October 2026 | November 2026 |
| --- | --- | --- |
| Days | 06.10.2026 to 23.10.2026, 18 days | 24.10.2026 to 23.11.2026, 31 days |
| Read | 42.50 Gcal over 16 days | 89.52 Gcal over 30 days |
| Estimated | 5.50 Gcal, 2 days | 3.52 Gcal, the 23rd |
| Line for the month before | none | +0.09 Gcal |
| **On the journal** | **48.00 Gcal** | **93.13 Gcal** |
| The next month opens at | 194.22 Gcal | 287.35 Gcal |

Lost hours: 0.12 on 26.10.2026, below the hour that asks for a cause.
<!-- END GENERATED -->

## Reading the file

The keeper gives only a file: no building, model or dates. What a file may be is in [Files from outside](operations/proxy-and-limits.md#files-from-outside).

1. **The meter is found by the number inside the file**, `Эльф (19503113)` in its first line, never by the file's name. If no meter has it, the file waits, says why, and is read by itself once the meter is there.
2. **Columns are found by their titles**, here in the second line:

| Title | Is | Title | Is |
| --- | --- | --- | --- |
| `Дата` | the day | `V1_под`, `V1_обр` | supply and return volume, m³ |
| `Наработка` | hours worked | `T1_под`, `T1_обр` | supply and return temperature, °C |
| `Q1_под` | heat, Gcal | `Причина ненаработки` | status codes, joined with `;`. `Ok` means none |

   `Vc`, `Наработка_2` and `Причина ненаработки_2` belong to [a separate water meter](../research/readings-quality.md#files-of-other-meters) (Q-15). They are not read.
3. **Day and month.** The same program writes `10/20/2026` or `20.10.2026`, and `11/5/2026` alone can be either. The order that fits most lines counts; if two fit equally, the one in which more lines follow each other day by day. If that doesn't decide, as with a single line, the keeper chooses.
4. **Whatever [can be read](numbers.md#from-a-cell-to-a-value) is taken**, however it is written, and good lines although others are bad. A line is bad if a value or its day can't be read, if two lines give one day different values, or if a [check](numbers.md#checks) refuses it. It is named with its number, text and fault, and its day is missing until completed. A line with 0 hours of work is never bad: [the meter stood still](numbers.md#a-day-on-which-the-meter-stood-still) (D-44).
5. **Nothing is taken** if more than half of the lines are bad or most days stand on several lines, as in an hourly archive (our choice). The file waits and says why.
6. **The same file again changes nothing.** Between two files with the same day the one uploaded later counts (D-31), whichever was read first. In one upload: [Many files](many-buildings.md#many-files-at-once).

<!-- BEGIN GENERATED: elf-import -->
Result: 34 readings, 20.10.2026 to 22.11.2026, heat 100.80 Gcal, supply 7 167.20 m³, return 7 107.00 m³, 815.88 hours. Line 3 is 20.10.2026: 2.88 Gcal, 296 and 294.6 m³, 75.45 and 65.54 °C, 24 hours.
<!-- END GENERATED -->

## Days that are missing at the end

In 10 of the sample's 13 sheets the file ended one to four days too early (E-01), and [no law provides for estimating](../research/metering-rules.md#reading-window-deadline-and-missing-days) days that merely weren't read. So the page offers three ways, in this order, and the keeper picks (D-16, a default until a supplier answers Q-01):

1. **A newer file.** Say from which day on the meter has the missing days, the day after the period's last, and whether that is before the due day. Never insist: some walk to a basement for it.
2. **An earlier end** (D-17, a default until the contract answers Q-03). The keeper gives a reason. The next period starts the day after and keeps its own end; both must have 1 to 34 days, the rows of the form. The period keeps the name of its month.
3. **The estimate** stands in the open period from the start, marked. Closing with it is the choice, so the closing dialog names the days and their heat.

## What keeps a period open

All of it is shown at once, with its days and the way out.

| Open until | Source |
| --- | --- |
| the period's last day has come | D-32 |
| the meter's earlier period is closed and needs no closing anew | our choice: the opening reading comes from there |
| a day that has no reading, and no [full day](numbers.md#days-without-readings) to estimate it from, is typed | D-16 |
| the keeper has chosen, where a typed value and a file's differ, here or in the period before | D-31 |
| every [check](numbers.md#checks) that asks is answered: right, with a note, or corrected. Also for days outside the period that the settlement or an estimate uses | our choice |
| what [a hard month](hard-months.md) asks is answered: causes, the supplier's figure, days beside a standstill. None in this journey | D-18, D-16, D-42 |
| a corrected journal for the period before is marked as sent | D-25 |
| a returned journal of the period before is replaced | our choice |

**Never a reason:** estimated days, the line for October (D-41), empty contract data (D-20), an expired verification (D-46). They are said before closing.

## Closing

1. **What the keeper saw is what is closed.** If a figure has changed since, nothing is closed and the new ones are shown.
2. Closing freezes every day with its source, all totals, the line for the earlier month, and what the paper says about building, meter and contract. The journal is made from that and never computed again.
3. Closing and making the journal is one action. If the files fail, the period stays closed, and they can be asked for again.
4. The next period opens with the unrounded closing reading. The old sheets typed it anew and lost hours (E-08).

## Readings that arrive after sending

The estimate missed by 0.09 Gcal, and nobody should sign October twice for that. [The trade settles it like this](../research/people-and-alternatives.md#the-last-days-of-the-month).

1. **What was sent never changes** (D-25).
2. **A real reading in place of an estimate becomes a line in the next journal of the same meter** (D-41, a default until a supplier answers Q-24). It needs no action and holds nothing up. The next period opens with the reading the sent journal closed with.

<!-- BEGIN GENERATED: settled -->
| 22 and 23 October 2026 | Heat, Gcal | Supply, m³ | Return, m³ | Supply, t | Return, t |
| --- | --- | --- | --- | --- | --- |
| estimated, in October's journal | 5.50 | 589.66 | 587.26 | 574.54 | 575.42 |
| measured, from November's file | 5.59 | 539.50 | 539.60 | 526.19 | 529.51 |
| difference, in November's journal | +0.09 | −50.16 | −47.66 | −48.35 | −45.91 |
| November's own 31 days | 93.04 | 6 167.43 | 6 107.43 | 6 005.09 | 5 999.03 |
| **November in all** | **93.13** | **6 117.27** | **6 059.77** | **5 956.74** | **5 953.12** |
<!-- END GENERATED -->

3. Each estimated day is settled once, in the first period closed after its reading came. If only the 22nd arrives, November settles the 22nd and December the 23rd. If November is closed already, December settles both.
4. **Anything else that changes a printed number of a closed period needs a corrected journal** (D-25): a later file or a person gives another value for a day that was read. The same value from another file changes nothing, and neither does another status code.
5. The keeper sees what changes, and closes the period anew. If its journal was sent, the new one stands beside it as "Исправленный журнал № 1". If not, it takes the old one's place and uses up no number, so the supplier never misses one (our choice).
6. **A period closed anew is made from everything known by then**, real readings of its estimated days included, and the next journal has no line for it (our choice: one paper for a month must not hold an estimate beside a correction). If later periods were closed already, each whose figures change is closed anew too, the oldest first.
7. If only an estimate was replaced and October has not been handed over yet, the keeper may close it anew, or leave it to November's line. Both months together are the same:

<!-- BEGIN GENERATED: three-ways -->
| Case | October, Gcal | closes at | Line in November | November, Gcal | closes at | Both months |
| --- | --- | --- | --- | --- | --- | --- |
| October was sent with the estimate | 48.00 | 194.22 | +0.09 | 93.13 | 287.35 | 141.13 |
| October was closed, not sent, and closed anew | 48.09 | 194.31 | no line | 93.04 | 287.35 | 141.13 |
| Made up: the file also has 2.79 instead of 2.81 on 21 October, so October is corrected | 48.07 | 194.29 | no line | 93.04 | 287.33 | 141.11 |
<!-- END GENERATED -->

**Must never happen:** a day settled both in a line and in a corrected journal; a sent file replaced; a change of a closed period that nobody is told about.

## The journal and its marks

D-20, a default until a supplier answers Q-07 and Q-08: people sign and deliver outside the platform and record it here.

- **Sent**, with the day it was handed over: from the period's last day to today. If a [correction](#readings-that-arrive-after-sending) is due by now, the journal can still be marked as sent, with a day before that correction arose, because then the paper was out already (our choice).
- **Accepted**, or **returned** with the reason. Offer the reasons [known so far](../research/people-and-alternatives.md#what-goes-wrong-in-their-words); counting them answers Q-08.
- After a return the journal is made again, with today's contract data and, if something changed, new figures. The returned one stays beside it.
- "Sent" can be taken back on the day it was recorded, later marks until a newer journal exists, with a reason and on record (our choice).

## The pages

The approved pictures show look and parts; where one differs, this text counts.

### The period

**Job:** see whether the month is finished, what is missing, and whether the figures can be right; then close it. Until [the month's page](many-buildings.md#the-page-of-the-month) exists, one lands on the earliest unfinished period.

**Must be visible** in the first screen, 1100 by 530 pixels in the owner's browser: address, days, state, the period's heat, and the next thing to do. The chart starts folded, [so that it doesn't push the days away](../research/working-pages.md#seeing-what-needs-me). Then what keeps the period open, the days as on the form with a word for each mark, the line for October under the sum, the totals, the journal.

Beside the heat stands the heat per day, and that of [the same period last year](../research/readings-quality.md#our-checks-tried-on-real-days), or without one of the period before. It is no alarm: the season alone moves it by more.

<!-- BEGIN GENERATED: per-day -->
November 3.00 Gcal a day, October 2.67: +13 %.
<!-- END GENERATED -->

**Good when**

- within ten seconds the keeper says what is still missing, and how much of the heat is estimated;
- one planted error is [found within a minute](../research/working-pages.md#checking-a-table-of-numbers).

**Pictures:** [open](../design/screens/period/period.png), [closing](../design/screens/period/period-close.png), [closed](../design/screens/period/period-closed.png), [with something open](../design/screens/period/period-blocked.png), [November with the line for October](../design/screens/period/period-november.png), [where that line comes from](../design/screens/period/period-line.png).

### A day

**Job:** answer "where does this number come from?", and type or correct a day.

**Must be visible:** the origin of what counts, in one sentence: file, line, who uploaded it and when; or who typed it and why; or which days an estimate is the mean of. In a closed period, value and origin stay as closed, with what is known now beside them. Below, every earlier value with its origin. While somebody types: the days before and after, and what volume and temperatures give as heat. The [checks](numbers.md#checks) run on saving.

**Good when** of ten slips planted by dictation nine are noticed before the day is saved. The checks alone [stop about half](../discovery/evidence.md#candidates-for-further-checks).

**Pictures:** [beside the table](../design/screens/period/period-day.png), [an estimate](../design/screens/period/day-estimate.png), [typing](../design/screens/period/day-entry.png), [a check asks](../design/screens/period/day-check.png), [in a closed period](../design/screens/period/day-closed.png).

### What a file has done

**Job:** know, right after the upload, what this file means for the journals.

**Must be visible:** building, meter, first and last day, then what needs the keeper: a closed period that needs a corrected journal, refused lines, days to check, days still missing at the end. What needs nobody comes last, such as the line for October. A waiting file shows its first rows, its reason, and the one thing that solves it.

**Good when** the keeper, having uploaded November's file, says from this page that 23 November is missing and that October needs nothing from them.

**Pictures:** [read](../design/screens/files/import.png), [damaged](../design/screens/files/import-lines.png), [day or month first](../design/screens/files/import-dates.png), [unknown meter](../design/screens/files/import-meter.png).

### A closed period that needs correcting

**Job:** understand what changed and answer for it. "Было", "стало" and the difference for each day and total that changed, the sum first.

**Good when** the keeper answers "why is it more?" from the first screen, and the supplier from the second sheet.

**Pictures:** [readings changed after sending](../design/screens/period/period-correction.png), with the made-up case [above](#readings-that-arrive-after-sending); [not sent yet](../design/screens/period/period-remake.png).

## The order of building

Each part ends with something one can see and a file in `tools/reference/expected/` that it must match.

| Part | One sees | Must match |
| --- | --- | --- |
| 1. From the file to a number | October's archive goes in, a page shows its days and their heat | the read days of `october.json` |
| 2. A whole month | the two missing days are estimated, the period is closed, November opens | `october.json` |
| 3. The paper | Excel and PDF of October, marked as sent | `form_october.json` |
| 4. The next month | November's archive goes in; the line for October; closing | `readings_export.json`, `november.json`, `form_november.json` |
| 5. What goes wrong | an untidy file, bad lines, an unknown meter, day or month, a typed day against a file, a check that asks, an earlier end | `export_messy.csv`, `october_gap_inside.json`, `heat_check.json` |
| 6. Corrections | October sent, then another value for the 21st | `october_corrected.json`, `november_after_corrected.json`, `form_october_corrected.json`, `form_november_corrected.json`; without sending, `october_remade.json`, `november_after_remade.json` |

## Not here

| What | Where it comes |
| --- | --- |
| Lost hours, a failed or replaced meter, more than 15 missing days, splitting | [Hard months](hard-months.md) |
| Several buildings or files at once, reminders | [Many buildings](many-buildings.md) |
| Adding the building and the meter; verification dates (D-46), contract data, old journals | [The first day](first-day.md); [Buildings and meters](buildings-and-meters.md) |
| XLS, other models, the second form; open systems, meters read by hand | [Other meters](new-meter.md) |
| Keyboard, phone, a lost connection | [Working pages](working-pages.md) |

## Not known

- Whether a supplier takes the estimate (Q-01) and the line in the next journal (Q-24). If not, rule 2 above goes and D-25 applies to estimates too: nearly every month would have a corrected journal.
- How a keeper really works: nobody has watched one, and the times under "Good when" are ours.
