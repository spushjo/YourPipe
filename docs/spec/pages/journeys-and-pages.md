# Journeys and pages

Summary: the six journeys the product is made for, each drawn from page to page with what can go wrong on the way, and the list of all pages with address, purpose and pictures.
Read this when: you add, change or link a page, wonder where a step leads, or want the whole product at a glance.
Status: settled

## Purpose

**The problem.** Each topic has its own document, and people don't work by topic: one evening of the keeper runs through files, days, closing and printing. Where one document ends and the next begins, a step that nobody owns is easily forgotten.

**Whose job.** Whoever builds or draws a page sees here where people come from, where they go next, and which question the page answers. It is done when no step of the six journeys ends on a page that doesn't say how to go on.

A journey is a goal of a person, not a feature, after [Google's way of describing them](../../research/spec-method.md#how-they-describe-the-interface).

## Out of scope

| What | Where it comes |
| --- | --- |
| What each step must do | the document of its topic, linked in every table |
| What holds on every page: figures, wording, what is never lost, keyboard, phone | [Working pages](working-pages.md) |
| The public pages and their addresses | [Public site](public-site.md#addresses) |
| How a page is built | [How the frontend is built](../system/frontend.md) |
| The journeys as tests, the rare ones too | [Test cases](../development/test-cases.md#the-journeys) |

## The six journeys that count

They were chosen because people go them every month, or because a mistake on them costs money or a customer (our choice). All others matter less: if a page has to serve one of these and something else, these come first.

| | Journey | Who wants it | Why it counts | It works when |
| --- | --- | --- | --- | --- |
| 1 | [From sign-up to the first journal](#1-from-sign-up-to-the-first-journal) | a keeper who doesn't know us | happens once, and decides whether they stay | a stranger has the journal of their own building [within half an hour](../customers/first-day.md#good-when) |
| 2 | [One building's month](#2-one-buildings-month) | the keeper | every month; everything else hangs on it | at most [4 minutes of work](../operations/launch.md#whether-it-succeeds) |
| 3 | [The evening with many buildings](#3-the-evening-with-many-buildings) | the keeper of a larger company | every month, in the last days before the date | [no building forgotten, none done twice](../journal/many-buildings.md#good-when) |
| 4 | [A month with something wrong](#4-a-month-with-something-wrong) | the keeper | rare for one building, usual for fifty; it moves the most money | the keeper [can explain the figure](../journal/hard-months.md#good-when) to the supplier |
| 5 | [A sent journal turns out wrong](#5-a-sent-journal-turns-out-wrong) | the keeper | the supplier has billed by it already | they answer ["why is it more?"](../journal/corrections.md#good-when) from the first screen |
| 6 | [Paying, so that work doesn't stop](#6-paying-so-that-work-doesnt-stop) | who pays | without it no journal goes out, and we earn nothing | [nobody loses a journal](../customers/subscription.md#good-when) over a late payment |

- `FLOW-01` **No step may end in a dead end.** Every page says what comes next, also after a failure, and when nothing is left to do it says so (our choice).
- `FLOW-02` **Whoever is led away in the middle must come back to where they were**: after signing in to [the address they wanted](../customers/signing-in.md#after-signing-in), after adding a meter to what its file has done (our choice).

In the pictures a box is a page or a dialog, a round box is something outside the product, and the words on an arrow are what the person does.

### 1. From sign-up to the first journal

```mermaid
flowchart TD
  SITE[Public page] -->|"Попробовать бесплатно"| UP[Signing up]
  UP --> MAIL([Letter with a link])
  MAIL -->|chooses a password| START[First steps]
  START -->|names the organisation| MONTH[The month, with the first steps]
  MONTH -->|drops the archive| FILE[The file waits for its meter]
  FILE --> ADD[Adding a building]
  MONTH -->|types it first| ADD
  ADD -->|the file is read by itself| PERIOD[The first period, then as in any month]
```

| What can go wrong | What the person finds | Rule |
| --- | --- | --- |
| the letter doesn't come | the address, a hint at the spam, a way to correct it or send again | `START-04` |
| their meter's model is unknown | they learn it before typing anything, and hand us the file | `START-01` |
| the opening day is typed wrong | the days of the first journal, written out before anything is saved | [the opening day](../customers/first-day.md#the-opening-day) |
| the archive begins too late | which days are missing, and until when the meter still has them | [the archive it needs](../customers/first-day.md#the-archive-it-needs) |
| a colleague has an organisation here already | the advice to be invited instead | `START-06` |

### 2. One building's month

```mermaid
flowchart TD
  MAIL([Mail of the morning]) --> MONTH[The month]
  MONTH -->|drops the archive| FILE[What the file has done]
  MONTH -->|the first thing to do| PERIOD[The period]
  FILE --> PERIOD
  PERIOD -->|opens a day| DAY[The day]
  DAY -->|types, corrects, answers a check| PERIOD
  PERIOD -->|days are missing: a newer file| FILE
  PERIOD -->|closes| ASK[The question before closing]
  ASK --> CLOSED[The closed period with its journal]
  CLOSED -->|prints| OUT([Signed and handed over])
  OUT -->|marks as sent| SENT[Sent]
  SENT -->|accepted| DONE[Done]
  SENT -->|returned, with the reason| AGAIN[The journal is made again]
  AGAIN --> CLOSED
```

| What can go wrong | What the person finds | Rule |
| --- | --- | --- |
| the file ends too early | three ways in this order: a newer file, an earlier end, the estimate | [missing days](../journal/month.md#missing-days-at-the-end) |
| the file can't be read, or its meter isn't there | why, and the one thing that solves it | [reading the file](../journal/month.md#reading-the-file) |
| a figure changed while the question was open | nothing is closed, the new figures are shown | `MONTH-10` |
| the connection breaks while closing | that nobody knows yet, then what is true | `PAGE-19` |
| the files of the journal fail | the period stays closed, the files can be asked for again | `MONTH-12` |

### 3. The evening with many buildings

```mermaid
flowchart TD
  MONTH[The month in groups] -->|drops a folder| ANSWER[One answer, counted in buildings]
  ANSWER -->|archives end too early| FETCH([Archives fetched again])
  FETCH --> MONTH
  ANSWER --> DECIDE[A period that asks something]
  MONTH -->|Нужно решение| DECIDE
  DECIDE -->|the next one is offered by name| DECIDE
  DECIDE -->|none is left| MONTH
  MONTH -->|Можно закрыть: ticks them| ASK[The question: unusual ones first]
  ASK --> RUN[Closing on the server]
  RUN --> RESULT[What was closed, and what wasn't and why]
  RESULT --> SEND[Не отправлены: ticks them]
  SEND -->|one PDF| OUT([Signed and handed over])
  OUT -->|one date for all| DONE[The month is finished]
```

| What can go wrong | What the person finds | Rule |
| --- | --- | --- |
| one of fifty files is bad | the other 49 are read, and the bad one has a line | `MANY-14` |
| a building got no file at all | it is counted and named like the others | `MANY-16` |
| a period changes while the list is being closed | it stays open and says so; the others go on | `MANY-26` |
| the browser is closed meanwhile | the server goes on, and the result waits | `MANY-27` |
| a journal was made anew after the list was shown | it stays unmarked, with its reason | `MANY-30` |

### 4. A month with something wrong

```mermaid
flowchart TD
  FILE[What the file has done] -->|names the days the meter stood still| PERIOD[The period: what keeps it open]
  PERIOD -->|hours were lost| CAUSE[Naming the cause, with the act]
  PERIOD -->|no lines, the meter was broken| DEAD["«The meter did not work»"]
  PERIOD -->|missing days beside a standstill| BESIDE[Did it go on like that?]
  PERIOD -->|more than 15 days unread| HEAT[The supplier's figure]
  PERIOD -->|the heat jumps| SPLIT[Splitting the period]
  CAUSE --> READY[Nothing is open any more]
  DEAD --> READY
  BESIDE --> READY
  HEAT --> READY
  SPLIT --> READY
  READY --> TWO[Closing, as in any month]
```

| What can go wrong | What the person finds | Rule |
| --- | --- | --- |
| they don't know which cause to name | what each one makes of the heat; the platform proposes none | `HARD-03` |
| the signed act isn't there yet | it is said and stops nothing; it can be added after sending | `HARD-04` |
| the supplier hasn't sent a figure yet | the period stays open, with the days it has to be for | [the supplier's figure](../journal/hard-months.md#the-suppliers-figure) |
| the readings come after all | the figure stays on record and counts no more, and is asked for again if some days still need one | `HARD-12` |

### 5. A sent journal turns out wrong

```mermaid
flowchart TD
  NEW[A later file, a typed day, a late cause] --> SAME{What changed?}
  SAME -->|only an estimate| LINE[A line in the next journal]
  LINE --> NOTHING[Nothing to do]
  SAME -->|another printed number| TELL[Message, and «Нужно решение» in the month]
  TELL --> DIFF[The period: было, стало, разница]
  DIFF -->|closes anew| PAPER[Исправленный журнал № 1]
  PAPER --> OUT([Signed and handed over])
  OUT -->|marks as sent| NEXT[The next month can be closed]
```

| What can go wrong | What the person finds | Rule |
| --- | --- | --- |
| the change was a mistake and is taken back | the period needs nothing any more, and the message goes | `MSG-13` |
| later months were closed already | each whose figures change is closed anew too, the oldest first | `CORR-06` |
| the journal was never handed over | the new one takes its place and uses up no number | `CORR-05` |
| October's correction isn't marked as sent | November says that this keeps it open, and leads there | [what keeps it open](../journal/month.md#what-keeps-a-period-open) |

### 6. Paying, so that work doesn't stop

```mermaid
flowchart TD
  WHY[Strip, mail, or no room for a building] --> SUB[The subscription]
  SUB --> PAY[Paying: number, length, company]
  PAY -->|renews by itself, or once| BANK([The bank's page])
  PAY -->|Получить счёт| ASKED[Asked for, then there]
  ASKED --> MONEY([Transfer, entered by us])
  MONEY --> PAID[Paid, and until when]
  BANK --> WAIT[Waiting for the bank's answer]
  WAIT -->|paid| PAID
  WAIT -->|not paid, nothing was charged| PAY
  PAID --> MONTH[Back to the month]
```

| What can go wrong | What the person finds | Rule |
| --- | --- | --- |
| the bank doesn't answer | the page says so and can be closed; nothing else is charged meanwhile | `PAY-10`, `PAY-11` |
| the price or the days changed while the page was open | nothing is charged, the new sum is shown | `PAY-02` |
| the one who sees the strip isn't the payer | who pays, and how to take over | `SUB-09` |
| nobody pays | everything works for 14 more days, then reading and downloading without an end | [until when](../customers/subscription.md#until-when-everything-works) |

## All pages behind the sign-in

`FLOW-03` **A page that isn't in this table must not be built.** Whoever adds one adds its row in the same pull request: what it is called, its address, and the one question it answers (our choice). Two pages that answer the same question are one page.

The addresses are our choice. `<…>` stands for an id, and every one under `/o/` begins with the organisation. What else stands in an address is in [Working pages](working-pages.md#addresses).

### For everybody

| Page | Address | The question it answers | What it must do | Pictures |
| --- | --- | --- | --- | --- |
| Signing in, a forgotten password | `/sign-in`, `/forgotten-password` | how do I get in? | [Signing in](../customers/signing-in.md#pages) | [account](../../design/screens/account/README.md) |
| Signing up | `/sign-up` | what do I have to give to try it? | [Signing up](../customers/first-day.md#signing-up) | [account](../../design/screens/account/README.md) |
| Behind a mailed link | `/link` | what does this letter want from me? | [Invitations](../customers/access.md#members-and-invitations), [a new administrator](../customers/new-administrator.md#pages) | [account](../../design/screens/account/README.md) |
| First steps | `/start` | what do I do first? | [The first steps](../customers/first-day.md#the-first-steps) | [the month](../../design/screens/month/README.md) |
| A new organisation | `/organisations/new` | how do I add another company? | [The organisation](../customers/first-day.md#the-organisation) | [computer](../../design/screens/organisation/org-new.png), [phone](../../design/screens/organisation/org-new-phone.png) |
| The account | `/account` | who am I here, and where am I signed in? | [Signing in](../customers/signing-in.md#pages), [removing it](../customers/leaving.md#removing-an-account) | [account](../../design/screens/account/README.md) |
| Messages; at a desk a menu, on a phone a page | `/messages` | what has happened that needs me? | [Messages](../journal/notifications.md#messages-and-the-mail-of-the-morning) | [frame](../../design/screens/frame/README.md) |
| Subscription | `/subscription` | until when is it paid, and for how many? | [The subscription](../customers/subscription.md#pages) | [subscription](../../design/screens/subscription/README.md) |
| Paying | `/subscription/pay` | what will it cost, and for which days? | [Paying](../customers/paying.md#pages) | [subscription](../../design/screens/subscription/README.md) |
| A payment, where the bank leads back to | `/subscription/payments/<payment>` | has it gone through? | [Paying by card](../customers/paying.md#paying-by-card) | [subscription](../../design/screens/subscription/README.md) |

### For the members of an organisation

Everybody in it may open them; [the role](../customers/access.md#who-may-do-what) decides what one can do there.

| Page | Address | The question it answers | What it must do | Pictures |
| --- | --- | --- | --- | --- |
| The month | `/o/<organisation>/month/2026-11` | which building do I begin with, and how much is left? | [The page of the month](../journal/many-buildings.md#the-page-of-the-month) | [the month](../../design/screens/month/README.md) |
| A period, with an open day `?day=2026-10-22` | `/o/<organisation>/periods/<period>` | is it finished, what is missing, can the figures be right? | [A period](../journal/month.md#the-period), [a day](../journal/month.md#a-day) | [a period](../../design/screens/period/README.md) |
| Files | `/o/<organisation>/files` | what came in, and what still waits? | [Many files at once](../journal/many-buildings.md#many-files-at-once) | [files](../../design/screens/files/README.md) |
| A file | `/o/<organisation>/files/<file>` | what does this file mean for the journals? | [What a file has done](../journal/month.md#what-a-file-has-done) | [files](../../design/screens/files/README.md) |
| Buildings | `/o/<organisation>/buildings` | where is this building, and which lacks something? | [Buildings and meters](../customers/buildings-and-meters.md#pages) | [buildings](../../design/screens/buildings/README.md) |
| Adding a building, for administrators | `/o/<organisation>/buildings/new` | what do you need for the first journal? | [The first building](../customers/first-day.md#the-first-building) | [buildings](../../design/screens/buildings/README.md) |
| A building | `/o/<organisation>/buildings/<building>` | what do we know about it? | [Buildings and meters](../customers/buildings-and-meters.md#pages) | [buildings](../../design/screens/buildings/README.md) |
| Organisation, a tab for each: general, members, suppliers, support, history | `/o/<organisation>/organisation`, and below it `/members`, `/suppliers`, `/support`, `/history` | who works here, for whom do we make journals, who changed what? | [Access](../customers/access.md#pages), [Leaving](../customers/leaving.md#pages) | [organisation](../../design/screens/organisation/README.md) |

### For platform administrators

| Page | Address | The question it answers | What it must do | Pictures |
| --- | --- | --- | --- | --- |
| Meter models, one profile | `/admin/devices`, `/admin/devices/<profile>` | which meters can we read, and how? | [Meter models and journal forms](../meters/models-and-forms.md#pages) | [platform](../../design/screens/platform/README.md) |
| Forms, one form | `/admin/forms`, `/admin/forms/<form>` | which journals can we print? | the same | [platform](../../design/screens/platform/README.md) |
| Payments | `/admin/payments` | what waits for us, and what does it cost now? | [Paying](../customers/paying.md#pages) | [platform](../../design/screens/platform/README.md) |
| Accesses, a company's letter | `/admin/support`, `/admin/letters/<letter>` | whom may I help today? | [Access](../customers/access.md#pages), [a letter](../customers/new-administrator.md#the-company-writes-to-us) | [platform](../../design/screens/platform/README.md) |

An unknown address and a page one may not see are [the same page](../../design/screens/frame/not-found.png), with the way to the month.

## How one moves between them

- **The left column** has the five pages one begins with: Месяц, Дома, Файлы, Организация, Подписка. On a phone [a bar at the bottom](../../design/screens/frame/menu-phone.png) has the first three, the messages, and a menu with the rest.
- `FLOW-04` **Every other page must have the arrow back.** It leads to the page one came from, with its scroll and its tab; if a link was opened directly, to the entry of the left column the page belongs to (our choice).
- **The search** leads straight to a building by address, name or serial number ([rule](working-pages.md#what-every-page-shows)).
- **The name of the organisation** in the top bar is the way to another one. It opens that one's month, never the same page with other figures (`PAGE-03`).

## Must never happen

- `FLOW-05` A mail, a message or a strip asks for something and leads to a page where it can't be done.
