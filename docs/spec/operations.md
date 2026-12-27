# Operations

Summary: where the platform runs, how a version is released and taken back, where data lies and for how long, backups and their rehearsal, mail, logs, the measures of success, settings and secrets, limits for each organisation, and what wakes a person up.
Read this when: you change `deploy/`, add a setting, a log line, a limit or background work, release a version, or something is broken in production.

A rule without a source is my own choice. It is made for a small team with one server and 30 to 300 buildings at first ([evidence](../discovery/evidence.md#what-the-owner-told-us)).

## Environments

What runs in each, the test server, the proxy and the launch are in the second part, [operations-environments.md](operations-environments.md).

| Environment | Where | Data | For |
| --- | --- | --- | --- |
| development | a developer's or session's machine: `make db`, `make dev` | made up, and the sample files | building |
| CI | GitHub Actions, `make verify` | made up, and the sample files | every pull request |
| test server | a small server in Russia, always on | made up, and the sample files | the owner looks at what was built, and a release is tried ([more](operations-environments.md#the-test-server)) |
| rehearsal | a small server in Russia, switched on when needed | restored backups for one day, then deleted | restoring, and trying a release on real sizes |
| production | one server in Russia | customers' data | customers |

Production is one machine with Docker and `deploy/compose.yaml`: Caddy, the program, PostgreSQL and the PDF converter. 4 processors, 8 GB of memory and 200 GB of disk are enough for some thousand metering points: the largest consumer is files, about 2.4 GB a year for 1 000 points ([ADR-0005](../adr/0005-storage-and-migrations.md#alternatives-with-the-measurement-that-decided)), and an export needs that space a second time for a week. PostgreSQL and the program are reachable from inside only; from outside only ports 80 and 443 answer, and SSH with keys.

## Releasing a version

1. A merge to `main` builds the images in CI: `web`, `server`, and `standins` for the test server, names them after the commit and puts them into GitHub's registry. They hold no customer data. The server reads them there with a token that can do nothing else.
2. A person starts `deploy/release.sh <commit>` on the test server, looks at what changed, and then on the production server. Nothing is released by itself, and sessions have no access to the server.
3. The script fetches the images, checks in production that the last backup is younger than 26 hours, runs `server -migrate` while the old version goes on serving, and replaces the program. Caddy holds requests for up to 30 seconds while the program starts, so people see a slow answer and no error.
4. It then asks `/healthz` and runs `server -check -release`, which looks only at what a new version can have broken: all its migrations have run, every published profile and template can be read, the PDF converter answers, and no event was parked since the start. If either fails within 2 minutes, the script puts the old image back and says so. Other findings, such as a full disk, don't take a release back.
5. Where `SITE_INDEXED` is `yes`, it tells IndexNow the addresses of the sitemap whose day of change is newer than the release before. If that fails, it says so and the release stands.

**Taking a version back** is the same script with the older commit. That works because every migration fits the version before it (S-11, [rule](../adr/0005-storage-and-migrations.md#decision)). Going back over two releases is not promised.

`/healthz` answers 200 if the program reaches the database and all migrations that it knows have run. Newer ones don't matter, because an old version has to run beside them. It names no version to the outside.

## Where data lives

D-24: server, database, files and backups are in Russia, and so are the mail service and whoever runs the machines. Files are in the database, so there is one thing to protect.

| Data | Until |
| --- | --- |
| Everything of an organisation: readings, files, statements, journals, records | 3 years after it was closed |
| Users, mails, sessions, invitations | as in [accounts.md](accounts.md#personal-data) |
| Payments, subscriptions, prices | 5 years after the payment, because of bookkeeping; to be confirmed by an accountant |
| Backups | 30 days |
| Logs of the program, of Caddy | 30 days, 14 days |
| Done events | 14 days; `platform/event` deletes them |

What the owner has to settle before launch is in the [list](operations-environments.md#before-the-first-customer).

### Removing a closed organisation

`server -remove-closed` runs every night with the database owner's rights, because the program itself may not delete such rows. For each organisation, from its day `remove_after` on, it deletes, module by module, every row with its `organisation_id`, then the organisation. The tables are found by their column, so a new table is not forgotten; a test compares the list with `data-model.md`. If it is interrupted, the next night goes on. Then the names of removed users whom no organisation has in its records any more are erased. It logs the id and the number of rows. Backups forget the data 30 days later.

### The first platform administrator

`server -platform-administrator <email>` sets the mark on a user, `-remove` before the email takes it away. It runs on the server with the owner's rights. No request does this.

## Backups

- **pgBackRest** makes a full copy every Sunday, a differential one every other night at 3:00 Moscow time, and sends the write-ahead log at least every 5 minutes. The copies are encrypted and go to storage of another company in another city, in Russia. After each copy that succeeded the script notes it with `server -backed-up` in the table `operation`. When the log last went out is known to PostgreSQL itself (`pg_stat_archiver`). If either is too old or missing, `server -check` [says so](#what-wakes-a-person-up). Its version is pinned by the feature that builds it.
- Promise to ourselves: at most 5 minutes of work are lost, and the platform is back within 4 hours after the machine is gone.
- **Rehearsal, on the first Monday of each month:** `deploy/rehearse.sh` works on the rehearsal server:
  1. it restores last night's backup, with the log up to the last piece;
  2. it starts the current version with `-quiet`: no timers, no consumers, no mail, no payment provider. So the copy writes to nobody and charges no card;
  3. `server -check -deep` finds that nothing is missing at the end: production notes the time of every check, each 5 minutes, and the last one in the copy is at most 15 minutes older than the start of the rehearsal. It recomputes the sums of 100 random statements (I-04), and compares the hashes of 100 random files;
  4. the script makes a user in the copy (`server -rehearsal-user`, which works only with `-quiet`), signs in as them, and opens a page;
  5. it deletes the data, writes how long it took, and tells production with `server -rehearsed <day>`, over SSH with a key that may run only this. It is kept in the table `operation`. If that is older than 35 days, `server -check` says so.
- A backup nobody has restored doesn't count as one: the first customer is not let in before the first rehearsal has passed.

## Mail

Sent by SMTP with TLS through a Russian mail service, from an address of our own domain with SPF, DKIM and DMARC. Texts are in [screens-messages.md](screens-messages.md#messages-and-mail). Each mail is plain text with one link at most and never carries a reading, a file or a password.

While mail can't be sent, everything goes on except what needs a link: signing up, a forgotten password, a new address and accepting an invitation. Messages on the page appear anyway. Mails wait and are [tried again](accounts.md#what-people-are-told).

## What is logged

One JSON object per line on standard output, kept by the machine's journal, which deletes by age: time, level, request id, module, method, the route's pattern (`/periods/periods/{id}`), status, duration, `user_id`, `organisation_id`, error code; for events the consumer, event id and attempt.

**Never:** names, emails, addresses, serial numbers, names or contents of files, readings, the query string, tokens, cookies, card tokens, bodies of requests, texts typed by people. An error from the database is logged with its code and the constraint's name, not with its detail, which quotes values. A test sends each request with a marked value in every field and searches the log for it.

Caddy logs the address of the caller, time, path without the query, and status, for 14 days, to see attacks.

## Measures of success

The [measures](product.md#measures-of-success) span organisations, and row security shows a module one at a time. So each organisation is counted by itself: on `accounts.day_started.v1` the consumers `periods.measure` and `journals.measure` write rows of month, name and number into `periods_measure` and `journals_measure`. These tables hold counts and no content, so they are on the list of tables without protection.

| Measure | Rows, for the month of the period | Counted from |
| --- | --- | --- |
| Estimated days without a mark | `estimated_days`, `estimated_days_unmarked` | `journals`: estimated days of each statement against the marks in the stored Excel file |
| Estimated days not settled at the next sending | `estimated_days_sent`, `estimated_days_unsettled` | `journals`: at the moment a journal of the period after it is marked as sent for the first time, the estimated days of the newest sent journal; unsettled are those whose readings had arrived by then: the days that [`periods.statements`](contracts.md#operations-of-periods) answers as `arrived` for that statement. The question is asked when the event is handled, seconds after the sending |
| Working time | `working_minutes`, one row for each period, because the aim is a median | `periods`, see below |
| Wrong averages | none | the reference figures, in `make verify` |
| Returned journals | `journals_sent`, `journals_returned` | `journals`: the marks |
| Where customers come from | `sign_up:<came_from>` in `accounts_measure`, by day: finished sign-ups with the [page and source](public-site.md#what-we-measure) they began with; `trial`, `paid` for first trials and first payments | `accounts`, in the step itself |

`working_minutes` grows with each day's signals, and the two rows about the next sending are written by the event of this sending; neither is counted again. The others are counted anew each day for the last 3 months, because journals are sent and returned late. `server -measures` prints them by month, the working time as the median of its periods.

**Working time.** While a keeper or administrator has a page of an organisation open, the interface sends `POST /api/v1/periods/activity` with the organisation, the period if the page is about one, and a random number that the browser makes for one day: on opening, on every action, and once a minute if there was a key or pointer in the last 5 minutes. The next morning `periods.measure` takes the pauses of up to 5 minutes between two signals with the same number. A pause counts for the period of its first signal. If that one had none, as on the page of the month or of files, it is shared equally among the periods that this number worked on and that were closed on that day; if there are none, it is dropped. The signals name no person, are deleted after counting, and no figure about a person exists: the measure is for us, not for watching staff.

## Settings

In `/etc/yourpipe/env` on the server, readable by root only. None is in the repository, in an image or in a log. A missing one that is needed stops the start and is named.

| Name | Meaning |
| --- | --- |
| `DATABASE_URL`, `CALL_SECRET`, `PDF_URL` | as in [architecture.md](architecture.md#configuration) |
| `DATABASE_OWNER_URL` | for the commands that a person or a timer starts: `-migrate`, `-check`, `-measures`, `-remove-closed`, `-platform-administrator`, `-rehearsed`, `-backed-up`. The program that serves people never gets it |
| `SITE_URL` | the address in links, and the only `Origin` that is accepted |
| `SITE_NAME` | the product's name in the head of each page and in mails, at most 15 characters, so that [titles](public-site-texts.md#title-and-description) keep their length; "YourPipe" if it is not set, in the program and in the web container, until the owner has chosen one |
| `SITE_INDEXED` | `yes` only in production: search engines may list the public pages. It is also how scripts and `server -check` know production: elsewhere nothing asks for backups or a rehearsal. `ready.sh` finds a production server that has it wrong |
| `SIGN_UP` | `open`, or the addresses that may sign up before the [site is open](accounts.md#before-the-site-is-open), with commas between them; `open` in development, in the tests and on the test server |
| `SITE_PROOFS` | name and content of the files by which Yandex Webmaster, Search Console and IndexNow know the site; may be empty |
| `SELLER_NAME`, `SELLER_INN`, `SELLER_OGRN`, `SELLER_ADDRESS`, `SELLER_PHONE` | who sells the product, on the public pages. These, `SITE_…` and `SUPPORT_EMAIL` are also given to the web container, which [fills them in](../adr/0011-public-pages-as-finished-html.md#decision) and doesn't start without them, `SITE_NAME` and `SITE_PROOFS` aside |
| `MAIL_URL`, `MAIL_FROM` | server with user and password; sender |
| `TBANK_TERMINAL`, `TBANK_PASSWORD`, `TBANK_URL` | card payment; without them the page offers payment by invoice only |
| `RECEIPT_TAXATION`, `RECEIPT_VAT` | tax system and VAT rate on receipts, in the bank's words; needed with the three above |
| `SUPPORT_EMAIL` | shown where people are asked to write to us |
| `ALERT_EMAIL`, `ALERT_URL` | where `server -check` sends [findings](#what-wakes-a-person-up): a mail, and a `POST` with one line of text, for a service that rings a phone |

`CALL_SECRET` and the passwords are changed once a year and at once when somebody with access leaves. A changed `CALL_SECRET` needs a restart of all processes and nothing else.

## Limits

Requests are counted in the memory of the program, for each minute, by user or by address; a restart forgets them. With several processes the limit holds in each. What a file may hold is limited [as well](operations-environments.md#files-from-outside).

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
| Full downloads being made for one member | 1 | the [one being made](accounts.md#the-full-download) is the answer |

Background work is shared fairly without a limit: organisations take turns, and each consumer works on one event at a time ([ADR-0002](../adr/0002-contracts-and-events.md#decision)). The queue of `journals.make` runs beside the others, so 300 journals of one organisation don't delay another one's import.

## What wakes a person up

`server -check` looks at everything below and prints what is wrong. A systemd timer runs it every 5 minutes; it sends new findings to `ALERT_EMAIL` and `ALERT_URL`, once when they begin and once when they end. A service outside asks `/healthz` every minute, because a dead machine can't report itself.

| Finding | When | First step |
| --- | --- | --- |
| The site doesn't answer | 3 minutes | `docker compose ps`; the log of the last minutes; take the last release back if there was one today |
| An event is parked | at once | `server -parked` names it and the log its error; repair, then `server -retry` |
| The oldest waiting event is old | 10 minutes | is a consumer hanging, or `pdf` down? restart that service |
| A journal is being made | 15 minutes | as above |
| An import or a journal failed by our fault (`ingestion.failed`, `failed`), or a request was answered with `platform.internal`, or the interface reported [a failure of its own](frontend.md#when-the-interface-itself-fails), which the program counts by hour and code in the table `failure` of `platform`, with the number of the newest request | at once, once an hour for the same code | the log of this request or event; people were told that we see it |
| Mail waits | 1 hour | the mail service; nothing is lost |
| A payment has no final answer | 24 hours | look it up at the bank; a platform administrator [settles it](accounts-subscription.md#by-card) as paid or failed. Until then nothing else is charged for this customer |
| In production the last backup, the last piece of the log | older than 26 hours, than 15 minutes, or never made. `server -check` writes something itself every 5 minutes, so there is always a new piece | before anything else: space, network, keys of the storage |
| The last good rehearsal, in production | 35 days | run it |
| Disk | 80 % full | exports, logs; a larger disk |
| The certificate ends | in 10 days | Caddy's log |

By day all of it comes at once. At night, from 22:00 to 8:00 Moscow time, only the first and the backup are sent; the rest waits until 8:00.

**If data of one organisation was shown to another,** or somebody unknown was inside: stop the program, keep logs and a copy of the database, tell the owner. The law gives 24 hours to report it to Roskomnadzor and 72 for the result; the owner decides with the lawyer what is said to whom.

## Keeping it current

Security updates of the machine install by themselves at night. Images and libraries are pinned, and a weekly CI job lists newer versions and known holes (`govulncheck`, `npm audit`); an update is a pull request like any other. PostgreSQL's minor versions are taken within a month, after a rehearsal.
