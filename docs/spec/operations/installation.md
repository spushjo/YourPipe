# The installation

Summary: what the servers are for and what may lie on them, what gets in from outside and how much of it, what goes out as headers, log and mail, and which settings have a meaning one can get wrong.
Read this when: you change `deploy/`, read a file somebody uploaded, set a limit, write a line into the log, send a mail, or add a setting.
Status: waiting for Q-42, Q-43

## Purpose

**The problem.** A file is the one thing a stranger can make as they like, one heavy customer can slow down all others, and a copy of the platform can write to real people.

**Whose job.** Whoever sets up or changes a server, and every session whose feature touches the outside. It is done when a stranger's file or a heavy customer harms nobody else, and when a copy of the platform can't be taken for the real one, by a person or by itself.

How it is kept running is in [Running the platform](running.md).

## Out of scope

| What | Where it comes |
| --- | --- |
| How long we keep what about people | [Leaving](../customers/leaving.md#what-we-keep-about-people) |
| Folders, commands of the repository, versions | [Repository](../development/repository.md) |

## The servers

| | Test server | Spare server | Production |
| --- | --- | --- | --- |
| For | looking at what was built, trying a release (D-40) | rehearsing backups, taking over (D-54) | customers |
| When | always, from the first milestone | always rented, at another company | always |
| Data | made up, and the sample's files | customers', for the hours of a rehearsal, else none | customers' |
| Mail, bank, the register of verifications | stand-ins | none, unless it has taken over | the real ones |
| Who gets in | whoever has the one password | nobody | everybody |
| Search engines | forbidden | forbidden | allowed |

- `INST-01` **All servers that see customers' data must be in Russia** (D-24), and with each company behind them there is a [contract for it](launch.md#before-the-first-real-person).
- `INST-02` Production is one machine with the proxy, the program, the database, the converter to PDF and the virus scanner. Only the web and SSH with keys can be reached from outside. **The spare one is as large.** We take 4 processors, 16 GB of memory and 200 GB of disk for some thousand metering points (our choice; the scanner alone [wants 3 GB](../../research/accounts-and-law.md#what-is-missing), the rest is not measured on a server).
- `INST-03` Four settings of the machine [decide whether the data survives](../../research/running-it.md#small-settings-that-decide-much): where the database's volume is mounted, its checksums, limits on the memory of everything beside it, and no published ports, because Docker goes past the firewall. `deploy/ready.sh` checks them on the real server.

### The test server

- `INST-04` **It must hold no customer's data, no real card, no real mail** (D-40). The sample's files are the exception, so nobody outside the studio gets the password (D-15, a default).
- `INST-05` The password must be asked before every address, that of the stand-ins too, where the links of all mails can be read.
- `INST-06` **The sample comes from outside:** no image holds a customer's file. One command fills a running installation over HTTP, by the same code as the [tests](../development/test-cases.md#the-sample-as-a-customer). Emptying the database first is a script on that server, and it refuses to run in production.

### Stand-ins

One small program plays mail server, bank and state register for tests, development and the test server. It shows every mail with its links, lets one answer a payment with "paid", "refused" and nothing, and can be late, silent or wrong. It is an image of its own, and **production has neither the image nor its address**.

On one's own machine one command starts everything, and a second one fills it with the sample and prints whom one can sign in as. It is good when a session that has never seen the product looks at October's journal ten minutes after cloning, and at a month with 300 made-up buildings with one word more.

## Files from outside

A file is the one thing a stranger can make as they like. [OWASP](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html) asks for limits before and after unpacking; the numbers are our choice.

| | Limit |
| --- | --- |
| Size of a file | 20 MB |
| A workbook, unpacked | 200 MB and 2 000 parts, counted while unpacking and never believed from the file's own list |
| Rows; cells in a row | 400 000; 200 |
| Time for reading one | 60 s |
| Text kept from a cell | 200 characters |

- `INST-07` **Above a limit the file must be refused with a reason** that says what to do. It must never take the program down or hold up another file.
- `INST-08` The type must be told from the content, not from the ending.
- `INST-09` XML must be read without external entities. Macros, links and pictures in a workbook must never be opened.
- `INST-10` **What was uploaded must never run under our address:** it is handed out as a download only, with its type, an unknown one as mere bytes. An old journal is stored and handed out, never read.
- `INST-11` **A text we write into a CSV** and that begins with `=`, `+`, `-`, `@`, a tab or a line break must get an apostrophe before it, because Excel would run it as a formula. Numbers and days stay as they are. In a journal, texts are cells of the type text.

### Viruses

Colleagues open each other's files, and [the state's list of measures](../../research/accounts-and-law.md#what-is-missing) names a scanner also for the lowest level.

- `INST-12` Every file from a person must be scanned when it arrives: meters' files, old journals, acts, documents, templates. An infected one is refused, says why, and isn't stored.
- `INST-13` **A scanner that is down must never stop a journal.** The file is read and counts; until it was scanned, only whoever uploaded it can fetch it, and the full download names it as left out.
- `INST-14` If a stored file is found out later, nobody may fetch it any more, the full download names it as left out, and the uploader [is told](../journal/notifications.md#messages-and-the-mail-of-the-morning). Its readings stay: we read numbers from it and run nothing.
- `INST-15` ClamAV's own servers [refuse Russian addresses](../../research/accounts-and-law.md#what-is-missing), so its lists come from a mirror. Which one is tried on the test server. If the lawyer says that an assessed product is needed (Q-42), it takes this place.

## Limits

They protect everybody else from one heavy customer (S-09) and are far above ordinary use. All are our choice. A request is one that the program answers: files the proxy hands out don't count.

| What | Limit |
| --- | --- |
| Requests of one user | 600 a minute |
| Requests of one address without a session; the bank's messages don't count | 60 a minute |
| Different meters' files of one organisation | 1 000 a day |
| Members and open invitations of an organisation | 200 |
| Metering points of a building that aren't archived | 50 |
| Old journals of an organisation | 5 GB |
| Full downloads being made for one person | 1 |
| Time for a request; for an upload; for one question to the database | 30 s; 5 min; 10 s |

- `INST-16` Whoever meets one must be told which it is and when or how it goes on. Attempts to sign in have [their own](../customers/signing-in.md#signing-in).
- `INST-17` A download may take as long as something flows.
- `INST-18` **Work in the background has no limit but turns:** organisations take turns, and 300 journals of one delay nobody's file.

## What the proxy answers

- `INST-19` Requests between parts of the program must never get in from outside.
- `INST-20` **A missing file of the interface must be 404 and never a page:** a browser that gets a page where it expects a script shows nothing at all.
- `INST-21` Files with a hash in their name may be kept for a year; pages are asked for anew each time, so a release is seen at once. **The files of the release before stay for 14 days**, because pages stay open.
- `INST-22` `/` differs for whoever [is signed in](../pages/public-site.md#who-is-signed-in-already), so nobody may cache it. Answers of the program must never be cached, prices for the public pages aside.
- `INST-23` If the program is down, the public pages must stay up, and the product's own pages say that it is being repaired and that nothing is lost.

### Headers of every answer

| Header | Value |
| --- | --- |
| `Strict-Transport-Security` | `max-age=31536000` |
| `Content-Security-Policy` | `default-src 'none'; script-src 'self'; style-src 'self'; style-src-attr 'unsafe-inline'; img-src 'self' data:; font-src 'self'; connect-src 'self'; form-action 'self'; base-uri 'none'; frame-ancestors 'none'` |
| `X-Content-Type-Options` | `nosniff` |
| `Referrer-Policy` | `strict-origin-when-cross-origin` |
| `Permissions-Policy` | `camera=(), microphone=(), geolocation=()` |
| `Cross-Origin-Opener-Policy` | `same-origin` |
| `Server` | removed |

These are [OWASP's](https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html) values. Only the first differs: it asks for two years and `includeSubDomains`, and other names of our domain aren't ours to decide yet.

- `INST-24` **Errors must have them too.** Caddy drops on an error page what was set before: tried on 27 December 2026, our page for 404 came without a single one. A test asks a page, a file, a request, an unknown address, and a program that is down.
- `INST-25` Style attributes are allowed because [finished pages carry values in them](../../adr/0011-public-pages-as-finished-html.md#measured); scripts and style elements inside a page are not. A library that needs one is given another part or none. Each journey fails if the browser reports a breach.
- `INST-26` The bank's page is opened as a page, not in a frame, so nothing is excepted for it.

## What is logged

For each request: time, its number, the route's pattern (`/periods/periods/{id}`), status, duration, the ids of user and organisation, the error's code. For work in the background: what, which attempt. It is kept for 30 days and [copied away every day](recovery.md#when-data-has-leaked).

**Never:** names, emails, addresses, serial numbers, names or contents of files, readings, what somebody typed, the part of an address after `?`, tokens, cookies, cards, bodies of requests. An error of the database is logged by its code and not by its text, which quotes values. A test sends every request with a marked value in each field and searches the log for it.

A failure in somebody's browser is reported to us by kind and place in our code, never with its text, which can quote what they typed. The proxy keeps callers' addresses for 14 days, to see attacks.

## Mail

- `INST-27` Mail must be sent through a Russian mail service, from an address of our own domain with SPF, DKIM and DMARC.
- `INST-28` **It must be plain text with one link at most, and never hold a reading, a file or a password** (our choice).
- `INST-29` **While mail can't be sent, everything must go on** except what needs a link: signing up, a forgotten password, another address, accepting an invitation. These pages say so.
- `INST-30` A waiting mail is tried again for 3 days; one about work [only until its day ends](../journal/notifications.md#messages-and-the-mail-of-the-morning).
- `INST-31` A mail that lands in the spam looks sent to us. So the pages that wait for one say to look there, and how to write to us.

## Settings

The code lists them. A missing one that is needed stops the start and is named. None is in the repository, an image or the log. These can be got wrong:

| Setting | Meaning |
| --- | --- |
| Access to the database as its owner | only commands started by a person or a timer have it. **The program that serves people never does**, or the protection of the rows is worth nothing |
| `SITE_INDEXED` | `yes` in production only. It is also how scripts know production: they refuse to empty it, and elsewhere nobody asks for backups |
| `SIGN_UP` | `open`, or the addresses that [may sign up before the launch](../customers/first-day.md#signing-up) |
| `SITE_URL` | the address in links, and the only one from which a change is accepted |
| `SITE_NAME`, `SELLER_…`, `SUPPORT_EMAIL` | who sells what, on the [public pages](../pages/public-site.md#addresses) and in mails (D-57). The pages don't start without them; only the name has a value of its own, "YourPipe" |
| The bank's keys; tax system and VAT rate | without them the page offers payment by invoice only. The accountant names the last two (Q-43) |
| Hours and days of [the phone and of releases](running.md#service-targets) | Moscow time |

Passwords and keys are changed once a year, and at once when somebody who had access leaves.

`INST-32` **The first platform administrator** is named by a command on the server, and a lost [second factor](../customers/signing-in.md#signing-in) is reset there too. No request can do either: whoever could, would have everybody's device profiles in hand.

## Must never happen

- `INST-33` The test server is found by a search engine, writes to a real person, or holds a customer's file beside the sample.
- `INST-34` A script that empties, fills or rehearses runs in production.
- `INST-35` An uploaded file is opened by a browser as a page of ours.

## Good when

| What a person can tell us | Until then, a session checks |
| --- | --- |
| Nobody notices that somebody else is moving in with three years of files | `make load-test` ([S-09](../system/scenarios.md)), once on the real server |
| The keeper with a broken file knows what to do | each of the [files made to do harm](../development/testing.md#files-made-to-do-harm), and the EICAR test file as an old journal: a reason, no crash, the file beside it is read |
| A keeper closes October while the scanner is down | stop it, upload, close; a colleague gets the journal but not yet the file |
| The owner finds their way on the test server alone | one password, then the sample's October as keeper and as viewer |
| Our own headers and settings hold where it counts | `deploy/ready.sh` against the real address, after each release that touches `deploy/` |

## Open questions

- Which mirror of the scanner's lists is reliable, and whether its memory leaves enough for the rest. The test server shows both.
- Whether GitHub's registry can be reached from Russian servers every day. Count on the test server for a month.
