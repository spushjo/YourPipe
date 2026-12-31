# Public pages: what others do, how one is found, what the law asks

Research of 30 and 31 December 2026, for whoever writes `public-site` and builds from it. It changes no decision. What needs a professional's word is marked **Lawyer**. How we apply it is in [the area](../spec/pages/public-site.md).

## What changes for our product

1. **Our site has to show our name, address and email.** For a sole trader (D-57) the address may be their home.
2. **A page nobody searches for falls out of Yandex**, even if it is good. So the search words come before the article.
3. **Text has to be in the first answer.** Yandex says that pages built by a script may be indexed only in part.
4. **What we say about ourselves on our own site is no advertising** and needs no mark, but it has to be true.

## What Google's pages do

The owner asked on 30 December 2026 to look up how Google builds public pages, and to follow what holds up. Twelve of its pages were opened that day and measured at 1 280 and 360 px, among them [Workspace](https://workspace.google.com/) with its [prices](https://workspace.google.com/pricing), [Google One](https://one.google.com/about/plans), [Chrome](https://www.google.com/chrome/), an [article of the Gmail help](https://support.google.com/mail/answer/8494) and the [terms](https://policies.google.com/terms). Which of the habits to take is my own choice. Where each stands is on [the pictures](../design/screens/public-site/README.md).

### What we take

| What Google does | What our pages do |
| --- | --- |
| **One promise and one filled button** in the first window. The same button stands in the head and returns down to the end | one headline of what one gets, one sentence, "Попробовать бесплатно"; [no other button has its weight](../spec/pages/public-site.md#whom-it-has-to-convince) |
| **The product is the picture** | the first window is the product, and it works |
| **Simple, and as people know it.** Google's research found that people judge a page within 50 ms, some of it within 17, and like the simple and familiar ones [best](https://research.google/blog/users-love-simple-and-familiar-designs-why-websites-need-to-make-a-great-first-impression/) | the dashboard's own parts, one thing to see in each scene |
| **Prices begin with the trial.** Directly below stand how many, how long, and what a year saves | the trial is the sentence below the headline, and the sum answers to number and term |
| **The conditions stand in the open:** Google One says on its first window that one can cancel, and Google's [rules for advertisers](https://support.google.com/google-ads/answer/14086) judge a page by how clear and honest it is | renewal, refund and what happens when one stops paying are read without opening anything |
| **An article answers first,** in a column of about 700 px: path, question, answer, numbered steps, related pages | the answer is on light blue below the headline; the column is 704 px wide |
| **[Who, how and why](https://developers.google.com/search/docs/fundamentals/creating-helpful-content)** a text was made can be seen | "Откуда это" says what is our own rule and how the example was computed; "Обновлено" says when |
| **A long text has its contents beside it,** and a legal text its date and its earlier versions below the headline | the same, with the part one reads marked; on a phone the contents are folded |
| **On a phone the button is in the first window,** nothing has to be zoomed, and what is long is folded | the short "Попробовать" stays in the head; tables lose columns and not size |
| **It is fast and stands still:** [Core Web Vitals](https://web.dev/articles/vitals) ask for 2.5 s, 200 ms and 0.1 | [our limits](../spec/pages/public-site.md#look-and-weight) are the same or stricter |

### What we leave out

- **The bar about cookies.** On Google's pages it covers up to a third of a phone's window. We [count no visitors with others' services](../spec/pages/public-site.md#what-we-measure), so nobody has to be asked.
- **The chat bubble, films and headlines that animate themselves.** They take the eye from the one thing the window has to say.
- **Names of customers, their words and numbers.** They persuade, but we have none that are true.
- **Plans to choose from.** We have one, and a table of plans would make a simple price look difficult.

### How far this goes

Google doesn't publish which of its pages bring customers. The study of first impressions measured how beautiful people found pictures of pages, not whether they signed up. So these habits are a good beginning and no proof. The proof is [which page brings sign-ups](../spec/pages/public-site.md#what-we-measure) after the first three months.

## Being found

**What a script draws may be missing from the index.**
Source: Yandex Webmaster, [how the robot sees a page](https://yandex.ru/support/webmaster/ru/robot-workings/vision), read on 31 December 2026.
What it says: pages made with JavaScript "могут не полностью индексироваться поисковыми роботами". Title and description help the robot and may become the text under the link in the results.
For us: it confirms [ADR-0011](../adr/0011-public-pages-as-finished-html.md), finished HTML. Prices are the one thing that a script brings, so a search engine doesn't see them.
Do: once the pages are in the index, look with "Проверка страницы" at what the robot saw.
Confidence: high.

**A page is left out when it is a copy, looks empty to the robot, or nobody asks for it.**
Source: Yandex Webmaster, [pages of low value or low demand](https://yandex.ru/support/webmaster/ru/site-indexing/low-demand), read on 31 December 2026.
What it says: the last case concerns pages with good content for which there are "нет пользователей и запросов". The advice is to ask how a visitor would put the question, and to look it up in Wordstat. It is no penalty for the other pages, and the page is judged again after a change.
For us: our five articles were chosen from what goes wrong in the sample journals, not from what people search. Nobody has looked in Wordstat. Some may stay unseen.
Do: before an article is written, look up its words, and take the headline from them. If nobody asks, put the content into an article that is asked for.
Confidence: high for the rule, unknown for our words.

**Telling the search engine of a change.**
Source: Yandex Webmaster, [new and changed pages](https://yandex.ru/support/webmaster/ru/robot-workings/new-changed), read as a search excerpt.
What it says: sitemap, IndexNow and asking for a page by hand are the ways; the last takes about 3 to 7 days. A blog quotes the help as saying that IndexNow promises no indexing.
Do: what we have planned is enough. The day in the sitemap changes only with the text.
Confidence: medium; the page on IndexNow itself didn't open.

## What the law asks of the site

Nobody with a law degree has read this. Consent, policy, offer and the ban on foreign sign-ins are in [what we owe people](accounts-and-law.md).

**The owner of a site shows name, address and an email.**
Source: law 149-FZ, article 10, part 2, read in [a copy](https://buhexpert8.ru/normativka/fz-149-2006/st-10/) that shows the edition of 1 September 2026.
What it says: whoever owns a site publishes on it their name, the place and address where they are, and an email for claims about copyright. A form on the site may stand beside the email. There is no exception for sole traders.
For us: the seller is a sole trader (D-57), whose registered address is usually their home. The public extract from the register hides it, our page would show it. Blogs of lawyers disagree on whether another address is enough; we found no word of an authority.
Do: name, INN, ОГРНИП, address, email and telephone on the page of contacts, all from settings. **Lawyer:** whether the address of an office or a postal address may stand there. The owner should know before the pages go up.
Confidence: high for the duty, low for which address.

**What we say about our own service on our own site is information, not advertising.**
Source: the antimonopoly service (ФАС), [letter АК/32908/25](https://www.consultant.ru/document/cons_doc_LAW_503349/) of 9 April 2025.
What it says: information about one's own goods on one's own resources "не может быть признана рекламой", news of a price included. Each case is judged by itself.
For us: no mark "реклама" and no token on our pages. Paid links in a search engine or on another site are advertising. We didn't look up what untrue statements about oneself cost; the law on competition speaks of misleading.
Do: keep every claim to what the program does.
Confidence: high for the letter.

**Russian words, also for buttons.**
Source: a law firm's [summary](https://bridgelegal.ru/monitoring/russkii-iazyk-v-informatsii-dlia-potrebitelei-raziasneniia-rospotrebnadzora-1479) of what Rospotrebnadzor says on the rule in force since 1 March 2026. We haven't read the law or the original.
What it says: information for consumers is in Russian; foreign words may stand beside it, not in its place. Business customers are covered only in part.
For us: we sell to companies only (D-52), and our texts are Russian anyway. What is left is the product's name, which a visitor sees in Latin letters.
Do: no foreign word in a menu, a button or a price. When the owner chooses the name, think of registering it: a registered mark is free of the rule, say several blogs. **Lawyer.**
Confidence: medium.

## Looked for and not found

- Which words managing companies type into Yandex. Wordstat needs an account, which the owner has.
- Anything on how pages for so small a trade win customers.
- T-Bank's list of what a site must show didn't open from here on 31 December 2026; the [address](https://www.tbank.ru/business/help/business-payments/internet-acquiring/how-involve/preparing/) and its content are from 27 December.
