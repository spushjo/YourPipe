# The specification

What the product does and how it is built, in eight folders. Start with the question you have; each document says in its first lines what it settles and when to read it.

| You want to | Read |
| --- | --- |
| understand the product | [The product](product/overview.md), then [Journeys](product/journeys.md) |
| build a feature in a module | the rules of [its folder](#modules), its `data.md` and its `api.md`; before the first one also [Architecture](system/architecture.md) and [API](system/api.md) |
| build a page | its [pictures](../design/README.md#pictures), its document in [interface](#interface), [The frame of the product](interface/frame.md) and [How the interface works](interface/frontend.md) |
| build a public page | the folder [public-site](#public-site) |
| know why a number is what it is | [Calculation](modules/periods/calculation.md) and [the comparison with the customer's journal](modules/periods/comparison.md) |
| know what follows in the other modules | [Events and operations](system/events.md) |
| run, release or repair the installation | the folder [operations](#operations) |
| open or repair a pull request | [Git and CI](development/git-and-ci.md) |

Decisions of the owner are in [decisions.md](../discovery/decisions.md), names in the [glossary](../discovery/glossary.md), reasons for the architecture in [docs/adr](../adr/README.md), pictures, sizes and components in [docs/design](../design/README.md).

## New areas

This specification is being rebuilt from documents by module into areas by what a user gets done. [Its method](../research/spec-method.md) says why and in which order. A document directly in this folder is new and counts over one in a folder.

Written so far: none.

## Product

| Document | Settles |
| --- | --- |
| [The product](product/overview.md) | the problem, who uses it, the principles |
| [Journeys](product/journeys.md) | five ways through it, step by step |
| [Capabilities](product/capabilities.md) | what the first version can do and what it leaves out; how success is measured |

## Modules

Every module has the same two files beside its rules. **`data.md`** holds its tables and what is stored in them. **`api.md`** holds its requests, its errors with their Russian texts, and what other modules may ask.

| Module | Rules | Tables | Requests and errors |
| --- | --- | --- | --- |
| `accounts` | [Users](modules/accounts/users.md) · [Organisations, members, buildings](modules/accounts/organisations.md) · [Subscription](modules/accounts/subscription.md) · [Payment](modules/accounts/payment.md) · [Messages and mail](modules/accounts/messages.md) · [Record of changes](modules/accounts/record-of-changes.md) · [Full download](modules/accounts/full-download.md) | [data](modules/accounts/data.md) | [api](modules/accounts/api.md) |
| `metering` | [Metering points and meters](modules/metering/meters.md) · [Readings](modules/metering/readings.md) | [data](modules/metering/data.md) | [api](modules/metering/api.md) |
| `ingestion` | [Files](modules/ingestion/files.md) · [Device profiles](modules/ingestion/device-profiles.md) | [data](modules/ingestion/data.md) | [api](modules/ingestion/api.md) |
| `periods` | [First and last day](modules/periods/dates.md) · [Calculation](modules/periods/calculation.md) · [Closing and correcting](modules/periods/closing.md) · [Comparison with the customer's journal](modules/periods/comparison.md) | [data](modules/periods/data.md) | [api](modules/periods/api.md) |
| `journals` | [Making and sending](modules/journals/making-and-sending.md) · [The printed form](modules/journals/form.md) · [Journal templates](modules/journals/templates.md) | [data](modules/journals/data.md) | [api](modules/journals/api.md) |

## System

What holds for all modules together.

| Document | Settles |
| --- | --- |
| [Architecture](system/architecture.md) | the modules, the path of a request and of an event, adding a module and taking one out |
| [Architecture scenarios](system/scenarios.md) | the twelve situations by which the architecture was chosen |
| [Data](system/data.md) | quantities, units, rounding, what a day is, what is frozen |
| [States and invariants](system/states-and-invariants.md) | every state and who changes it; what must always hold |
| [Storage](system/storage.md) | unique keys, indexes, locks, two people at once |
| [API](system/api.md) | conventions of all requests and errors |
| [Events and operations](system/events.md) | every event and what each module does with it |

## Interface

The working pages, for people who are signed in.

| Document | Settles |
| --- | --- |
| [The frame of the product](interface/frame.md) | what surrounds every page, its states, the DTF parts, phone, keyboard |
| [The month](interface/month.md) · [A period](interface/period.md) · [The other pages](interface/other-pages.md) | what each page shows |
| [Texts](interface/texts.md) | how the interface speaks, and its sentences |
| [How the interface works](interface/frontend.md) | addresses, fetching, forms, failures, weight |
| [Motion](interface/motion.md) · [Motion of whole actions](interface/motion-of-actions.md) | what moves, how fast and in which order |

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
