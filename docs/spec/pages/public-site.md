# Public site

Summary: the pages for whoever isn't signed in: whom they convince, every address, the first page, how they are found, what we measure, look and weight.
Read this when: you build, change or judge a public page.
Status: waiting for Q-42

## Purpose

**The problem.** Visitors come with different questions, stay for a minute, and most have never heard of us.

**Whose job.** Somebody in a managing company (D-51) who makes heat journals by hand, or answers for them. It is done when they know whether this fits their buildings, what it costs and who sells it, and have begun the trial. Whoever it doesn't fit learns that here, not after an evening of typing.

These pages are the owner's main way to win customers (D-39). Look and motion are approved and [drawn](../../design/screens/public-site/README.md); where they differ, this text counts. How the pages are made is in [ADR-0011](../../adr/0011-public-pages-as-finished-html.md).

**One rule runs through all of it: nothing stands here that the product, or we, don't keep.**

## Out of scope

| What | Where it comes |
| --- | --- |
| The sign-up form, and the door that is closed before the launch | [The first day](../customers/first-day.md#signing-up) |
| Dropping one's own file on the first page and seeing at once what is read from it | after launch; it needs limits against misuse and a consent of its own |
| Claims, articles, figures and prices | [What the public pages say](public-content.md#claims) |

## Whom it has to convince

| Who comes | Asks | Has to leave with |
| --- | --- | --- |
| the person who makes the journals | does it read my meter's file, and do I get the supplier's form? | their own file dropped into a trial |
| who runs the company | what does it cost, who are you, where is our data? | the price for their number of buildings, and the offer |
| somebody with a question about the journal | why was mine returned; what does point 61 mean? | an answer that is right, and the name of the product |

**One aim:** a person begins the trial. "Попробовать бесплатно" stands in the head and at the end of every page, and no other button has its weight.

## Addresses

| Address | Page |
| --- | --- |
| `/` | the first page |
| `/vozmozhnosti/` | what the product does, along a month, and what it doesn't |
| `/ceny/` | the trial, the price, what is counted and included, paying, renewal, money back, no longer paying: all in the open, nothing to unfold |
| `/pribory/` | the models that can be read, and what to do with another |
| `/pribory/elf-03/`, `/pribory/tv-7/` | what is read from this model's archive, column by column. A page exists once its profile is published |
| `/zhurnal-ucheta-tepla/` | the guide: the form explained, column by column |
| `/spravka/` and the [articles](public-content.md#what-the-articles-say) below it | answers |
| `/kontakty/` | who sells it, how to write to us |
| `/oferta/`, `/politika/`, `/soglasie/` | offer, policy, consent |
| any other | 404, with the way to the first page and the articles |

- `SITE-01` **An address once released must stay.** A page that moves leaves a permanent redirect.
- `SITE-02` **The seller** must stand at the foot of each page with name, INN and ОГРНИП, as a sole trader (D-57), and in full on `/kontakty/`: address, telephone, email too. [The law asks for name, address and email](../../research/public-pages.md#what-the-law-asks-of-the-site), the bank [for all of it](https://www.tbank.ru/business/help/business-payments/internet-acquiring/how-involve/preparing/) before anybody may pay. All of it comes from [settings](../operations/installation.md#settings).
- `SITE-03` **The legal texts must be the lawyer's**, word for word, from the [files the program uses too](../customers/first-day.md#consent-and-offer). A draft says "Черновик" at its top. **Every version ever in force stays readable at its own address**, `/oferta/<date>/`, because somebody has accepted exactly that one.

### Who is signed in already

`/` leads whoever is signed in to the product. The proxy goes by the cookie `yp_in`, which scripts may read and which proves nothing. It is set and deleted with the [session](../customers/signing-in.md#signing-in), and with every answer that says one isn't signed in. On the other pages "Войти" becomes "Открыть". `/?site` shows the first page to everybody.

## The first page

The product itself is what impresses: scene 1 is [the page of the month](../journal/many-buildings.md#the-page-of-the-month) of a made-up company, and it works.

- `SITE-04` **Nothing in a scene may do what the product can't**, or do it with fewer questions: a corrected value needs a reason there too.
- `SITE-05` Beside it stands "Дома и числа выдуманы". A file of one's own that is dropped here is neither opened nor sent; one sentence says where to upload it.
- `SITE-06` **Step 4 of "Как проходит месяц" changes** (D-41): "Когда придут настоящие показания, разница встанет строкой в следующий журнал. Отправленный не изменится." The two points move, and December gets [its line](public-content.md#where-the-figures-come-from). November's sum stays, and there is no "Закрыть заново" and no corrected journal.
- `SITE-07` **Scene 5 asks how many buildings and how long.** The choice "Что считать" comes back when meters have a price.

## Being found

- `SITE-08` **The finished HTML must be the page:** headline, text, links, title and description are there before any script runs.
- `SITE-09` Title and description must be different on every page. The marks for search engines (JSON-LD) name nothing that isn't visible.
- `SITE-10` The sitemap must have every page but 404 and earlier legal texts, with the day of its last change.
- `SITE-11` There must be one address for each page: `http`, `www.` and a missing `/` at the end lead on; an unknown one answers 404 and never the first page.
- `SITE-12` **Only production may be listed** (`SITE_INDEXED`). The test server forbids everything, or its made-up company stands in Yandex beside us. The product's own pages answer with `noindex` and are not forbidden in `robots.txt`: a page that may not be read can't say that it shouldn't be listed.

## What we measure

`SITE-13` **No service of others counts our visitors** (our choice): it would need a consent and a bar about cookies, and would send addresses to somebody else. Instead:

- the search engines show for which words a page appeared and was opened;
- **with a finished sign-up goes where it began:** the first public page of this visit, and the word in `utm_source`, or else the host they came from: `/spravka/punkt-61/|yandex.ru`. The browser keeps it for this visit only. The server [counts it by day](../operations/launch.md#whether-it-succeeds) and doesn't store whose it was. Anybody can send anything there, so only an address of ours and a short plain word are counted.

## Look and weight

The owner's words of 28 December 2026: "clean, professional, impressive", and "it would be strange to see difference between public facing site and dashboard". So:

- `SITE-14` **A public page must be made of the dashboard's own parts**, with [larger type and more air](../../design/components.md#on-the-public-pages-only). No illustration, photograph or pattern. Never a dense table, except the form in the guide.
- `SITE-15` **Every word must be readable in every state**, also under the pointer: 4.5 to 1, from 24 px on 3 to 1, in both themes. No word crosses an edge.
- `SITE-16` **What one presses and what it changes must be in sight together** in the owner's window of 1100 by 530.
- `SITE-17` One thing may move by itself, once; the rest [answers a press](../../design/motion.md#the-public-pages).
- `SITE-18` Keyboard, screen readers and 320 px as on [working pages](working-pages.md#keyboard-and-screen-readers).

On a phone with 1.6 Mbit/s, 150 ms and a processor four times slower than the CI machine's (our choice, at least as strict as [Google's limits](../../research/public-pages.md#what-we-take)):

| | At most |
| --- | --- |
| largest part of the first window drawn | 2.5 s |
| layout moved by itself (CLS) | 0.05 |
| time without an answer to a touch | 200 ms |
| script, compressed | 60 KB on `/`, 25 KB elsewhere |
| everything before one scrolls, compressed | 300 KB on `/`, 200 KB elsewhere |

If a scene doesn't fit, the scene gets simpler.

## Must never happen

- `SITE-19` The public pages down because the program is: only prices and signing in need it.

## Good when

| What a person can tell us | Until then, a session checks |
| --- | --- |
| Somebody from a managing company says after a minute what it does, what it doesn't, and what their buildings would cost | at 1100 by 530 the first window says what one gets from what; the way to the price for 34 buildings, 5 100 ₽ a month, is two clicks |
| Yandex shows our pages for the words they were written for | with scripts off each address has headline, text and links; no link leads nowhere, no page is missing from the sitemap |
| Nobody meets a broken page | the program stopped, or slow, or without a price: all is readable, and the place of the price says how to reach us |

## Build order

1. Prices, contacts, legal texts, 404, head and foot: the bank looks at these before it lets us take money.
2. The first page.
3. The guide, then the articles, the most searched one first.
4. Capabilities and meters.

## Open questions

- Which address a sole trader has to show; it may be their home. One more question for the lawyer (Q-42).
