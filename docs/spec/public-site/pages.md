# Public pages

Summary: the pages for whoever isn't signed in: whom they convince, every page with its address, where their figures and prices come from, what we measure, and how they are tested.
Read this when: you build or change a public page or its address, or the way from the first page into the product.

They come from the owner's answer of 27 December 2026 ([pull request #12](https://github.com/spushjo/YourPipe/pull/12)): several public pages, far more ambitious in their look than the working pages, found by search engines from the first version on, "our only main chance to catch a customer". How they are built is in [ADR-0011](../../adr/0011-public-pages-as-finished-html.md). Everything else is my own choice.

## Whom it has to convince

| Who comes | Asks | Has to leave with |
| --- | --- | --- |
| the person who makes the journals by hand | does it read my meter's file, and do I get the supplier's form? | the file dropped into a trial |
| who runs the managing company | what does it cost, who are you, where is our data? | the price for their number of buildings, and the offer |
| somebody with a question about the journal, from a search engine | why was my journal returned; what does point 61 mean? | an answer that is right, and the name of the product |

**One aim:** a person signs up for the trial. Every page has the button "Попробовать бесплатно" in its head and at its end, and no other button of the same weight.

**What is claimed has to be true.** Every sentence about the product stands for a capability of [Capabilities of the first version](../product/capabilities.md#capabilities-of-the-first-version) that is built. There are no invented customers, reviews, logos, ratings or numbers, no "№ 1", and no promise that a supplier accepts the journal, because we don't know (Q-01). The sample's figures belong to a customer and stay out (D-15): every figure on a public page is of a made-up building, computed by a script in `tools/reference/` with the rules of the product and read from `expected/site.json` when the site is built, never typed.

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
- **The three legal texts are written by the owner's lawyer.** They are Markdown files in `frontend/src/site/legal/`, called by the [day from which they hold](../modules/accounts/users.md#versions-of-the-legal-texts), and drawn by the same component. Until the lawyer's text is there, the file has `draft: true`: the page says "Черновик" at its top, and the [checklist before the first customer](../operations/releasing.md#before-the-first-customer) stops on it. The bank asks for the same pages before it lets anybody pay ([its list](https://www.tbank.ru/business/help/business-payments/internet-acquiring/how-involve/preparing/)): what is sold with its price, how it is delivered, refunds, the seller's name, INN, OGRN, address, telephone and email.

### Who is signed in already

The proxy leads from `/` to `/start` when the browser has the cookie `yp_in`. Scripts may read it and it proves nothing; it is set and deleted together with the [session](../access.md#signing-in), and deleted with every answer that says one isn't signed in. On every other public page, "Войти" in the head becomes "Открыть" by a script that reads the cookie. `/?site` shows the first page to everybody; the account menu of the product links there as "О продукте".

### Every page has

- **Head:** name of the product, "Возможности", "Цены", "Приборы", "Справка", at the right "Войти" and "Попробовать бесплатно". Below 925 px the links are in a menu; on a phone "Войти" is there too, and the button says "Попробовать", because the whole label doesn't fit beside the name.
- **End:** the last part of the first page, the same everywhere: "Сделайте следующий журнал здесь" with the button.
- **Foot:** all pages, the seller's name with INN and OGRN, email and telephone, the three legal texts, and the year.
- The theme follows the system, with a switch in the foot. Both are drawn.

## Where the figures come from

- **Three sources and no fourth.** A figure of the made-up building comes from `expected/site.json`, a density from `expected/density.json`, a price from the server. In the page's source stands a name instead of the number, and in the HTML the mark `data-figure="october.heat"`, by which the test finds and compares it.
- **Terms** such as "30 дней бесплатно", "14 дней", "3 года" or "20 МБ" are words of the text. They stand in `frontend/src/site/terms.ts`, each with the decision or limit it repeats, and a text takes them from there.
- `site.json` is written by `make reference` from `tools/reference/site.py`, which the feature of the first page adds. The script makes up daily readings by a formula of its own with a fixed beginning, so that they come out the same each time, and takes nothing from the customer's files. Then it applies the rules of the reference.

| In `site.json` | Holds |
| --- | --- |
| `building` | ООО «Образец», ул. Садовая, 12, Эльф-03 № 00012345, "Ввод 1", the keeper "О. Белова". All made up |
| `november` | 24 October to 23 November 2026 with closing day 23: 31 days, of which the last two are estimated and one is typed with the reason "по табло прибора"; totals, means, closing readings; the line of the file for each day |
| `november_corrected` | the same after the two real days came, with the differences: both days, heat, volume, mass, closing reading |
| `mean_with_zeros` | the mean supply temperature as it would be with the two empty rows counted as 0, beside the right one |
| `point_61` | a period with two days that lost 10 hours each: the heat with both causes, and the correction |
| `replacement` | a meter replaced on 12 November: two periods, the gap, both openings |
| `company` | the six made-up buildings of scene 1 with address, serial number, heat and estimated days, and the wrong day of the first with its neighbours; for step 1 of scene 2 five files with their names and days, the fifth with a number that belongs to no meter; for step 2 the three rows that can't be read, before and after |
| `groups` | the three groups of 120 made-up buildings for scene 3 with their numbers, and three addresses of each |

### Prices on a page

`/ceny/` and scene 5 are finished except for the numbers, because [prices come from the server](../../adr/0011-public-pages-as-finished-html.md#decision):

- while the answer is on its way, a grey line of the same height stands in the place of each number, so nothing moves afterwards;
- a price that isn't set shows its sentence, "Напишите нам, и мы назовём цену";
- if nothing came after 5 seconds, or the program is down, or no script runs, one sentence takes the place of the numbers: "Сейчас цены не видны" with the [rest](texts.md#prices). In the finished HTML it stands in `<noscript>`. The field for the number of buildings is hidden then.

## What we measure

No service of others counts our visitors in the first version: it would need a consent of its own and send addresses abroad or to Yandex. What is needed is known without one:

- **From search:** Yandex Webmaster and Search Console show for which words a page appeared and was opened.
- **Sign-ups by their beginning:** the first public page a visitor opened and the word in `utm_source`, or else the host they came from, are kept in the browser for this visit (`sessionStorage`) and sent with the sign-up as `came_from`: `<page>|<source>`, at most 100 characters, for example `/spravka/punkt-61/|yandex.ru`. Without either, nothing stands after the line: `/ceny/|`. Whoever opened no public page before the form has `/sign-up|`. The server counts them by day and forgets who it was ([names](../operations/monitoring.md#measures-of-success)).
- After three months the owner sees which articles bring customers, and we write the next ones by that.

## Tests

| What | How |
| --- | --- |
| The page without a script | a journey with scripts switched off opens every address of the table: `h1`, text of each section, links and form of the end state are there |
| Head and marks | for each page: title and description within their lengths and not twice, canonical address, JSON-LD that names nothing that isn't on the page, a picture that exists |
| Links | every link inside the site leads to a page; every page of the sitemap is linked from another; no page is left out of either |
| Addresses | the `Caddyfile`, the router and the tables here and in [Addresses](../working-pages.md#addresses) name the same |
| Way in | with the cookie `/` leads to `/start`; after signing out it doesn't; from an article to a finished sign-up, whose count then names the article |
| Weight and speed | the [table of limits](look.md#how-heavy-it-may-be), for each page |
| Look | pictures at 360, 768, 1 280 and 1 920 px in both themes, and every state one can press on the first page, opened by the session beside the approved ones |
| Reach | axe in both themes; scenes 1, 2, 3 and 5 by keyboard, the panel and the dialog with Escape; with less motion |
| Figures | every number with a unit in the finished HTML is either [marked and equal to its source](#where-the-figures-come-from) or on the short list of terms; any other fails |
| Prices | with a script, while the answer waits, after it failed, and without a script: [what stands there](#prices-on-a-page) |

## Later

A field on the first page into which one drops a file and sees at once what we read from it, without an account. It would be the strongest argument of all; it needs limits against misuse and a consent of its own, so it isn't in the first version.
