# The specification

What the product must do, and how it is built. This page is the way in: it says where to begin, what each document settles, and how to read one.

## Where to begin

| You | Read, in this order |
| --- | --- |
| are new, or want to know what this is | [Overview](overview.md), then [A month](journal/month.md): the one journey everything else hangs on |
| build a feature | [What always holds](invariants.md), the headings your feature names, [Data model](system/data-model.md) |
| want the technical side | [Architecture](system/architecture.md), [Data model](system/data-model.md), [Requests](system/api.md), [How the frontend is built](system/frontend.md), [Technical targets](system/targets.md), then [Repository](development/repository.md) |
| draw, build or judge a page | [Journeys and pages](pages/journeys-and-pages.md) for its place, [Working pages](pages/working-pages.md) or [Public site](pages/public-site.md), then "Pages" in the document of that topic. [Where the interface is described](#where-the-interface-is-described) has the rest |
| check a number | [Numbers](numbers.md), then [Test cases](development/test-cases.md) |
| run it | [Running the platform](operations/running.md), [Backups and recovery](operations/recovery.md) |

## What the product must do

### For everything

| Document | Settles | Rules |
| --- | --- | --- |
| [Overview](overview.md) | the problem, who uses it, the promise, what is left out | |
| [What always holds](invariants.md) | what no feature may break: a repeat, two people at once, another organisation's data | `I`, `INV` |
| [Numbers](numbers.md) | how readings become the figures residents pay by, and which readings can't be right | `NUM` |

### journal/: from the meter's file to the accepted journal

| Document | Settles | Rules |
| --- | --- | --- |
| [A month](journal/month.md) | one building, from the file to the sent journal: missing days, closing, marks | `MONTH` |
| [Corrections after sending](journal/corrections.md) | readings that come after the journal: a line in the next one, or a corrected journal | `CORR` |
| [Hard months](journal/hard-months.md) | the meter stood still or failed, or more than 15 days were not read | `HARD` |
| [The days of a period](journal/period-days.md) | closing day, moving an end, splitting, a meter that is replaced or reset | `DAYS` |
| [Many buildings](journal/many-buildings.md) | the monthly round of someone with 50: many files, closing, printing and marking many | `MANY` |
| [Messages and reminders](journal/notifications.md) | the mail of the morning, the reminder before the date | `MSG` |
| [The printed journal](journal/printed-journal.md) | what the supplier reads, cell by cell, and what the two files must be | `FORM` |
| [Comparison with the customer's journal](journal/comparison.md) | why our figures differ from the customer's old journal | |

### meters/: other devices, other forms

| Document | Settles | Rules |
| --- | --- | --- |
| [Meter models and journal forms](meters/models-and-forms.md) | a second model or form without a release; one device with two inputs | `MODEL` |
| [Kinds of metering](meters/kinds-of-metering.md) | open systems, running totals, meters read by hand | `KIND` |

### customers/: people, companies, buildings, money

| Document | Settles | Rules |
| --- | --- | --- |
| [The first day](customers/first-day.md) | from sign-up to the first journal, and the forty-nine buildings after it | `START` |
| [Buildings and meters](customers/buildings-and-meters.md) | correcting what was typed, verification, contract data, old journals, archiving | `BLDG` |
| [Access](customers/access.md) | who may see and do what, support's view, the record of changes, a building that changes hands | `ACC` |
| [Signing in](customers/signing-in.md) | passwords, links by mail, sessions, the second factor | `SIGN` |
| [Getting a new administrator](customers/new-administrator.md) | what happens when the only one is gone | `ADMIN` |
| [The subscription](customers/subscription.md) | what is counted, the trial, terms, what stops when nobody pays | `SUB` |
| [Paying](customers/paying.md) | prices, card, renewal, invoice | `PAY` |
| [Leaving](customers/leaving.md) | money back, taking everything out, closing, removing an account, what we keep about people | `LEAVE` |

### pages/: what holds on every page

| Document | Settles | Rules |
| --- | --- | --- |
| [Journeys and pages](pages/journeys-and-pages.md) | the six journeys that count, from page to page; every page with its address and the question it answers | `FLOW` |
| [Working pages](pages/working-pages.md) | for signed-in people: figures and dates, wording, what is never lost, keyboard, phone, motion | `PAGE` |
| [Public site](pages/public-site.md) | for everybody else: addresses, the first page, being found, look and weight | `SITE` |
| [What the public pages say](pages/public-content.md) | what it may claim, the articles, where its figures come from | `CLAIM` |

### operations/: keeping it running

| Document | Settles | Rules |
| --- | --- | --- |
| [Running the platform](operations/running.md) | service targets, alarms, the list of the morning, releases, the daily check | `OPS` |
| [Backups and recovery](operations/recovery.md) | backups, the rehearsal, a lost server, a leak | `REC` |
| [The installation](operations/installation.md) | servers, files from outside, limits, headers, log, mail, settings | `INST` |
| [The launch](operations/launch.md) | what has to be true before real people come in, and whether it succeeds | `LAUNCH` |

## How it is built

### system/: how the parts work together

| Document | Settles |
| --- | --- |
| [Architecture](system/architecture.md) | the modules and what belongs to which, the path of a request and of an event, locks |
| [Data model](system/data-model.md) | the main records, how they hang together, what may never change, the states of a file, a period and a journal |
| [Requests](system/api.md) | what every request shares, and the few whose behaviour is fixed |
| [How the frontend is built](system/frontend.md) | what belongs where in the browser, where state lives, reading, saving and failing, the states of a page |
| [Technical targets](system/targets.md) | every speed, size and time we hold ourselves to, on one page |
| [Architecture scenarios](system/scenarios.md) | the twelve situations by which the architecture was chosen, and is judged when it changes |

### development/: how we work

| Document | Settles |
| --- | --- |
| [Repository](development/repository.md) | folders, Make targets, pinned versions |
| [Git and CI](development/git-and-ci.md) | branches, pull requests, checks |
| [Testing](development/testing.md) | the kinds of tests, isolation, proving a screen |
| [Test cases](development/test-cases.md) | expected numbers, the cases of every release, the test of each invariant, the journeys |

### Where the interface is described

Each question about a page has one place:

| The question | Its place |
| --- | --- |
| What does the person want to finish, and through which pages? | [Journeys and pages](pages/journeys-and-pages.md#the-six-journeys-that-count) |
| What must this page show and do? | "Pages" in the document of its topic |
| What holds on every page: wording, figures, keyboard, phone, motion? | [Working pages](pages/working-pages.md) |
| What does it look like? | [the design](../design/README.md): pictures, parts, sizes, motion |
| How does this component react, to the mouse, to each key, to a failure? | [How the difficult components behave](../design/behaviour.md) |
| How is it built? | [How the frontend is built](system/frontend.md) |
| How fast and how heavy may it be? | [Technical targets](system/targets.md) |
| How is it shown that it works? | [Testing](development/testing.md#how-a-session-proves-that-a-screen-works) |

## How to read a document

Every document of what the product must do has the same parts in the same order, and leaves out those it doesn't need: **Purpose**, **Out of scope**, the rules by topic, **Must never happen**, **Pages**, **Good when**, **Build order**, **Open questions**.

- **A numbered rule is binding**, such as `MONTH-10`. So is a table of rules, and so are the invariants (`I-04`). Examples, reasons and generated tables explain. A test, a review or a pull request names a rule by its number.
- **must** and **must never** leave no choice, and so does a rule in the present tense. **should** is left only for a reason that stands in the pull request. **may** and **can** give the user or the builder a freedom.
- **Must never happen** lists what is forbidden, also where no other rule mentions it.
- **`D-NN`** is a decision of the owner, **`E-NN`** a finding in the customer's files, **`Q-NN`** a question somebody still has to answer. "Our choice" marks a rule without any other source: change it if you know better.
- **`Status: waiting for Q-01`** means that the document can be built as it stands, on a default, and that an answer to Q-01 changes it. `settled` means that no numbered question touches it.
- **What no document says is the builder's to choose**, except a number, stored data, access, the contract between modules, law and money. For those, ask.

## The order of building

All of it is built before the product opens (D-49), in this order (D-50). What stands in brackets is built with what stands before it.

1. [A month](journal/month.md) ([Corrections after sending](journal/corrections.md))
2. [Numbers](numbers.md)
3. [The printed journal](journal/printed-journal.md)
4. [What always holds](invariants.md)
5. [Access](customers/access.md) ([Signing in](customers/signing-in.md), [Getting a new administrator](customers/new-administrator.md)), before a second organisation has data here
6. [Working pages](pages/working-pages.md) ([Journeys and pages](pages/journeys-and-pages.md))
7. [Hard months](journal/hard-months.md) ([The days of a period](journal/period-days.md))
8. [Meter models and journal forms](meters/models-and-forms.md) ([Kinds of metering](meters/kinds-of-metering.md))
9. [Many buildings](journal/many-buildings.md) ([Messages and reminders](journal/notifications.md))
10. [The first day](customers/first-day.md) ([Buildings and meters](customers/buildings-and-meters.md))
11. [The subscription](customers/subscription.md) ([Paying](customers/paying.md), [Leaving](customers/leaving.md))
12. [Public site](pages/public-site.md) ([What the public pages say](pages/public-content.md))
13. [Running the platform](operations/running.md) ([Backups and recovery](operations/recovery.md), [The installation](operations/installation.md), [The launch](operations/launch.md))

## What stands elsewhere

The owner's decisions are in [decisions.md](../discovery/decisions.md), what the customer's files show in [evidence.md](../discovery/evidence.md), open questions in [questions.md](../discovery/questions.md), names in the [glossary](../discovery/glossary.md), the reasons for the architecture in [docs/adr](../adr/README.md), pictures and components in [docs/design](../design/README.md), and why the specification looks like this in [spec-method.md](../research/spec-method.md).

If two sources disagree, the first of these counts: decisions, ADRs, this specification, the design, the code. Whoever finds it says so.
