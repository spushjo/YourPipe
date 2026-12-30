# First and last day

Summary: how the first and last day of a period follow from the closing day, how periods are made anew, and how a person moves an end or splits a period.
Read this when: you make, change or remove periods, or a date of one differs from what somebody expected.

A rule without a source is my own choice.

## Closing day and periods

D-17, D-35. A building has a **closing day**, the day of the month on which its periods end: 1 to 28, or 31 for the last day of the month. 29 and 30 are not offered, because February would need a rule that nobody asked for. An administrator sets it; the sample's is 23.

Each period belongs to one **closing date**, such as 23 October 2026, and ends on it unless somebody moved the end.

- **The first period** of a meter starts the day after its opening day. Its closing date is the first closing day from there on, the start included. The sample's meter with opening readings of 5 October 2026 has the first period 6 to 23 October.
- **Each further one** starts the day after the one before ended. Its closing date is the first closing day **after the closing date of the one before** that is not earlier than its own first day. So a moved end changes one period and the start of the next, and the row of dates goes on: June 2026 belongs to 23 June and ends on the 22nd, July starts on 23 June and belongs to 23 July.
- **The last** can be shorter: it ends with the meter.
- **Month.** A period is named after the month of its closing date: 24 October to 23 November is November. All parts of a split period share the closing date, as in the sample: `10.25` ends on 29 September and says October. Two periods can have the same month in other ways too: a meter replaced in mid-month, or a new closing day.
- **When they exist.** The consumer `periods.begin` makes the periods of every heat meter that was not taken back and whose point and building are not archived: up to the one that contains today, or, for a meter that ended, up to its last day. It runs whenever a meter is added, changed or replaced, a point or building restored, or a new day starts (`accounts.day_started.v1`). A request of `periods` itself, such as a new closing day or a replaced meter, makes them with the same code before it answers. Making them twice makes them once.
- **Without a closing day** a building has no periods. The form for a new building asks for it, with 23 to 25 as examples and nothing filled in, and the building's page says what is missing. Readings are stored meanwhile.
- **A new closing day** counts from the period after the running one: that one keeps its closing date, also in all its parts if it was split, and the next takes the first new closing day after it. From 23 to 28 on 10 November 2026: the running period ends on 23 November, the next one on 28 November and is five days long, the one after on 28 December. The dialog shows these three before it is confirmed. If an end was moved so far that the next period would have more than 34 days, the change is refused (`periods.end`, variant `closing_day`) until the move is undone. As long as no period of the building is closed, all its periods are [made anew](#making-periods-anew) with the new day.

## Making periods anew

A new closing day, a corrected opening day, a replacement and its undoing change periods that exist. Only open ones; a closed one is touched by a person's [correction](../../month.md#readings-that-arrive-after-sending) alone.

1. From the first day concerned on, the periods are computed as if none were there, without moved ends and splits.
2. A computed period that begins on the same day as an existing one of the same meter **is that one**: the row keeps its id and gets the new last day, closing date and month. So its page, its messages and a mail that went out stay its own.
3. An existing one whose first day begins none any more is void (`removed_at`); its page answers `periods.period`. A computed one without a row gets a new row.
4. Causes and typed days belong to days and stay. A supplier's heat counts only for the [days it was entered for](calculation.md#when-a-person-must-enter-the-suppliers-heat), so it has to be entered again if they changed.
5. In the same transaction `periods.periods_changed.v1` names what became void and what got another last day; messages about them [follow](../../system/events.md#consumers).

Moved ends and splits are lost, and the dialog says so. Example: closing day 23, opening day 23 September 2026, October split on 6 October, nothing closed yet. With the closing day 28 the first part, from 24 September, stays and ends on 28 September; the second, from 6 October, is void; new are 29 September to 28 October and the next.

## Moving an end, and splitting

A period has **1 to 34 days**, as many as the form has rows. Every change below is refused if it would leave this period or the next one outside of that (`periods.end`), where a next period that doesn't exist yet counts up to its closing date.

- A keeper may **move the end** of an open period, with a reason (1 to 500 characters). It may be any day up to the meter's last one that keeps the limit. The next period starts the day after and keeps its own end. With a closing day of the 23rd, January can end on 20 January at the earliest, because February would otherwise have more than 34 days, and on 26 January at the latest.
- A keeper may **split** an open period: they name the first day of the second part and the reason. Both Octobers of the sample are split where heating began. The parts are periods like any other: each has its own journal, estimates, means, and its own limit of 15 days. A part can be split again.
- **Between two parts of a split period the border is the split.** Moving the end of the first part changes the day on which the second begins, with a new reason, and is not recorded as a moved end. Undoing the split joins the two parts.
- **The last period of a meter that ended** ends with the meter. Its end can't be moved (`periods.end`, variant `meter`); it can be split.
- A move or split can be undone while both periods concerned are open, under the same limit.
- **The end of a closed period can't be moved by a person.** Its journal may be in the supplier's hands; whoever wants other days asks the supplier first. The one exception is a [replaced meter](closing.md#a-meter-that-is-replaced-or-reset).

A gap between two meters belongs to no period. It is shown between them, with its days.
