# The specification

What the product is for, and what it must do. It is being rebuilt: from documents by module into thirteen areas by what a user gets done ([the method](../research/spec-method.md)). A document directly in this folder is new and counts over every one in a folder. Nine are written. The ones in folders still hold what the other four areas need, and shrink with each.

## The problem

In October 2026 one person makes the heat journal for a building in Vladivostok. They export the archive of the heat meter, paste it into a copy of last month's Excel sheet, type the opening readings from the old sheet, print the form, and have it signed for the heat supplier. That takes 4 minutes on average and up to 10, by the owner's estimate. The supplier bills by this paper, and the residents pay the bill.

The archive ends on 21 October, the period on the 23rd. So the last two rows are copies of the days before, and nothing on the paper says so. This is the rule, not a slip: 19 days in 13 sheets are such copies, with 7.0 % of all the heat reported ([evidence](../discovery/evidence.md#what-is-wrong-in-the-journal), E-01 and E-02). Means count empty rows as zero (E-03), two sheets open in the wrong month (E-04), and 184 hours in which the meter stood still are not mentioned (E-05).

So residents can pay for heat that nobody measured. The managing company signs a paper it can't defend. The supplier can't see which numbers to question.

## Who uses it

| Who | Wants to be finished with | Fears |
| --- | --- | --- |
| **Journal keeper**, in a larger company for many buildings | every journal of the month, before the supplier's date | a mistake found by others, a file that doesn't load on the last day |
| **Who signs** for the managing company; needs no login | one signature on a paper they can explain | answering for a number nobody can trace |
| **Administrator** of an organisation | staff, buildings and payment in order, without thinking of them each month | someone who left still has access; a late payment stops the journals |
| **Platform administrator**, who works for us | a new meter model or form set up without a developer | a profile that reads wrong numbers for everybody at once |
| **Heat supplier**, who only receives the journal | a form they know, complete and in time | a made-up number, or a journal that changes after the bill |

**Viewers** read and download (D-22). One user can belong to several organisations, with another role in each.

## The promise

**From the meter's file to the finished journal in minutes, and every number on it can be explained.**

When two good answers compete, these decide, the first before the second:

1. **An estimate is always recognisable, even if the journal looks worse.** It costs questions from a supplier who never knew that days were filled in.
2. **What was sent never changes.** It costs a line in the next journal for an estimate that was off, and a second paper when a reading was.
3. **Where a number depends on something the platform can't know, it asks a person and doesn't guess.** It costs a period that waits until somebody answers.
4. **Every number leads back to its file and line, to the person who typed it, or to the rule that made it.** It costs a reason typed for each change by hand.
5. **A new meter model, form or price is a setting, not a program.** It costs more building now, and an unusual format still needs a developer.

## The areas

A feature needs its area and what that links to; every feature reads [What always holds](invariants.md).

| Area | What it is about | Until it is written |
| --- | --- | --- |
| **[A month](month.md)** | A keeper takes one building from the meter's file to the sent journal, and the next month settles what was estimated. | **written** |
| **[Numbers](numbers.md)** | How readings become the figures residents pay by, and which readings can't be right. | **written** |
| **[The printed journal](printed-journal.md)** | What the supplier reads, cell by cell, and what the two files must be. | **written** |
| **[What always holds](invariants.md)** | What no feature may break, whatever it does. Also a repeat, two people at once, another organisation's data. | **written** |
| **[Access](access.md)** | Who may see and do what, signing in, support's view and its trace, the record of changes, a building that changes hands. Beside it, [No administrator](no-administrator.md): how a company gets a new one when the only one is gone. Before a second organisation has data here. | **written** |
| **[Working pages](working-pages.md)** | What holds on every page for signed-in people: what stands first, figures and dates, how it speaks, what is never lost, keyboard, phone, motion. | **written** |
| **[Hard months](hard-months.md)** | The meter stood still, failed, was replaced or reset, or more than 15 days were not read. Which days a period has, moving its end, splitting it. | **written** |
| **[Other meters and other forms](new-meter.md)** | A second meter model or journal form without a release; XLS and XLSX; one device with two inputs. Beside it, [Meters that count otherwise](other-meters.md): open systems, running totals, meters read by hand. | **written** |
| **[Many buildings](many-buildings.md)** | The round of someone with 50 buildings: what needs them first, many files at once, closing, printing and marking many. Beside it, [What people are told unasked](told-unasked.md): messages, the mail of the morning, the reminder before the date. | **written** |
| `first-day` | From sign-up to the first journal: organisation, buildings, meters, contract data, old journals. | [The first steps](interface/month.md) · [Signing up, consent](modules/accounts/users.md) · [Organisations and buildings](modules/accounts/organisations.md) · [Meters](modules/metering/meters.md) · [Suppliers, contract data, old journals](modules/journals/making-and-sending.md) |
| `paying-and-leaving` | Trial, subscription and payment, and what lapsing stops. Taking everything out, closing an organisation, removing an account. | [Closing](modules/accounts/organisations.md#organisations) · [Account and personal data](modules/accounts/users.md#removing-an-account) · [Subscription](modules/accounts/subscription.md) · [Payment](modules/accounts/payment.md) · [Messages about it](modules/accounts/messages.md) · [Full download](modules/accounts/full-download.md) |
| `public-site` | The pages for people without an account. | [Public site](#public-site) |
| `operations` | Running it: releases, backups, limits, what wakes a person up. | [Operations](#operations) |

They are built in this order (D-50), all of them before the product opens (D-49).

Decisions of the owner are in [decisions.md](../discovery/decisions.md), names in the [glossary](../discovery/glossary.md), reasons for the architecture in [docs/adr](../adr/README.md), pictures and components in [docs/design](../design/README.md). Why our figures differ from the customer's old journal is in [the comparison](modules/periods/comparison.md).

## What it leaves out

| Left out | Prepared, so that it can be added without rebuilding? |
| --- | --- |
| Fetching readings from meters over a network | yes: what is fetched goes the way of an uploaded file. It is the first thing after launch (D-11) |
| Water and electricity | yes: they can be stored and totalled; estimates, checks and forms for them are missing (D-13) |
| Hourly archives | no: only files with one row per day are read |
| Forms beyond the first two | yes: a form is a template (D-12) |
| Sending to the supplier, electronic signatures | yes: people do both outside and record it (D-20) |
| A login for the supplier | no: they could be invited as a viewer, but would see all buildings |
| Calculating heat from weather and contract load | no: a person enters the supplier's figure (D-16) |
| Reading numbers out of old journals | on purpose: their errors would come along (D-30) |
| Dividing the heat among residents, or their bills | on purpose: the product ends with the accepted journal |
| Reading a file on the public page without an account | yes ([why not now](public-site/pages.md#later)) |
| Other payment providers than T-Bank | yes: they share one payment part (D-27) |

## Product

| Document | Settles |
| --- | --- |
| [Journeys](product/journeys.md) | the journey that isn't written anew yet, step by step |
| [Capabilities](product/capabilities.md) | what the first version can do beyond the month; how success is measured |

## System

What holds for the whole program, and how its parts work together. The tables and requests of the month are the builder's; those of `accounts` stand in [data](modules/accounts/data.md) and [api](modules/accounts/api.md) until their areas are written.

| Document | Settles |
| --- | --- |
| [Architecture](system/architecture.md) | the modules, the path of a request and of an event, adding a module and taking one out |
| [Architecture scenarios](system/scenarios.md) | the twelve situations by which the architecture was chosen |
| [States](system/states-and-invariants.md) | the states of accounts, meters, payments, profiles and templates |
| [Storage](system/storage.md) | locks and their order |
| [API](system/api.md) | conventions of all requests and errors |
| [Events and operations](system/events.md) | every event and what each module does with it |

## Interface

What the pages of the areas still to come show. What holds on all of them is in [Working pages](working-pages.md).

| Document | Settles |
| --- | --- |
| [The first day](interface/month.md) · [The other pages](interface/other-pages.md) | what each page shows; those of one period are in [A month](month.md#the-pages), the page of the month in [Many buildings](many-buildings.md#the-page-of-the-month) |
| [Texts](interface/texts.md) | strips, consent and offer, hints beside fields, dialogs before what can't be undone |

## Public site

| Document | Settles |
| --- | --- |
| [Public pages](public-site/pages.md) | whom they convince, every page, figures and prices, what is measured, tests |
| [Look of the public pages](public-site/look.md) | the first page scene by scene, narrow windows, motion, weight |
| [The pages behind the first](public-site/inner-pages.md) | prices, an article, the guide, a legal text |
| [What the public pages take from Google](public-site/practices.md) | habits that hold up, those we leave out, how far the evidence goes |
| [Search engines](public-site/search.md) | what every page needs to be found; titles and descriptions |
| [Texts of the public pages](public-site/texts.md) | every sentence, or what it has to say and its source |

## Operations

| Document | Settles |
| --- | --- |
| [Environments](operations/environments.md) | what runs where, stand-ins, the test server |
| [Releasing](operations/releasing.md) | a release and its undoing; the list before the first customer |
| [Proxy, headers and limits](operations/proxy-and-limits.md) | what the proxy answers, security headers, limits |
| [Data, backups and mail](operations/data-and-backups.md) | where data lies and how long, backups, sending mail |
| [Monitoring](operations/monitoring.md) | what wakes a person up, the log, the measures of success |
| [Settings](operations/settings.md) | every setting, secret and flag |

## Development

| Document | Settles |
| --- | --- |
| [Repository](development/repository.md) | folders, Make targets, pinned versions |
| [Git and CI](development/git-and-ci.md) | branches, pull requests, checks |
| [Testing](development/testing.md) | the kinds of tests, isolation, proving a screen |
| [Test cases](development/test-cases.md) | expected numbers, the cases of every release, which test holds what |
