# Environments, proxy and launch

Summary: the second part of operations: what runs where and with which stand-ins, how one gets a filled product on one's own machine, the test server, what the proxy answers and with which headers, limits on what an uploaded file may do, and what has to be true before the first customer.
Read this when: you set up a machine, change `deploy/Caddyfile` or a header, read a file somebody uploaded, need data to look at, or prepare the launch.

Releases, backups, settings and alarms are in [operations.md](operations.md). A choice without a source is mine.

## What runs where

| | Development | Test server | Rehearsal | Production |
| --- | --- | --- | --- | --- |
| Address | `localhost` | its own, protected by one password for everybody who may look | none from outside | the site |
| Program and pages | from the working copy | the images of a commit on `main` | the images of production | the images of a commit on `main` |
| Database, PDF | `deploy/compose.dev.yaml` | in `compose.yaml` | a restored backup | in `compose.yaml` |
| Mail, card payment | stand-ins | stand-ins | none (`-quiet`) | the real ones |
| Data | made up, the sample | made up, the sample | customers', for one day | customers' |
| Search engines | - | `SITE_INDEXED=no` | - | `SITE_INDEXED=yes` |

### Stand-ins

`backend/cmd/standins` is one small program with the stand-ins that the [tests](testing.md#kinds-of-tests) use, so there is one of each and no further product to run. It speaks SMTP and T-Bank's requests, and has a page: all mails with their links, and all payments with the buttons "paid", "refused" and "no answer". It listens on `:8090`; the setting `STANDINS_URL` is the address under which a browser finds this page, and the one it gives as the bank's. It is in an image of its own, `standins`, which CI builds beside the two others; the image of the program doesn't contain it.

### A filled product on one's own machine

`make dev` starts everything with an empty database. `make sample` then brings the [sample as a customer](testing.md#the-sample-as-a-customer) over HTTP, by the same code as the tests, and reads the links of the mails from the stand-in. It prints the addresses and passwords of four users: administrator, keeper, viewer, platform administrator. On a database that has the sample already it says so and changes nothing. `make sample BUILDINGS=300` adds an organisation with 300 made-up buildings.

The clock is the real one, so the months after the sample are there, open and without readings. So that the subscription doesn't end with the trial, the platform administrator of the sample sets four made-up prices and enters a term of a year by invoice.

### The test server

The owner's answer of 27 December 2026 ([pull request #12](https://github.com/spushjo/YourPipe/pull/12)): one small server in Russia, always on from the first milestone.

- 2 processors, 4 GB of memory, 40 GB of disk. `deploy/compose.yaml` with `deploy/compose.test.yaml` over it, which adds the stand-ins and, for Caddy, `deploy/test.caddy`: the password in front of every address (`/healthz` aside), and `/stand-ins/*`, which leads to the page of the stand-ins (`STANDINS_URL`). So whoever has the password can open every mailed link there. All people on this server are made up. In production there is neither the file nor the image, and the address answers 404.
- **No customer's data, no real card, no real mail** (the same answer). The sample's files are the exception D-15 allows inside the studio; nobody outside gets the password.
- A person releases to it with `deploy/release.sh <commit>`, the same script as for production, and always before production. That is also how the script itself is tried.
- It has no backup, and neither the release script nor `server -check` asks for one, because `SITE_INDEXED` is `no` there.
- **The sample comes from outside.** No image holds a customer's file. `deploy/reset-test.sh` on the server empties the database and starts the program again; it refuses to run where `SITE_INDEXED` is `yes`. Then a person starts `make sample URL=https://…` in a working copy of the repository. It asks for the server's password, does everything over HTTP, and reads the links under `/stand-ins/`. Once its users exist it names the one command that has to run on the server, `server -platform-administrator …`, and goes on after Enter.
- `SIGN_UP` is `open` there: the password is in front of it.
- `server -check` runs there too and sends its findings by day only.

## What the proxy answers

`deploy/Caddyfile` serves the finished files and hands the rest to the program, in this order:

| Address | Answer |
| --- | --- |
| `/internal/*` | 404 |
| `/healthz`, `/api/*` | the program; 503 with the [usual body](architecture.md#taking-a-module-out) while it is down |
| `/` with the cookie `yp_in` and without `?site` | 302 to `/start`; `/` always has `Vary: Cookie` and is never cached |
| an address of the [app](frontend.md#addresses) | `app.html` with `X-Robots-Tag: noindex` |
| `/assets/*` | a file with a hash in its name, `Cache-Control: public, max-age=31536000, immutable`; 404 if there is none, never `app.html` |
| any other | the file of a [public page](public-site.md#pages), or the page for 404 with the status 404 |

HTML is sent with `Cache-Control: no-cache`, so that a new release is seen at once; text is compressed with zstd or gzip. The files of the release before stay: the start script of the web container copies `/assets` into a volume beside those that are there and deletes what is older than 14 days.

### Headers of every answer

| Header | Value |
| --- | --- |
| `Strict-Transport-Security` | `max-age=31536000`; without `includeSubDomains`, because other names of the domain are not ours to decide yet |
| `Content-Security-Policy` | `default-src 'none'; script-src 'self'; style-src 'self'; style-src-attr 'unsafe-inline'; img-src 'self' data:; font-src 'self'; connect-src 'self'; form-action 'self'; base-uri 'none'; frame-ancestors 'none'` |
| `X-Content-Type-Options` | `nosniff` |
| `Referrer-Policy` | `strict-origin-when-cross-origin` |
| `Permissions-Policy` | `camera=(), microphone=(), geolocation=()` |
| `Cross-Origin-Opener-Policy` | `same-origin` |
| `Server` | removed |

- **Errors need them too.** Caddy leaves out on an answer from `handle_errors` what was set before: tried on 27 December 2026, our page for 404 came without a single one. So the headers are a snippet that is imported in both places, and a test asks a page, a file, a request, an unknown address and a program that is down.
- Style attributes are allowed, because finished pages carry values in them ([ADR-0011](../adr/0011-public-pages-as-finished-html.md#measured)); inline scripts and style elements are not. A library that adds a style element at run time is given another part or none. Each journey fails if the browser reports a breach of the policy.
- The page of the bank is opened as a page of its own and not in a frame, so the policy needs no exception for it.
- A file that somebody uploaded, and a journal, come with `Content-Disposition: attachment` and their type; an unknown one as `application/octet-stream`. So nothing that was uploaded ever runs under our address.

## Files from outside

An uploaded file is the one thing a stranger can make as they like. Before `ingestion` or `journals` reads one:

| Limit | Value | Above it |
| --- | --- | --- |
| Bytes of all parts of a workbook, unpacked | 200 MB, counted while unpacking and not believed from the file's own list | `ingestion.unreadable`; for a template `journals.template_workbook` with the variant `size` |
| Parts in a workbook | 2 000 | the same |
| Rows read; cells in a row | 400 000; 200 | the same |
| Time for reading one file | 60 s | the attempt fails, and after eight of them `ingestion.failed` |
| Text of a cell kept in a result | 200 characters | cut |

- XML is read without external entities. Macros, links and pictures in a workbook are never opened.
- An old journal is stored and handed out, never read.
- **What we write into a CSV** may be a text somebody typed. In the [full download](screens-messages.md#the-full-download), a text that begins with `=`, `+`, `-`, `@`, a tab or a line break gets an apostrophe before it, because Excel would run it as a formula. Numbers and days are not touched. In a journal, texts are written as cells of the type text.

## Before the first customer

`deploy/ready.sh <address>` checks what a script can see and prints the rest as questions. Until none is open, `SIGN_UP` holds [our own addresses and the bank's](accounts.md#before-the-site-is-open), so nobody else gets in; setting it to `open` is the launch.

| What | Who | Checked by |
| --- | --- | --- |
| Hosting, mail and backup companies in Russia, each with a contract for processing data on our behalf (D-24) | owner | question |
| Registered with Roskomnadzor as an operator of personal data | owner | question |
| Offer, policy and consent from the lawyer, none a draft; how long an [accepted consent](accounts.md#personal-data) is kept | owner, lawyer | the pages of the site |
| Seller's name, INN, OGRN, address, telephone, email | owner | settings |
| Tax system and VAT rate for receipts | accountant | settings |
| T-Bank's contract, and its own check of the site, for which the public pages have to be up; one real payment and its refund | owner | question |
| Product's name and domain; rights to use the look that follows DTF (D-09) | owner | question |
| Four prices are set | owner | `GET /accounts/site` |
| Mail arrives at Yandex, Mail.ru and Gmail and not in the spam; SPF, DKIM, DMARC | session, owner | the script looks up the records |
| All [headers](#headers-of-every-answer); `http` and `www.` lead on; every address of the sitemap answers 200 | session | the script |
| The site is known to Yandex Webmaster and Search Console, and the sitemap is handed in | owner | question |
| A backup was [rehearsed](operations.md#backups); an alarm has rung a real phone | owner, session | `server -check`, question |
| `make load-test` on the real server | session | question |
