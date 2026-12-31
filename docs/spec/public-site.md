# Public site

Summary: the pages for whoever isn't signed in: whom they convince, what they may claim, every address, where figures and prices come from, how they are found, what we measure.
Read this when: you build, change or judge a public page, or change a rule that one of them repeats.

**Whose job.** Somebody in a managing company (D-51) who makes heat journals by hand, or answers for them. It is done when they know whether this fits their buildings, what it costs and who sells it, and have begun the trial. Whoever it doesn't fit learns that here, not after an evening of typing.

These pages are the owner's main way to win customers (D-39). Look and motion are approved and [drawn](../design/screens/public-site/README.md); where they differ, this text counts ([what they have wrong](../design/screens/public-site/README.md#what-is-wrong-in-them)). How the pages are made is in [ADR-0011](../adr/0011-public-pages-as-finished-html.md). "Our choice" marks a rule that has no other source.

**One rule runs through all of it: nothing stands here that the product, or we, don't keep.**

## Whom it has to convince

| Who comes | Asks | Has to leave with |
| --- | --- | --- |
| the person who makes the journals | does it read my meter's file, and do I get the supplier's form? | their own file dropped into a trial |
| who runs the company | what does it cost, who are you, where is our data? | the price for their number of buildings, and the offer |
| somebody with a question about the journal | why was mine returned; what does point 61 mean? | an answer that is right, and the name of the product |

**One aim:** a person begins the trial. "Попробовать бесплатно" stands in the head and at the end of every page, and no other button has its weight.

## What may be claimed

