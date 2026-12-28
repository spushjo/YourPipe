# Approved design

Status: Approved
Summary: where every approved picture, size and component is, which version of the design they come from, and what is made up in the pictures.
Read this when: you build, change or review a page.

It is approved once the pull request that brought it is merged.

| | |
| --- | --- |
| Design | https://claude.ai/artifact/2VFaVANL4bJ4MpuswTVqLe, version `1798481261-7512`: 131 boards on 9 pages, 6 on another that [move](motion.md), 2 with the [first public page](screens/public-site/README.md) and 2 with [all parts](parts.md). The last page, "Public pages, the rejected look", is not approved |
| Look | DTF, https://claude.ai/artifact/LABy8VSAmegmuUT5JXPdon, version `1798264816-71c6` |

What a page contains and says is in the documents of [docs/spec/interface](../spec/README.md#interface). If a picture contradicts them, the text counts. The pictures were rendered from the design's own files in a browser on the author's computer, with the code the design page itself runs.

| You want to | Read |
| --- | --- |
| build or change a page | its [pictures](#pictures), [DTF's parts, taken apart](parts.md) and [their sizes](sizes.md) |
| use or make a component DTF doesn't have | [New components](components.md) |
| know whether a difference from DTF is meant | [Where we leave DTF](departures.md) |
| see how something moves | [Motion to play](motion.md) |
| know which pictures were scored, and which were not | [The review](review.md) |

## Pictures

One folder for each group of pages. Its list says which state each picture shows, and whether there is one for a phone and for the dark theme.

| Pictures | Show | Specified in |
| --- | --- | --- |
| [The month](screens/month/README.md) | the round of the month, closing several, dropping files, the first day | [The month](../spec/interface/month.md) |
| [A period](screens/period/README.md) | the days, one day, closing, a correction, the journal and its marks | [A period](../spec/interface/period.md) |
| [Files](screens/files/README.md) | the list, an import and what it waits for | [Files](../spec/interface/other-pages.md#files) |
| [Buildings and meters](screens/buildings/README.md) | buildings, a building, a replaced meter, the closing day | [Buildings and meters](../spec/interface/other-pages.md#buildings-and-meters) |
| [Organisation](screens/organisation/README.md) | general, members, suppliers, support, record of changes | [Organisation](../spec/interface/other-pages.md#organisation) |
| [Subscription](screens/subscription/README.md) | the subscription, paying, adding and dropping units | [Subscription](../spec/interface/other-pages.md#subscription) |
| [Signing in and account](screens/account/README.md) | signing in and up, a forgotten password, an invitation, the account | [Account and signing in](../spec/interface/other-pages.md#account-and-signing-in) |
| [Platform administration](screens/platform/README.md) | device profiles, forms, payments, accesses | [For platform administrators](../spec/interface/other-pages.md#for-platform-administrators) |
| [Frame, messages, states](screens/frame/README.md) | menus, search, messages, strips, notices, what a page shows when it can't | [The frame of the product](../spec/interface/frame.md) |
| [Public pages](screens/public-site/README.md) | the first page at 1 280 px, its states and steps | [Look of the public pages](../spec/public-site/look.md) |

Of the public pages only the first is drawn so far. Prices, an article, the guide to the journal, a legal text, and the first page on a phone, a tablet and a wide window follow once the owner has approved it.

## What is made up in the pictures

Days, readings, totals and dates of ул. Барбюса, 18 come from the sample files; the closed October, June and the correction are the reference results. Made up are:

- three damaged cells and the heat of 33,90 Gcal on 8 November in the import, because the sample has no refused line;
- all other addresses (their heat is that of other months of the sample), organisations, suppliers, people, mail addresses, file names, the serial numbers other than 19503113;
- the price of a meter, 300 ₽ a month and 3 000 ₽ a year. The price of a building is the example of the specification. Neither is a decision about the price.

The month and the buildings show a company with 50 buildings, the organisation and the subscription one with 9. Each picture is right by itself; together they are not one customer. What is made up on the public pages stands [in their folder](screens/public-site/README.md#what-is-made-up).
