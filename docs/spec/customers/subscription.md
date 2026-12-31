# The subscription

Summary: what a subscription counts, the trial, terms, until when everything works, what stops when nobody pays, fewer buildings, and who covers an organisation.
Read this when: you need to know whether an action is allowed after the paid date, or build anything about units, terms or the trial.
Status: settled

## Purpose

**The problem.** Journals are due from the 23rd to the 26th. A subscription that ends in these days must not keep one from going out, and a trial has to last until the product has shown what it is for.

**Whose job.** The payer's and the administrators': access follows the money without anybody's help, and nobody loses a journal over a late payment.

**One rule runs through all of it: reading and downloading never stop** (D-23).

## Out of scope

| What | Where it comes |
| --- | --- |
| Prices, card, invoice, renewal | [Paying](paying.md#prices-and-sums) |
| Money back, closing an organisation | [Leaving](leaving.md) |

## What is counted

- `SUB-01` A subscription belongs to the user who pays, at most one each (D-36), and covers any number of organisations. It has a **paid number** and a **paid date**, the last day of its last term.
- `SUB-02` **A unit is an active building**, or an active metering point if the subscription counts meters (D-23). A replaced device needs no second unit. At launch only buildings have a price (D-28), and what has none is offered nowhere. Both kinds are counted.
- `SUB-03` Archiving must free a unit at once, but brings no money back. **At the limit only adding may stop** (I-08); whoever adds is told the paid number and who pays.

## The trial

D-26: one building, no card, once for each user. It starts with the first organisation one creates; whoever only accepts an invitation keeps theirs.

- `SUB-04` **Its last day is the day on which a journal is made for a second month**, at the latest 75 days after the first day.
- `SUB-05` **Months are counted, not papers** (our choice): the parts of a split month, a corrected journal and further buildings begin no second one. Otherwise whoever pays early for 50 buildings would end it with the second one of the first evening, and never see an estimate settled, which D-26 is for.
- `SUB-06` Before the journal that ends it, the page must say so, and until when everything works.
- `SUB-07` **Taking an organisation over must start no trial** (our choice). Otherwise colleagues could pass one building round for ever.

<!-- BEGIN GENERATED: trials -->
| Began on 01.10.2026 | Last day of the trial | Everything works until |
| --- | --- | --- |
| October and November are made | 24.11.2026 | 08.12.2026 |
| October is split, two journals on one day | 24.11.2026 | 08.12.2026 |
| October is corrected before November is made | 25.11.2026 | 09.12.2026 |
| only October is made | 15.12.2026 | 29.12.2026 |
<!-- END GENERATED -->

## Until when everything works

D-23. After the paid date, or the trial's last day, **everything works for 14 more days. Reading only never begins from the 20th to the 27th**, when journals are due, but on the 28th. The added days count like the 14. An organisation that nobody covers any more has the same days, but nothing can be added to it. They count from the day it was given up, or from the paid date if that is earlier: giving up buys no time.

<!-- BEGIN GENERATED: works-until -->
| Paid until | 04.10.2026 | 05.10.2026 | 11.10.2026 | 13.10.2026 | 31.12.2026 |
| --- | --- | --- | --- | --- | --- |
| Everything works until | 18.10.2026 | 27.10.2026 | 27.10.2026 | 27.10.2026 | 14.01.2027 |
<!-- END GENERATED -->

All days of a subscription are days in one time zone: that of the first organisation it covered.

### What stops when nobody has paid

| | Trial, paid | The days after | Reading only |
| --- | --- | --- | --- |
| Reading, downloading, [the full download](leaving.md#the-full-download) | yes | yes | yes, without an end |
| Uploading, typing, closing, making a journal, marking it | yes | yes | no |
| Adding a building or point, creating an organisation | up to the limit | up to the limit | no |
| Paying, also with a takeover; no longer covering an organisation | yes | yes | yes |
| Removing members, leaving; one's own name, password, email, account; access for support; archiving, also what is locked; closing the organisation; [a new administrator when none answers](new-administrator.md) and accepting that invitation (D-38) | yes | yes | yes |
| Other invitations, roles, restoring, name and time zone, buildings and meters, contract data, handing a building over | yes | yes | no |

- `SUB-08` **It must follow from the dates, not from a job that has run.** A file taken before is still read.
- `SUB-09` [Mails about work](../journal/notifications.md) must stop, because they would ask for what can't be done. A strip on every page says who pays and how to take over.
- `SUB-10` **The first payment must make everything work again at once.** The periods in between are there, and the keeper fills them from the meter's archive.

## Terms

A **term** is a number of units from a first to a last day.

- `SUB-11` **It starts the day after the last paid or trial day, if the payment comes while everything still works. Later it starts on the day of the payment** (D-26, D-28). The day is the bank's, not the one on which we heard of it (our choice).
- `SUB-12` **Bought during the trial, its units must work at once** (D-26). Its first day is known when the trial ends; until then the page names the latest.
- `SUB-13` A month ends the day before the same day of the next month, a year likewise. Where that day doesn't exist, the month's last one takes its place, and the next term goes back to the first one's day.

<!-- BEGIN GENERATED: terms -->
| Paid | On | Bought | The term |
| --- | --- | --- | --- |
| in the trial, which ends on 24.11.2026 | 10.11.2026 | a year | 25.11.2026 to 24.11.2027 |
| paid until 11.10.2026, everything still works | 26.10.2026 | a month | 12.10.2026 to 11.11.2026 |
| paid until 11.10.2026, reading only | 28.10.2026 | a month | 28.10.2026 to 27.11.2026 |
| the first payment of all | 31.01.2027 | a month | 31.01.2027 to 27.02.2027 |
| its renewal | 27.02.2027 | a month | 28.02.2027 to 30.03.2027 |
<!-- END GENERATED -->

- `SUB-14` **One term may be bought ahead**, once 14 days or fewer are left or if the running one doesn't renew. Its units work from its first day. Otherwise a hundred of them would work free in this one (our choice).

## Fewer buildings from the next term on

D-37. Before the renewal the payer sets a smaller number and names the buildings that stay.

- `SUB-15` On the first day of the new term the others must be **locked**: read-only, with all their points. The page says before [what they still owe](buildings-and-meters.md#archiving-and-bringing-back).
- `SUB-16` If too few were named, those added first fill the rest. If none, those added last are locked.
- `SUB-17` For 14 days, the first one included, the payer may swap; then the choice must stand until the next term.
- `SUB-18` More units unlock those added first, unless the payer names others. A place freed by archiving is given only by the payer.
- `SUB-19` The same holds for a term bought by hand for fewer units than are in use, and for one that counts the other kind.
- `SUB-20` A payer may see buildings of an organisation they don't belong to only as a number (D-01), so there the order of adding decides.

A locked building can be read, downloaded and archived. A file for it waits.

## Who covers an organisation

- `SUB-21` **Taking over** (D-36): an administrator puts an organisation under their own subscription, also while the old one is paid. It needs a paid term with room for all its buildings, the locked ones too, which that unlocks. Both can be one payment; the organisation moves when it is paid. The former payer is told, and nothing is given back.
- `SUB-22` **Giving up:** a payer stops covering an organisation. Its administrators must be told at once and have [the 14 days](#until-when-everything-works).
- `SUB-23` **If a subscription covers nothing any more, it must not renew**, however that came about, and the page offers [the money for the rest of a year](leaving.md#money-back) (our choice). Otherwise somebody pays for years for a closed company.

## Must never happen

- `SUB-24` A job that hasn't run keeps somebody out who has paid, or lets work go on that has ended.

## Pages

Where a picture differs, this text counts.

| Page | Must be visible | More pictures |
| --- | --- | --- |
| [Subscription](../../design/screens/subscription/subscription.png) | paid, used, until when, what comes next and how to stop it; organisations; payments with papers; the company; leaving with money back | [invoice asked for](../../design/screens/subscription/invoice-asked.png), [there](../../design/screens/subscription/invoice-ready.png), [taking over](../../design/screens/organisation/take-over.png) |

## Good when

| What a person can tell us | Until then, a session checks |
| --- | --- |
| Nobody writes to us because a journal couldn't be sent | the clock goes over each row of `works_until`: on the last day a period is closed, on the next it is refused |

## Build order

Part 1 of [Paying](#build-order) comes first: counting and dates.
