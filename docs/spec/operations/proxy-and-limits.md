# Proxy, headers and limits

Summary: what the proxy answers and with which headers, limits on what an uploaded file may do, and limits for each organisation.
Read this when: you change `deploy/Caddyfile`, a header or a limit, or read a file somebody uploaded.

A rule without a source is my own choice.

## What the proxy answers

`deploy/Caddyfile` serves the finished files and hands the rest to the program, in this order:

| Address | Answer |
| --- | --- |
| `/internal/*` | 404 |
| `/healthz`, `/api/*` | the program; 503 with the [usual body](../system/architecture.md#taking-a-module-out) while it is down |
| `/` with the cookie `yp_in` and without `?site` | 302 to `/start`; `/` always has `Vary: Cookie` and is never cached |
| an address of the [app](../interface/frontend.md#addresses) | `app.html` with `X-Robots-Tag: noindex` |
| `/assets/*` | a file with a hash in its name, `Cache-Control: public, max-age=31536000, immutable`; 404 if there is none, never `app.html` |
| any other | the file of a [public page](../public-site/pages.md#pages), or the page for 404 with the status 404 |

HTML is sent with `Cache-Control: no-cache`, so that a new release is seen at once; text is compressed with zstd or gzip. The files of the release before stay: the start script of the web container copies `/assets` into a volume beside those that are there and deletes what is older than 14 days.

## Headers of every answer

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
- Style attributes are allowed, because finished pages carry values in them ([ADR-0011](../../adr/0011-public-pages-as-finished-html.md#measured)); inline scripts and style elements are not. A library that adds a style element at run time is given another part or none. Each journey fails if the browser reports a breach of the policy.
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
- **What we write into a CSV** may be a text somebody typed. In the [full download](../modules/accounts/full-download.md#what-is-inside), a text that begins with `=`, `+`, `-`, `@`, a tab or a line break gets an apostrophe before it, because Excel would run it as a formula. Numbers and days are not touched. In a journal, texts are written as cells of the type text.

## Limits

Requests are counted in the memory of the program, for each minute, by user or by address; a restart forgets them. With several processes the limit holds in each. What a file may hold is limited [as well](#files-from-outside).

They protect the others from one heavy organisation (S-09) and are far above ordinary use.

| What | Limit | Above it |
| --- | --- | --- |
| Requests of one user | 600 a minute | `platform.too_many` |
| Requests without a session, from one address; a provider's notifications of payments don't count | 60 a minute | `platform.too_many` |
| Size of an uploaded file | 20 MB | `too_large` of the module, of the kind `invalid` |
| Different files uploaded by one organisation on a calendar day; the same file again doesn't count | 1 000 | `ingestion.too_many_files` |
| Time for one request with JSON; for an upload | 30 s; 5 min | the connection ends |
| Time for a download | none, as long as something flows; 1 min without it | the connection ends |
| Time for one database statement | 10 s | `platform.internal` |
| Members and open invitations of an organisation | 200 | `accounts.too_many_members` |
| Metering points of a building that are not archived | 50 | `metering.too_many_points` |
| Old journals of an organisation | 5 GB | `journals.old_journals_full` |
| Full downloads being made for one member | 1 | the [one being made](../modules/accounts/full-download.md#how-it-is-made) is the answer |

Background work is shared fairly without a limit: organisations take turns, and each consumer works on one event at a time ([ADR-0002](../../adr/0002-contracts-and-events.md#decision)). The queue of `journals.make` runs beside the others, so 300 journals of one organisation don't delay another one's import.
