# Messages and reminders

Summary: which messages and mails about work the product sends by itself, when, to whom and until when, and the reminder before the supplier's date.
Read this when: you build anything that tells somebody something, or change a due day.
Status: settled

## Purpose

**The problem.** The supplier's date doesn't wait, and [a missed one costs the building the month's measured heat](../../research/metering-rules.md#reading-window-deadline-and-missing-days). But a mail that comes every day isn't read.

**Whose job.** The product's, for [the keeper of 50 buildings](many-buildings.md), who doesn't look in every day. What they pay for is [what they no longer have to watch](../../research/people-and-alternatives.md#what-goes-wrong-in-their-words). It is done when nobody misses a date or a change they could have been told of, and nobody has begun to ignore the mails.

## Out of scope

| What | Where it comes |
| --- | --- |
| Mails that go out at once, because somebody has to act on them or could object: signing in, support, a new administrator | [Access](../customers/access.md), [Getting a new administrator](../customers/new-administrator.md) |
| Payment, and data that will be removed | [Paying](../customers/paying.md#renewal), [Leaving](../customers/leaving.md) |
| How mail is sent, and what works without it | [Mail](../operations/installation.md#mail) |

## Messages and the mail of the morning

**A message** stands on every page until its cause is gone, and then goes by itself. A newer one about the same thing takes its place, and the same thing said of several buildings is one line with their number. It goes to whoever is a member at that moment; who joins later sees the month.

**The mail about work** comes at 9:00 in the organisation's time zone. **There must be at most one a day for each organisation**, whatever has happened, and none if nothing is new (our choice). Otherwise a building with the usual days, 23 and 26, brings two on the same morning.

| What | When | To | Gone when |
| --- | --- | --- | --- |
| a journal is due and isn't sent | [below](#the-reminder-before-the-date) | keepers, administrators | it is sent; the building is archived |
| a period ended and days are missing at its end, or no reading by hand covers it | the morning after its last day | the same | the days are there, or it is closed |
| a closed period [needs correcting](corrections.md#readings-that-arrive-after-sending) | message at once; in the next mail if its journal was sent | the same | it is closed anew, or the change was undone |
| the supplier returned a journal | message at once; next mail | the same, except who recorded it | the journal is made again, or the mark is taken back |
| [a verification](../customers/buildings-and-meters.md#verification) ends (D-46) | 90 and 30 days before; if it is nearer when its date is entered, in the next mail | the same | a later date is there, or the device is gone |
| the register says that [a device is unfit](../customers/buildings-and-meters.md#looking-it-up) (our choice) | message at once; next mail | the same | a later verification is there, or the device is gone |
| the meter's model [has a profile now](../meters/models-and-forms.md#an-unknown-meter-model) | at once, no mail | who handed the file over | its waiting files are read |
| a stored file [was found to have a virus](../operations/installation.md#viruses) (our choice) | at once, no mail | who uploaded it | 60 days have passed: some come once a month |

- `MSG-01` The mail must name each building with its state, first what is late, then what needs a decision. It has one link, to the month, and [no reading](../operations/installation.md#mail).
- `MSG-02` A period that was over before its meter was added must be named in no mail; the month shows it. Otherwise the first mail to a new customer is a list of a year's old dates.
- `MSG-03` It names a thing when there is news of it, not every morning: what is repeated daily isn't read.
- `MSG-04` Whoever wants none may switch the mails about work off, for each organisation. The messages stay.
- `MSG-05` A mail about work that couldn't be sent by the end of its day must be dropped, and what it said counts as not said yet: the next one names it as it is then. So after an outage nobody reads of a date as if it were still to come.
- `MSG-06` While an organisation or a building is [read-only because nobody paid](../customers/subscription.md#what-stops-when-nobody-has-paid), no mail about its work may be sent.
- `MSG-07` Whoever leaves an organisation must get none of its mails any more, also not one that was waiting.

**An example,** made up:

> **Срок 26.11: не сдано 9 журналов**
>
> Нужно решение: ул. Садовая, 4, назвать причину за 2 дня.
>
> Нет показаний: ул. Лесная, 10; ул. Мира, 31. Архивы, снятые с 24.11, содержат весь период.
>
> Можно закрыть: 6 домов.

## The reminder before the date

- `MSG-08` **The date** of a period is the first due day on or after its last day. A month that has no such day has its last one instead.
- `MSG-09` A mail must name the period **two days before, and once more on the day itself**, as long as its journal isn't sent. If one of these mornings is a Saturday or Sunday, it is the Friday before: 26 October 2026 is a Monday, and two days before it nobody is at work. [A supplier's date doesn't move](../../research/people-and-alternatives.md#how-suppliers-take-the-reports) for a weekend.
- `MSG-10` Never before the period's last day, because nothing can be closed until then (D-32).
- `MSG-11` Each of the two must name a period once. If an outage covers both, one mail says that the date has passed.

<!-- BEGIN GENERATED: due-mails -->
| The period ends on | Due day | Due | The mail names it on |
| --- | --- | --- | --- |
| 23.10.2026 | 26 | Monday, 26.10.2026 | Friday, 23.10.2026; Monday, 26.10.2026 |
| 23.11.2026 | 26 | Thursday, 26.11.2026 | Tuesday, 24.11.2026; Thursday, 26.11.2026 |
| 23.12.2026 | 26 | Saturday, 26.12.2026 | Thursday, 24.12.2026; Friday, 25.12.2026 |
| 05.10.2026 | 26 | Monday, 26.10.2026 | Friday, 23.10.2026; Monday, 26.10.2026 |
| 23.10.2026 | 25 | Sunday, 25.10.2026 | Friday, 23.10.2026 |
| 23.10.2026 | 23 | Friday, 23.10.2026 | Friday, 23.10.2026 |
| 23.10.2026 | 5 | Thursday, 05.11.2026 | Tuesday, 03.11.2026; Thursday, 05.11.2026 |
| 28.02.2027 | 31 | Sunday, 28.02.2027 | Sunday, 28.02.2027 |
<!-- END GENERATED -->

The second mail and the Friday are our choice. A building without a due day gets no reminder; the page of the month says how many these are.

## Must never happen

- `MSG-12` A mail names a building of another organisation, or a building to somebody who has left.
- `MSG-13` A message stays although its cause is gone, or asks for something that can't be done yet.

## Good when

| What a person can tell us | Until then, a session checks |
| --- | --- |
| Nobody missed a date they weren't told of | the clock goes from 22 to 27 October and from 22 to 27 November, and each morning's mail is compared with `due` in `month_round.json` |
| After three months a keeper still reads the mail | a whole made-up month with 50 buildings brings at most one a day, and none without news |

**Pictures:** [messages](../../design/screens/frame/messages.png), [phone](../../design/screens/frame/messages-phone.png).

## Open questions

- Which day keepers act on. We found no study that compares one reminder shortly before a date with an earlier one.
