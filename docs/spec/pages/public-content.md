# What the public pages say

Summary: what the public pages may claim, what the articles have to say, and where their figures and prices come from.
Read this when: you write a sentence, a figure or a price for a public page, or change a rule that one of them repeats.
Status: waiting for Q-01, Q-05, Q-06, Q-21, Q-24, Q-42, Q-43

## Purpose

**The problem.** A public page repeats rules of the product. If the rule changes and the sentence doesn't, we promise what isn't true.

**Whose job.** Whoever writes for the public pages. It is done when every sentence on them is kept by the product or by us, and nobody can write "you promised".

**One rule runs through all of it: nothing stands there that the product, or we, don't keep.**

## Out of scope

| What | Where it comes |
| --- | --- |
| Addresses, look, weight, being found | [Public site](public-site.md) |
| How the pages are made | [ADR-0011](../../adr/0011-public-pages-as-finished-html.md) |

## Claims

- `CLAIM-01` **A sentence about the product must stand for something that is released.**
- `CLAIM-02` **First comes what others don't offer:** the meter's file is enough, without a modem or a server; and [every number on the paper can be explained](../../research/people-and-alternatives.md#what-they-could-use-instead). Saved time isn't claimed: nobody has measured it.
- `CLAIM-03` **What we don't do must be said as plainly:** we don't fetch readings from the meter (D-11) and don't hand the journal in (D-20). Others [take over the whole job](../../research/people-and-alternatives.md#what-they-could-use-instead), and people will compare.
- `CLAIM-04` **Never:** invented customers, reviews, logos or numbers; "№ 1"; that residents will pay less.

These claims repeat a rule from elsewhere. Whoever changes the rule changes the sentence.

| About | The pages say | Source |
| --- | --- | --- |
| the trial | "Бесплатно до второго журнала, но не дольше 75 дней", one building, no card. "30 дней" nowhere | [D-26](../customers/subscription.md#the-trial) |
| the price | for a building, by the month and by the year. What has no price isn't mentioned, so meters aren't | [D-28](../customers/paying.md#prices-and-sums) |
| who can buy | companies and sole traders (ИП) | D-52 |
| paying | by card; by invoice from 5 000 ₽ on, with the documents bookkeeping needs | [D-27](../customers/paying.md#by-invoice) |
| VAT | whether it is in the price; nothing until the accountant has answered (Q-43) | [research](../../research/accounts-and-law.md#tax-decides-the-price) |
| renewal | the payer chooses it when paying, and can stop it until the charge; three days before, sum and day come by mail | [D-28](../customers/paying.md#renewal) |
| money back | "как написано в оферте" and no more, until the lawyer has worded it | [D-28](../customers/leaving.md#money-back), Q-42 |
| no longer paying | everything works for at least 14 more days; then reading and downloading, without an end | [D-23](../customers/subscription.md#until-when-everything-works) |
| missing last days | they are calculated and marked in the journal; that is our rule and no law's | [D-16](../numbers.md#days-without-readings), a default until a supplier answers Q-01 |
| readings that come later | the difference is a line in the next journal, and the sent one stays as it is | [D-41](../journal/corrections.md#readings-that-arrive-after-sending), a default until a supplier answers Q-24 |
| will my supplier take it? | which forms there are, to be looked at and compared; a further one is set up from a sample; how they see calculated days, one asks them. Never that they will | D-12, a default; Q-01 |
| will my meter be read? | the models whose profile is published, at launch Эльф-03 and ТВ-7; files as CSV, XLS or XLSX with one row for each day, not hourly ones. For another model: upload a file, it waits, we set it up. No promise by when | [D-21](../meters/models-and-forms.md#an-unknown-meter-model) |
| the reminder | a mail before the date names the buildings without a journal. Not "за два дня": before a weekend it comes on Friday | [the reminder](../journal/notifications.md#the-reminder-before-the-date) |
| the data | servers and copies are in Russia; everything can be downloaded, also after the subscription | D-24, [the full download](../customers/leaving.md#the-full-download) |

## What the articles say

Each answers its question in the first paragraph, then shows an example in figures, then how to do it by hand, then in one sentence what the platform does. **It keeps apart what is law, what is only our rule, and what one has to ask the supplier.** At the end: this is an explanation and no legal advice. The day of the last change is shown, and changes only with the text.

| Page | Must say | From |
| --- | --- | --- |
| `/spravka/net-pokazaniy/` | fetch the archive again first: from the day after the period's end it has every day. Otherwise the period ends earlier, or the days are the mean of the last three full ones, marked. Rows copied without a mark hide a difference that nobody settles. No law provides for estimating; ask the supplier | [the three ways](../journal/month.md#missing-days-at-the-end), E-01 |
| `/spravka/punkt-61/` | the formula; it adds heat if the meter failed, nothing if the heat was off; above 360 hours the supplier calculates; a failure is reported within a day. [Courts disagree](../../research/metering-rules.md#lost-hours) on what a managing company owes, and the limit of one hour is ours | [the cause](../journal/hard-months.md#the-cause-of-lost-hours), Q-05 |
| `/spravka/kuby-i-tonny/` | the meter counts volume, the form asks for mass; how one becomes the other, with the densities; how to go on after an old journal with cubic metres in its tonnes | [mass](../numbers.md#mass), Q-06 |
| `/spravka/srednyaya-temperatura/` | an empty row counted as 0 makes every mean wrong; the formula for Excel (`СРЗНАЧЕСЛИ`). Ours is the plain mean of the days on which water flowed, for a closed system; point 20 weights by mass; ask which one the supplier wants | [means](../numbers.md#sums-and-means), Q-21 |
| `/spravka/zamena-pribora/` | note the old meter's last whole day and the new one's readings on the day its act is signed. The days between are in no journal, and the supplier calculates their heat | [another meter](../journal/period-days.md#a-meter-that-is-replaced-or-reset) |
| `/zhurnal-ucheta-tepla/` | the whole form; each column with its unit and its name in the archive; opening plus days is closing; what to check: copied days, empty rows in means, lost hours shown as 0, cubic metres as tonnes, rounded readings | [the form](../journal/printed-journal.md#the-form), [marks](../journal/printed-journal.md#marks), E-01 to E-08 |
| `/pribory/elf-03/` | the columns that are read and those that aren't; that dates may stand month first; the status codes, with the word that their meaning is ours. How the archive is taken out of the device only once somebody who does it has told us | [the file](../journal/month.md#reading-the-file) |

A point of the law is quoted only from the law itself or from [our research](../../research/metering-rules.md), with a link to it.

**The words come first:** [Yandex drops a page that nobody searches for](../../research/public-pages.md#being-found), and nobody has looked yet. Before an article or the guide is written, its words are looked up in Wordstat, with the owner's account, and noted [in the research](../../research/public-pages.md#being-found); without them it isn't begun. If nobody asks its question, its content goes into one that is asked for.

## Where the figures come from

`CLAIM-05` **No figure on a public page is typed, and none is a customer's** (D-15). They belong to a made-up building whose daily readings are those of the pictures; the first page has five more, and a file with three bad lines. `tools/reference/public.py` counts them by the rules of the product into `site.json`, and the pages take them from there when they are built:

<!-- BEGIN GENERATED: site -->
| Page | What the example says |
| --- | --- |
| `/` | six buildings with 54.36, 81.92, 112.07, 47.58, 93.14, 69.40 Gcal; on 14.11.2026 the file of the first has 18.40, and 1.84 follow from volume and temperatures: 70.92 before the day is corrected |
| `/spravka/net-pokazaniy/` | November is 69.40 Gcal, of it 5.06 for 22.11 to 23.11 from 19.11, 20.11, 21.11, 2.53 each; the meter later says 5.03; the line in December is −0.03 |
| `/spravka/punkt-61/` | 20 hours lost on two days, 67.52 Gcal measured: 67.52 if the heat was off, 69.39 if the meter failed, of it 1.87 by the formula |
| `/spravka/kuby-i-tonny/` | on 21 November 203.3 m³ at 79.53 °C are 197.63 t |
| `/spravka/srednyaya-temperatura/` | 74.28 °C in the supply; 69.48 if the two empty rows count as 0 |
| `/spravka/zamena-pribora/` | replaced on 12.11.2026: the old meter closes at 276.54 on 11.11.2026, the new one opens at 1.17 and begins on 13.11.2026; the day between is in neither journal |
<!-- END GENERATED -->

### Prices on a page

A platform administrator changes them at any time, so [they come from the server](../../adr/0011-public-pages-as-finished-html.md#decision) when the page is opened, and the finished page has none.

- `CLAIM-06` While they are on their way nothing else may stand in their place, and nothing moves when they come.
- `CLAIM-07` **If they don't come, the page must say so and how to reach us.** It must never show an old price, 0, or a sum made from one. Nor does it without a script.
- `CLAIM-08` What a year saves must be worked out from the two prices, not written.

## Must never happen

- `CLAIM-09` A figure, name or address of a customer on a public page.

## Good when

| What a person can tell us | Until then, a session checks |
| --- | --- |
| Whoever asked about point 61 has a right answer and has seen the prices | a journey from the article to the prices, the offer and a finished sign-up, counted under that article |
| Nobody writes "you promised" | each row of [the claims](#claims) is found on its pages, "30 дней" on none; every number with a unit equals `site.json`, `density.json` or a rule named in that table |

## Build order

As in [Public site](public-site.md#build-order).

## Open questions

- What managing companies search for, and which claim convinces them. Nobody has been asked.
