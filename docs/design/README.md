# Approved design

Status: Approved
Summary: where every approved picture, size and component is, which version of the design they come from, and what is made up in the pictures.
Read this when: you build, change or review a page.

It is approved once the pull request that brought it is merged.

| | |
| --- | --- |
| Design | https://claude.ai/artifact/2VFaVANL4bJ4MpuswTVqLe, version `1798826089-b635`: 396 boards on 9 pages, 6 on another that [move](motion.md), 30 with the [public pages](screens/public-site/README.md) and 2 with [all parts](parts.md). Its folder `project/gen/` has the scripts that draw the boards |
| Built from | DTF's parts, https://claude.ai/artifact/LABy8VSAmegmuUT5JXPdon, version `1798264816-71c6`. Where ours differs, ours counts |

What a page has to achieve is in the [specification](../spec/README.md#what-the-product-must-do): what holds on all of them in [Working pages](../spec/pages/working-pages.md), the rest under "Pages" in the document of its topic. If a picture contradicts them, the text counts. The pictures were rendered from the design's own files in a browser on the author's computer, with the code the design page itself runs.

| You want to | Read |
| --- | --- |
| build or change a page | its [pictures](#pictures), [DTF's parts, taken apart](parts.md) and [their sizes](sizes.md) |
| know how a difficult component reacts: its states, each key, what a screen reader says | [How the difficult components behave](behaviour.md) |
| use or make a component DTF doesn't have | [New components](components.md) |
| know whether a difference from DTF is meant | [Where we leave DTF](departures.md) |
| see how something moves | [Motion to play](motion.md) |
| know which pictures were scored, and which were not | [The review](review.md) |

## Pictures

One folder for each group of pages. Its list says which state each picture shows, and whether there is one for a phone and for the dark theme.

| Pictures | Show | Specified in |
| --- | --- | --- |
| [The month](screens/month/README.md) | the round of the month, closing several, dropping files, the first day | [Many buildings](../spec/journal/many-buildings.md#the-page-of-the-month), [The first day](../spec/customers/first-day.md) |
| [A period](screens/period/README.md) | the days, one day, closing, the line for the month before, a correction, the journal and its marks | [A period](../spec/journal/month.md#pages) |
| [Files](screens/files/README.md) | what a file has done and what it waits for, the list | [What a file has done](../spec/journal/month.md#what-a-file-has-done), [Many files at once](../spec/journal/many-buildings.md#many-files-at-once) |
| [Buildings and meters](screens/buildings/README.md) | buildings, a building, a replaced meter, the closing day | [Buildings and meters](../spec/customers/buildings-and-meters.md#pages) |
| [Organisation](screens/organisation/README.md) | general, members, suppliers, support, record of changes | [Access](../spec/customers/access.md#pages), [Leaving](../spec/customers/leaving.md#pages), [Suppliers](../spec/customers/buildings-and-meters.md#pages) |
| [Subscription](screens/subscription/README.md) | the subscription, paying, adding and dropping units | [The subscription](../spec/customers/subscription.md#pages) |
| [Signing in and account](screens/account/README.md) | signing in and up, a forgotten password, an invitation, the account | [Access](../spec/customers/access.md#pages), [The first day](../spec/customers/first-day.md#pages), [Leaving](../spec/customers/leaving.md#pages) |
| [Platform administration](screens/platform/README.md) | device profiles, forms, payments, accesses | [Meter models and journal forms](../spec/meters/models-and-forms.md#pages), [The subscription](../spec/customers/subscription.md#pages), [Access](../spec/customers/access.md#pages) |
| [Frame, messages, states](screens/frame/README.md) | menus, search, messages, strips, notices, what a page shows when it can't | [Working pages](../spec/pages/working-pages.md) |
| [Public pages](screens/public-site/README.md) | the first page at four widths with its states and steps; prices, an article, the guide, a legal text; contacts, and no such page | [Public site](../spec/pages/public-site.md) |

Of the public pages one of each kind is drawn, and each that looks different. The others are built [from the same parts](../spec/pages/public-site.md#addresses).

## What is made up in the pictures

Days, readings, totals and dates of ул. Барбюса, 18 come from the sample files; October, November and June are the reference results. No figure of theirs was typed: a script put them into the boards. Made up are:

- November [with something in the way](screens/period/period-blocked.png): the heat of 33,90 Gcal on 8 November, V1 of 285,80 typed for the 3rd, and October's corrected journal that nobody has marked as sent;
- the correction of October, 48,00 to 48,07 Gcal. It is the made-up case of [the specification](../spec/journal/corrections.md#readings-that-arrive-after-sending), with 2,79 Gcal on the 21st;
- what is typed on [the panels of a day](screens/period/README.md#a-day), and the slip in one of them;
- [November on its 25th day](screens/period/period-running.png): its days are real, that somebody looks at it then is not; and what happened while [a period was being closed](screens/period/period-close-changed.png) or a day saved;
- the damaged file, the one with commas and the hourly one, because the samples are clean;
- all other addresses (their heat is that of other months of the sample), organisations, suppliers, people, mail addresses, file names, the serial numbers other than 19503113;
- [the journal that came back](screens/period/period-returned.png) and its reason, [the readings that came after the supplier's figure](screens/period/period-supplier-off.png), and who hasn't paid since when; the dates and sums that follow are computed by the reference scripts;
- the price of a meter, 300 ₽ a month and 3 000 ₽ a year. The price of a building is the example of the specification. Neither is a decision about the price.

The month, the buildings and the organisation show a company with 50 buildings, the subscription one with 10. Each picture is right by itself; together they are not one customer. What is made up on the public pages stands [in their folder](screens/public-site/README.md#what-is-made-up).
