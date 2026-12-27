# Public site

Summary: the pages for whoever isn't signed in: what they are for, every page with its address, what has to impress and how far that may go, how search engines find and read them, what we measure, and how it is tested.
Read this when: you build or change a public page, its head or its address, draw one in `/screens`, or touch `robots.txt`, the sitemap or the way from the first page into the product.

It comes from the owner's answer of 27 December 2026 ([pull request #12](https://github.com/spushjo/YourPipe/pull/12)): several public pages, far more ambitious in their look than the working pages, found by search engines from the first version on, "our only main chance to catch a customer". The texts are in [public-site-texts.md](public-site-texts.md), how the pages are built in [ADR-0011](../adr/0011-public-pages-as-finished-html.md). Everything else is my own choice.

## Whom it has to convince

| Who comes | Asks | Has to leave with |
| --- | --- | --- |
| the person who makes the journals by hand | does it read my meter's file, and do I get the supplier's form? | the file dropped into a trial |
| who runs the managing company | what does it cost, who are you, where is our data? | the price for their number of buildings, and the offer |
| somebody with a question about the journal, from a search engine | why was my journal returned; what does point 61 mean? | an answer that is right, and the name of the product |

**One aim:** a person signs up for the trial. Every page has the button "Попробовать бесплатно" in its head and at its end, and no other button of the same weight.