1. **A sentence about the product stands for something that is released.**
2. **First comes what others don't offer:** the meter's file is enough, without a modem or a server; and [every number on the paper can be explained](../research/people-and-alternatives.md#what-they-could-use-instead). Saved time isn't claimed: nobody has measured it.
3. **What we don't do is said as plainly:** we don't fetch readings from the meter (D-11) and don't hand the journal in (D-20). Others [take over the whole job](../research/people-and-alternatives.md#what-they-could-use-instead), and people will compare.
4. **Never:** invented customers, reviews, logos or numbers; "№ 1"; that residents will pay less.

These claims repeat a rule from elsewhere. Whoever changes the rule changes the sentence.

| About | The pages say | Source |
| --- | --- | --- |
| the trial | "Бесплатно до второго журнала, но не дольше 75 дней", one building, no card. "30 дней" nowhere | [D-26](paying-and-leaving.md#the-trial) |
| the price | for a building, by the month and by the year. What has no price isn't mentioned, so meters aren't | [D-28](paying-and-leaving.md#prices-and-sums) |
| who can buy | companies and sole traders (ИП) | D-52 |
| paying | by card; by invoice from 5 000 ₽ on, with the documents bookkeeping needs | [D-27](paying-and-leaving.md#by-invoice) |
| VAT | whether it is in the price; nothing until the accountant has answered (Q-43) | [research](../research/accounts-and-law.md#tax-decides-the-price) |
| renewal | the payer chooses it when paying, and can stop it until the charge; three days before, sum and day come by mail | [D-28](paying-and-leaving.md#renewal) |
| money back | "как написано в оферте" and no more, until the lawyer has worded it | [D-28](leaving.md#money-back), Q-42 |
| no longer paying | everything works for at least 14 more days; then reading and downloading, without an end | [D-23](paying-and-leaving.md#until-when-everything-works) |
| missing last days | they are calculated and marked in the journal; that is our rule and no law's | [D-16](numbers.md#days-without-readings), a default until a supplier answers Q-01 |
| readings that come later | the difference is a line in the next journal, and the sent one stays as it is | [D-41](month.md#readings-that-arrive-after-sending), a default until a supplier answers Q-24 |
| will my supplier take it? | which forms there are, to be looked at and compared; a further one is set up from a sample; how they see calculated days, one asks them. Never that they will | D-12, a default; Q-01 |
| will my meter be read? | the models whose profile is published, at launch Эльф-03 and ТВ-7; files as CSV, XLS or XLSX with one row for each day, not hourly ones. For another model: upload a file, it waits, we set it up. No promise by when | [D-21](new-meter.md#a-model-nobody-has-set-up-yet) |
| the reminder | a mail before the date names the buildings without a journal. Not "за два дня": before a weekend it comes on Friday | [the reminder](told-unasked.md#the-reminder-before-the-date) |
| the data | servers and copies are in Russia; everything can be downloaded, also after the subscription | D-24, [the full download](leaving.md#the-full-download) |

## The pages

| Address | Page |
| --- | --- |
| `/` | the first page |
| `/vozmozhnosti/` | what the product does, along a month, and what it doesn't |
| `/ceny/` | the trial, the price, what is counted and included, paying, renewal, money back, no longer paying: all in the open, nothing to unfold |
| `/pribory/` | the models that can be read, and what to do with another |
| `/pribory/elf-03/`, `/pribory/tv-7/` | what is read from this model's archive, column by column. A page exists once its profile is published |
| `/zhurnal-ucheta-tepla/` | the guide: the form explained, column by column |
| `/spravka/` and the [articles](#what-the-articles-say) below it | answers |
| `/kontakty/` | who sells it, how to write to us |
| `/oferta/`, `/politika/`, `/soglasie/` | offer, policy, consent |
| any other | 404, with the way to the first page and the articles |

- **An address once released stays.** A page that moves leaves a permanent redirect.
- **The seller** stands at the foot of each page with name, INN and ОГРНИП, as a sole trader (D-57), and in full on `/kontakty/`: address, telephone, email too. [The law asks for name, address and email](../research/public-pages.md#what-the-law-asks-of-the-site), the bank [for all of it](https://www.tbank.ru/business/help/business-payments/internet-acquiring/how-involve/preparing/) before anybody may pay. All of it comes from [settings](operations/settings.md#on-the-server).
- **The legal texts are the lawyer's**, word for word, from the [files the program uses too](first-day.md#what-one-agrees-to). A draft says "Черновик" at its top. **Every version ever in force stays readable at its own address**, `/oferta/<date>/`, because somebody has accepted exactly that one.

### Who is signed in already

`/` leads whoever is signed in to the product. The proxy goes by the cookie `yp_in`, which scripts may read and which proves nothing. It is set and deleted with the [session](access.md#signing-in), and with every answer that says one isn't signed in. On the other pages "Войти" becomes "Открыть". `/?site` shows the first page to everybody.

## The first page

The product itself is what impresses: scene 1 is [the page of the month](many-buildings.md#the-page-of-the-month) of a made-up company, and it works.

- **Nothing in a scene does what the product can't**, or does it with fewer questions: a corrected value needs a reason there too.
- Beside it stands "Дома и числа выдуманы". A file of one's own that is dropped here is neither opened nor sent; one sentence says where to upload it.
- **Step 4 of "Как проходит месяц" changes** (D-41): "Когда придут настоящие показания, разница встанет строкой в следующий журнал. Отправленный не изменится." The two points move, and December gets [its line](#where-the-figures-come-from). November's sum stays, and there is no "Закрыть заново" and no corrected journal.
- **Scene 5 asks how many buildings and how long.** The choice "Что считать" comes back when meters have a price.

## What the articles say

Each answers its question in the first paragraph, then shows an example in figures, then how to do it by hand, then in one sentence what the platform does. **It keeps apart what is law, what is only our rule, and what one has to ask the supplier.** At the end: this is an explanation and no legal advice. The day of the last change is shown, and changes only with the text.

| Page | Must say | From |
| --- | --- | --- |
| `/spravka/net-pokazaniy/` | fetch the archive again first: from the day after the period's end it has every day. Otherwise the period ends earlier, or the days are the mean of the last three full ones, marked. Rows copied without a mark hide a difference that nobody settles. No law provides for estimating; ask the supplier | [the three ways](month.md#days-that-are-missing-at-the-end), E-01 |
| `/spravka/punkt-61/` | the formula; it adds heat if the meter failed, nothing if the heat was off; above 360 hours the supplier calculates; a failure is reported within a day. [Courts disagree](../research/metering-rules.md#lost-hours) on what a managing company owes, and the limit of one hour is ours | [the cause](hard-months.md#the-cause-of-lost-hours), Q-05 |
| `/spravka/kuby-i-tonny/` | the meter counts volume, the form asks for mass; how one becomes the other, with the densities; how to go on after an old journal with cubic metres in its tonnes | [mass](numbers.md#mass), Q-06 |
| `/spravka/srednyaya-temperatura/` | an empty row counted as 0 makes every mean wrong; the formula for Excel (`СРЗНАЧЕСЛИ`). Ours is the plain mean of the days on which water flowed, for a closed system; point 20 weights by mass; ask which one the supplier wants | [means](numbers.md#sums-and-means), Q-21 |
| `/spravka/zamena-pribora/` | note the old meter's last whole day and the new one's readings on the day its act is signed. The days between are in no journal, and the supplier calculates their heat | [another meter](hard-months.md#a-meter-that-is-replaced-or-reset) |
| `/zhurnal-ucheta-tepla/` | the whole form; each column with its unit and its name in the archive; opening plus days is closing; what to check: copied days, empty rows in means, lost hours shown as 0, cubic metres as tonnes, rounded readings | [the form](printed-journal.md#the-form), [marks](printed-journal.md#marks), E-01 to E-08 |
| `/pribory/elf-03/` | the columns that are read and those that aren't; that dates may stand month first; the status codes, with the word that their meaning is ours. How the archive is taken out of the device only once somebody who does it has told us | [the file](month.md#reading-the-file) |

A point of the law is quoted only from the law itself or from [our research](../research/metering-rules.md), with a link to it.

**The words come first:** [Yandex drops a page that nobody searches for](../research/public-pages.md#being-found), and nobody has looked yet. Before an article is written, its words are looked up in Wordstat, with the owner's account. If nobody asks its question, its content goes into one that is asked for.

## Where the figures come from

**No figure on a public page is typed, and none is a customer's** (D-15). They belong to a made-up building whose daily readings are those of the pictures. `tools/reference/public.py` counts them by the rules of the product into `site.json`, and the pages take them from there when they are built:

<!-- BEGIN GENERATED: site -->
| Page | What the example says |
| --- | --- |
| `/spravka/net-pokazaniy/` | November is 69.40 Gcal, of it 5.06 for 22.11 to 23.11 from 19.11, 20.11, 21.11, 2.53 each; the meter later says 5.03; the line in December is −0.03 |
| `/spravka/punkt-61/` | 20 hours lost on two days, 67.52 Gcal measured: 67.52 if the heat was off, 69.39 if the meter failed, of it 1.87 by the formula |
| `/spravka/kuby-i-tonny/` | on 21 November 203.3 m³ at 79.53 °C are 197.63 t |
| `/spravka/srednyaya-temperatura/` | 74.28 °C in the supply; 69.48 if the two empty rows count as 0 |
| `/spravka/zamena-pribora/` | replaced on 12.11.2026: the old meter closes at 276.54 on 11.11.2026, the new one opens at 1.17 and begins on 13.11.2026; the day between is in neither journal |
<!-- END GENERATED -->

### Prices on a page

A platform administrator changes them at any time, so [they come from the server](../adr/0011-public-pages-as-finished-html.md#decision) when the page is opened, and the finished page has none.

- While they are on their way nothing else stands in their place, and nothing moves when they come.
- **If they don't come, the page says so and how to reach us.** It never shows an old price, 0, or a sum made from one. Nor does it without a script.
- What a year saves is worked out from the two prices, not written.

## Being found

- **The finished HTML is the page:** headline, text, links, title and description are there before any script runs.
- Title and description are different on every page. The marks for search engines (JSON-LD) name nothing that isn't visible.
- The sitemap has every page but 404 and earlier legal texts, with the day of its last change.
- One address for each page: `http`, `www.` and a missing `/` at the end lead on; an unknown one answers 404 and never the first page.
- **Only production may be listed** (`SITE_INDEXED`). The test server forbids everything, or its made-up company stands in Yandex beside us. The product's own pages answer with `noindex` and are not forbidden in `robots.txt`: a page that may not be read can't say that it shouldn't be listed.

## What we measure

**No service of others counts our visitors** (our choice): it would need a consent and a bar about cookies, and would send addresses to somebody else. Instead:

- the search engines show for which words a page appeared and was opened;
- **with a finished sign-up goes where it began:** the first public page of this visit, and the word in `utm_source`, or else the host they came from: `/spravka/punkt-61/|yandex.ru`. The browser keeps it for this visit only. The server [counts it by day](operations/monitoring.md#measures-of-success) and doesn't store whose it was. Anybody can send anything there, so only an address of ours and a short plain word are counted.

## Look and weight

The owner's words of 28 December 2026: "clean, professional, impressive", and "it would be strange to see difference between public facing site and dashboard". So:

- **A public page is made of the dashboard's own parts**, with [larger type and more air](../design/components.md#on-the-public-pages-only). No illustration, photograph or pattern. Never a dense table, except the form in the guide.
- **Every word can be read in every state**, also under the pointer: 4.5 to 1, from 24 px on 3 to 1, in both themes. No word crosses an edge.
- **What one presses and what it changes are in sight together** in the owner's window of 1100 by 530.
- One thing moves by itself, once; the rest [answers a press](../design/motion.md#the-public-pages).
- Keyboard, screen readers and 320 px as on [working pages](working-pages.md#keyboard-and-screen-readers).

On a phone with 1.6 Mbit/s, 150 ms and a processor four times slower than the CI machine's (our choice, at least as strict as [Google's limits](../research/public-pages.md#what-we-take)):

| | At most |
| --- | --- |
| largest part of the first window drawn | 2.5 s |
| layout moved by itself (CLS) | 0.05 |
| time without an answer to a touch | 200 ms |
| script, compressed | 60 KB on `/`, 25 KB elsewhere |
| everything before one scrolls, compressed | 300 KB on `/`, 200 KB elsewhere |

If a scene doesn't fit, the scene gets simpler.

## Must never happen

- A figure, name or address of a customer on a public page.
- The public pages down because the program is: only prices and signing in need it.

## Good when

| What a person can tell us | Until then, a session checks |
| --- | --- |
| Somebody from a managing company says after a minute what it does, what it doesn't, and what their buildings would cost | at 1100 by 530 the first window says what one gets from what; the way to the price for 34 buildings, 5 100 ₽ a month, is two clicks |
| Whoever asked about point 61 has a right answer and has seen the prices (C-26) | a journey from the article to the prices, the offer and a finished sign-up, counted under that article |
| Nobody writes "you promised" | each row of [the claims](#what-may-be-claimed) is found on its pages, "30 дней" on none; every number with a unit equals `site.json`, `density.json` or a rule named in that table |
| Yandex shows our pages for the words they were written for | with scripts off each address has headline, text and links; no link leads nowhere, no page is missing from the sitemap |
| Nobody meets a broken page | the program stopped, or slow, or without a price: all is readable, and the place of the price says how to reach us |

## The order of building

1. Prices, contacts, legal texts, 404, head and foot: the bank looks at these before it lets us take money.
2. The first page.
3. The guide, then the articles, the most searched one first.
4. Capabilities and meters.

## Not here

| What | Where it comes |
| --- | --- |
| The sign-up form, and the door that is closed before the launch | [The first day](first-day.md#signing-up) |
| Dropping one's own file on the first page and seeing at once what is read from it | after launch; it needs limits against misuse and a consent of its own |

## Not known

- What managing companies search for, and which claim convinces them. Nobody has been asked.
- Which address a sole trader has to show; it may be their home. One more question for the lawyer (Q-42).