**What is claimed has to be true.** Every sentence about the product stands for a capability of [product.md](product.md#capabilities-of-the-first-version) that is built. There are no invented customers, reviews, logos, ratings or numbers, no "№ 1", and no promise that a supplier accepts the journal, because we don't know (Q-01). The sample's figures belong to a customer and stay out (D-15): every figure on a public page is of a made-up building, computed by a script in `tools/reference/` with the rules of the product and read from `expected/site.json` when the site is built, never typed.

## Pages

| Address | Page | In the sitemap | Kind for search engines |
| --- | --- | --- | --- |
| `/` | the first page | yes | `Organization`, `WebSite`, `SoftwareApplication` |
| `/vozmozhnosti/` | what the product does, along a month | yes | `BreadcrumbList` |
| `/ceny/` | prices, what is counted, how one pays, questions about paying | yes | `BreadcrumbList` |
| `/pribory/` | the models that can be read, and what to do with another one | yes | `BreadcrumbList` |
| `/pribory/elf-03/` | the Эльф-03: how to get the archive out, what is read from it | yes | `BreadcrumbList` |
| `/zhurnal-ucheta-tepla/` | the guide: the form explained, column by column | yes | `Article`, `BreadcrumbList` |
| `/spravka/` | the list of articles | yes | `BreadcrumbList` |
| `/spravka/net-pokazaniy/` | the last days of the period have no readings | yes | `Article`, `BreadcrumbList` |
| `/spravka/punkt-61/` | lost hours and the correction of point 61 | yes | the same |
| `/spravka/kuby-i-tonny/` | cubic metres and tonnes | yes | the same |
| `/spravka/srednyaya-temperatura/` | the mean temperature of a month | yes | the same |
| `/spravka/zamena-pribora/` | a meter replaced or reset in mid-month | yes | the same |
| `/kontakty/` | who sells it, how to write to us | yes | `Organization` |
| `/oferta/`, `/politika/`, `/soglasie/` | offer, policy on personal data, consent; each with its date and a list of earlier versions at `/oferta/<date>/` and so on | yes, the newest | |
| `/404.html` | nothing here | no | |

- Addresses are Russian words in Latin letters, end with `/`, and never change once they were released; a page that is moved leaves a permanent redirect.
- A page for a meter model exists only if a published profile ships with the product. One is added with the profile, not before.
- **The three legal texts are written by the owner's lawyer.** They are Markdown files in `frontend/src/site/legal/`, called by the [day from which they hold](accounts.md#versions-of-the-legal-texts), and drawn by the same component. Until the lawyer's text is there, the file has `draft: true`: the page says "Черновик" at its top, and the [checklist before the first customer](operations-environments.md#before-the-first-customer) stops on it. The bank asks for the same pages before it lets anybody pay ([its list](https://www.tbank.ru/business/help/business-payments/internet-acquiring/how-involve/preparing/)): what is sold with its price, how it is delivered, refunds, the seller's name, INN, OGRN, address, telephone and email.

### Who is signed in already

The proxy leads from `/` to `/start` when the browser has the cookie `yp_in` ([what it is](accounts.md#sessions)). On every other public page, "Войти" in the head becomes "Открыть" by a script that reads the cookie. `/?site` shows the first page to everybody; the account menu of the product links there as "О продукте".

### Every page has

- **Head:** name of the product, "Возможности", "Цены", "Приборы", "Справка", at the right "Войти" and "Попробовать бесплатно". Below 925 px a menu.
- **Foot:** all pages, the seller's name with INN and OGRN, email and telephone, the three legal texts, and the year.
- The theme follows the system, with a switch in the foot. Both are drawn.

## What has to impress

The look grows out of the product's: DTF's colours, type and calm surfaces (D-08), and none of DTF's name, logo or illustrations (D-09). What is new is scale: type up to 88 px, one idea to a screen, and one strong picture that moves because it explains something. The subject itself is the show: **a file of raw lines becomes a signed sheet, and every number on it can be asked where it came from.** `/screens` draws it, and the owner approves the pictures and the motion before anything is built.

### The first page, scene by scene

| Scene | What one sees | What it says | Shows |
| --- | --- | --- | --- |
| 1. From the file to the journal | the whole window. At the left headline, one sentence, the button. At the right lines of a meter's file fly one after another into the rows of the journal, a real sheet that lies slightly turned in space. Two rows at the end get no line: they fill in grey italics, and the mark "расчёт" is set on them | the whole product in five seconds | C-05, C-10, C-13 |
| 2. Ask any number | the sheet lies flat and fills the width. One can point at any cell: a line leads from it to the row of the file, or to the person who typed it, or to the day it repeats. One example is open already | nothing here is a black box | C-16 |
| 3. The meter's days came later | the two estimated days beside the real ones, with a handle to drag between the sent journal and the corrected one; the figures that change are marked | what happens in the month after, which Excel hides | C-15 |
| 4. All buildings at once | some hundred small sheets lie in a heap and sort themselves into "Нужно решение", "Ждут показаний", "Готово" with their numbers | it works for 5 buildings and for 300 | C-17 |
| 5. What it costs | the prices as they are set, buildings and meters, month and year, and a field for the number of buildings with the sum | no "ask us" | C-20 |
| 6. Whom one trusts | four facts with their reasons: data in Russia, what was sent never changes, everything can be downloaded at any time, who sells it | the fears of the [table above](#whom-it-has-to-convince) | C-21 |
| 7. Questions, and the button | five questions that open; the headline of the end | | C-01 |

Other pages use one scene of these at most and are otherwise made of text, tables and drawings of the form. `/vozmozhnosti/` follows one month along a line; `/zhurnal-ucheta-tepla/` has the form with every column explained at a touch.

### How far it may go

- **Everything in it is drawn by the browser:** HTML, SVG, CSS and at most one small script. No video, no pictures of people or buildings from a stock, no library for motion or 3D, nothing from another site.
- The sheet is real text in a real table, so that it stays sharp, can be read aloud and is found by a search.
- Motion runs over `transform`, `opacity` and `clip-path` only. Where it follows scrolling, it uses the browser's own scroll timelines (`animation-timeline`), in `@supports`; a browser without them shows the end state. The page is never held or moved against the hand that scrolls.
- The rules of [screens-motion.md](screens-motion.md) are for the working pages. What a public page moves has names, times and curves of its own in the same tokens file, under `site-`, and `/screens` writes them into this document.
- **With less motion** (`prefers-reduced-motion`) every scene shows its end state at once, and scenes 2 and 3 can still be used.
- Scene 2 and 3 work by keyboard and by touch, and say aloud what they show.

### How heavy it may be

Measured on the CI machine with a phone's screen and a slow connection (1.6 Mbit/s, 150 ms, processor four times slower), for each page of the table:

| What | At most |
| --- | --- |
| Largest part of the first window drawn | 2.5 s |
| Layout moved by itself (CLS) | 0.05 |
| Longest time without an answer to a touch | 200 ms |
| Script, compressed | 60 KB on `/`, 25 KB elsewhere |
| Everything before one scrolls, compressed, fonts included | 300 KB on `/`, 200 KB elsewhere |

If a scene can't be had within that, the scene gets simpler, not the limit higher.

## Where the figures come from

- **Three sources and no fourth.** A figure of the made-up building comes from `expected/site.json`, a density from `expected/density.json`, a price from the server. In the page's source stands a name instead of the number, and in the HTML the mark `data-figure="october.heat"`, by which the test finds and compares it.
- **Terms** such as "30 дней бесплатно", "14 дней", "3 года" or "20 МБ" are words of the text. They stand in `frontend/src/site/terms.ts`, each with the decision or limit it repeats, and a text takes them from there.
- `site.json` is written by `make reference` from `tools/reference/site.py`, which the feature of the first page adds. The script makes up daily readings by a formula of its own with a fixed beginning, so that they come out the same each time, and takes nothing from the customer's files. Then it applies the rules of the reference.

| In `site.json` | Holds |
| --- | --- |
| `building` | ООО «Образец», ул. Садовая, 12, Эльф-03 № 00012345, "Ввод 1", the keeper "О. Белова". All made up |
| `november` | 24 October to 23 November 2026 with closing day 23: 31 days, of which the last two are estimated and one is typed with the reason "показания с табло"; totals, means, closing readings; the line of the file for each day |
| `november_corrected` | the same after the two real days came, with the differences: both days, heat, volume, mass, closing reading |
| `mean_with_zeros` | the mean supply temperature as it would be with the two empty rows counted as 0, beside the right one |
| `point_61` | a period with two days that lost 10 hours each: the heat with both causes, and the correction |
| `replacement` | a meter replaced on 12 November: two periods, the gap, both openings |
| `month` | 120 made-up buildings for the scene of the heap, each with address and group, and the numbers of the groups |

### Prices on a page

`/ceny/` and scene 5 are finished except for the numbers, because [prices come from the server](../adr/0011-public-pages-as-finished-html.md#decision):

- while the answer is on its way, a grey line of the same height stands in the place of each number, so nothing moves afterwards;
- a price that isn't set shows its sentence, "Напишите нам, и мы назовём цену";
- if nothing came after 5 seconds, or the program is down, or no script runs, one sentence takes the place of the numbers: "Сейчас цены не видны" with the [rest](public-site-texts.md#prices). In the finished HTML it stands in `<noscript>`. The field for the number of buildings is hidden then.

## For search engines

- **The first answer holds everything:** text, headings, links, title, description. A page without a script is the page.
- **Head of each page:** `title` up to 60 characters and `description` up to 160, both from the [texts](public-site-texts.md) and different on every page; `link rel="canonical"` with the full address; `lang="ru"`; OpenGraph with title, description and a picture of 1200 × 630 with the page's headline ([how it is made](../adr/0011-public-pages-as-finished-html.md#decision)); the marks for search engines of the table above as JSON-LD, which hold nothing that isn't visible on the page.
- **One `h1`**, and headings in their order. Each article answers its question in the first paragraph, and links to the guide, to two other articles, and to the capability that solves it.
- **`sitemap.xml`** lists the pages marked "yes" with the day of their last change, which stands in the page's source and is changed with its text.
- **`robots.txt`** allows everything but `/api/`, `/internal/` and `/link`, and names the sitemap. The product's own pages are not forbidden there but answered with `X-Robots-Tag: noindex`: a page that must not be read can't say that it shouldn't be listed.
- **The test server and every other installation** set `SITE_INDEXED=no`: `robots.txt` forbids everything, and each answer has `noindex`.
- One address for each page: `http` leads to `https`, `www.` to the name without it, a missing `/` at the end to the one with it. An unknown address answers 404 and not the first page.
- **Yandex Webmaster and Google Search Console** know the site by a file that the owner gets there; its name and content are settings (`SITE_PROOFS`). After a release the script [tells](operations.md#releasing-a-version) Yandex and Bing the changed addresses by IndexNow.
- **Which words people search** has to be looked up in Yandex Wordstat before the texts are final. Nobody has done it yet: the words in the texts are those of the evidence ("журнал учёта тепловой энергии", "теплосчётчик", "архив", "пункт 61", "передать показания"). It is a step of the feature that builds each page, with an account the owner has.

## What we measure

No service of others counts our visitors in the first version: it would need a consent of its own and send addresses abroad or to Yandex. What is needed is known without one:

- **From search:** Yandex Webmaster and Search Console show for which words a page appeared and was opened.
- **Sign-ups by their beginning:** the first public page a visitor opened and the word in `utm_source`, or else the host they came from, are kept in the browser for this visit (`sessionStorage`) and sent with the sign-up as `came_from`: `<page>|<source>`, at most 100 characters, for example `/spravka/punkt-61/|yandex.ru`. Without either, nothing stands after the line: `/ceny/|`. Whoever opened no public page before the form has `/sign-up|`. The server counts them by day and forgets who it was ([names](operations.md#measures-of-success)).
- After three months the owner sees which articles bring customers, and we write the next ones by that.

## Tests

| What | How |
| --- | --- |
| The page without a script | a journey with scripts switched off opens every address of the table: `h1`, text of each section, links and form of the end state are there |
| Head and marks | for each page: title and description within their lengths and not twice, canonical address, JSON-LD that names nothing that isn't on the page, a picture that exists |
| Links | every link inside the site leads to a page; every page of the sitemap is linked from another; no page is left out of either |
| Addresses | the `Caddyfile`, the router and the tables here and in [frontend.md](frontend.md#addresses) name the same |
| Way in | with the cookie `/` leads to `/start`; after signing out it doesn't; from an article to a finished sign-up, whose count then names the article |
| Weight and speed | the table above, for each page |
| Look | pictures at 360, 768, 1 280 and 1 920 px in both themes, compared by `design-reviewer` with the approved ones; five pictures over the length of each scene, looked at by the session |
| Reach | axe in both themes; scenes 2 and 3 by keyboard; with less motion |
| Figures | every number with a unit in the finished HTML is either [marked and equal to its source](#where-the-figures-come-from) or on the short list of terms; any other fails |
| Prices | with a script, while the answer waits, after it failed, and without a script: [what stands there](#prices-on-a-page) |

## Later

A field on the first page into which one drops a file and sees at once what we read from it, without an account. It would be the strongest argument of all; it needs limits against misuse and a consent of its own, so it isn't in the first version.
