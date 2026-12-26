# Operations

Summary: where the platform runs, how a version is released and taken back, where data lies and for how long, backups and their rehearsal, mail, logs, the measures of success, settings and secrets, limits for each organisation, and what wakes a person up.
Read this when: you change `deploy/`, add a setting, a log line, a limit or background work, release a version, or something is broken in production.

A rule without a source is my own choice. It is made for a small team with one server and 30 to 300 buildings at first ([evidence](../discovery/evidence.md#what-the-owner-told-us)).

## Environments

| Environment | Where | Data | For |
| --- | --- | --- | --- |
| development | a developer's or session's machine: `make db`, `make dev` | made up, and the sample files | building |
| CI | GitHub Actions, `make verify` | made up, and the sample files | every pull request |
| rehearsal | a small server in Russia, switched on when needed | restored backups for one day, then deleted | restoring, and trying a release on real sizes |
| production | one server in Russia | customers' data | customers |

Production is one machine with Docker and `deploy/compose.yaml`: Caddy, the program, PostgreSQL and the PDF converter. 4 processors, 8 GB of memory and 200 GB of disk are enough for some thousand metering points: the largest consumer is files, about 2.4 GB a year for 1 000 points ([ADR-0005](../adr/0005-storage-and-migrations.md#alternatives-with-the-measurement-that-decided)), and an export needs that space a second time for a week. PostgreSQL and the program are reachable from inside only; from outside only ports 80 and 443 answer, and SSH with keys.

## Releasing a version

1. A merge to `main` builds both images in CI and names them after the commit. They hold no customer data.
2. A person starts `deploy/release.sh <commit>` on the server. Nothing is released by itself, and sessions have no access to the server.
3. The script fetches the images, checks that the last backup is younger than 26 hours, runs `server -migrate` while the old version goes on serving, and replaces the program. Caddy holds requests for up to 30 seconds while the program starts, so people see a slow answer and no error.
4. It then asks `/healthz` and runs `server -check`. If either fails within 2 minutes, the script puts the old image back and says so.

**Taking a version back** is the same script with the older commit. That works because every migration fits the version before it (S-11, [rule](../adr/0005-storage-and-migrations.md#decision)). Going back over two releases is not promised.

`/healthz` answers 200 if the program reaches the database and its migrations are the ones it knows. It names no version to the outside.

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

Before launch the owner has to: have a lawyer check this and the texts for users against law 152-FZ, register as an operator of personal data, choose the hosting and mail companies and sign with each that they process data on our behalf, and name our tax system and VAT rate for the receipts.

### Removing a closed organisation

`server -remove-closed` runs every night with the database owner's rights, because the program itself may not delete such rows. For each organisation whose `remove_after` has passed it deletes, module by module, every row with its `organisation_id`, then the organisation. The tables are found by their column, so a new table is not forgotten; a test compares the list with `data-model.md`. If it is interrupted, the next night goes on. It logs the id and the number of rows. Backups forget the data 30 days later.

### The first platform administrator

`server -platform-administrator <email>` sets the mark on a confirmed user, `-remove` before the email takes it away. It runs on the server with the owner's rights. No request does this.

## Backups

- **pgBackRest** makes a full copy every Sunday, a differential one every other night at 3:00 Moscow time, and sends the write-ahead log at least every 5 minutes. The copies are encrypted and go to storage of another company in another city, in Russia. Its version is pinned by the feature that builds it.
- Promise to ourselves: at most 5 minutes of work are lost, and the platform is back within 4 hours after the machine is gone.
- **Rehearsal, on the first Monday of each month:** `deploy/rehearse.sh` restores last night's backup on the rehearsal server, starts the current version on it, and runs `server -check -deep`: it counts rows, recomputes the sums of 100 random statements (I-04), compares the hashes of 100 random files, and signs in as a made-up user. It writes how long it took. Then the data is deleted. If there was no good rehearsal for 35 days, `server -check` says so.
- A backup nobody has restored doesn't count as one: the first customer is not let in before the first rehearsal has passed.

## Mail

Sent by SMTP with TLS through a Russian mail service, from an address of our own domain with SPF, DKIM and DMARC. Texts are in [screens.md](screens.md#messages-and-mail). Each mail is plain text with one link at most and never carries a reading, a file or a password.

While mail can't be sent, everything goes on except what needs a link: signing up, a forgotten password, a new address and accepting an invitation. Messages on the page appear anyway. Mails wait and are [tried again](accounts.md#what-people-are-told).

## What is logged

One JSON object per line on standard output, kept by Docker: time, level, request id, module, method, the route's pattern (`/periods/periods/{id}`), status, duration, `user_id`, `organisation_id`, error code; for events the consumer, event id and attempt.

**Never:** names, emails, addresses, serial numbers, names or contents of files, readings, the query string, tokens, cookies, card tokens, bodies of requests, texts typed by people. An error from the database is logged with its code and the constraint's name, not with its detail, which quotes values. A test sends each request with a marked value in every field and searches the log for it.

Caddy logs the address of the caller, time, path without the query, and status, for 14 days, to see attacks.

## Measures of success

The [measures](product.md#measures-of-success) span organisations, and row security shows a module one at a time. So each organisation is counted by itself: on `accounts.day_started.v1` the consumers `periods.measure` and `journals.measure` write rows of month, name and number into `periods_measure` and `journals_measure`. These tables hold counts and no content, so they are on the list of tables without protection. `server -measures` prints the sums by month.

| Measure | Counted from |
| --- | --- |
| Estimated days without a mark | `journals`: estimated days of each statement against the marks in the stored Excel file |
| Estimated days not settled at the next sending | `periods` and `journals`: open corrections of a period on the day the next journal is sent |
| Working time | see below |
| Wrong averages | the reference figures, in `make verify` |
| Returned journals | marks `returned` against `sent`, by quarter |

**Working time.** While a page about a period or its journal is open, the interface sends `POST /api/v1/periods/activity` with the period: on opening, on every action, and once a minute if there was a key or pointer in the last 5 minutes. `periods.measure` adds the pauses of up to 5 minutes between two signals of one person to the period of the first, and shares the time spent on the upload page equally among the periods whose files came with it. The signals name the person only by a random number that changes every day, are deleted after counting, and no figure about a person exists: the measure is for us, not for watching staff.

## Settings

In `/etc/yourpipe/env` on the server, readable by root only. None is in the repository, in an image or in a log. A missing one that is needed stops the start and is named.

| Name | Meaning |
| --- | --- |
| `DATABASE_URL`, `DATABASE_OWNER_URL`, `CALL_SECRET`, `PDF_URL` | as in [architecture.md](architecture.md#configuration) |
| `SITE_URL` | the address in links, and the only `Origin` that is accepted |
| `MAIL_URL`, `MAIL_FROM` | server with user and password; sender |
| `TBANK_TERMINAL`, `TBANK_PASSWORD`, `TBANK_URL` | card payment; without them the page offers payment by invoice only |
| `RECEIPT_TAXATION`, `RECEIPT_VAT` | tax system and VAT rate on receipts, in the bank's words; needed with the three above |
| `SUPPORT_EMAIL` | shown where people are asked to write to us |

`CALL_SECRET` and the passwords are changed once a year and at once when somebody with access leaves. A changed `CALL_SECRET` needs a restart of all processes and nothing else.

## Limits

They protect the others from one heavy organisation (S-09) and are far above ordinary use. Above one the answer is of the kind `limit`, with the code `platform.too_many` or the module's own.

| What | Limit |
| --- | --- |
| Requests of one user | 600 a minute |
| Requests without a session, from one address | 60 a minute |
| Size of an upload | 20 MB |
| Uploads of one organisation | 1 000 files a day |
| Time for one request; one database statement | 30 s; 10 s |
| Members of an organisation | 200 |
| Metering points of a building | 50 |
| Old journals of an organisation | 5 GB |
| Full downloads being made for one organisation | 1 |

Background work is shared fairly without a limit: organisations take turns, and each consumer works on one event at a time ([ADR-0002](../adr/0002-contracts-and-events.md#decision)). The queue of `journals.make` runs beside the others, so 300 journals of one organisation don't delay another one's import.

## What wakes a person up

`server -check` looks at everything below and prints what is wrong. A systemd timer runs it every 5 minutes and sends new findings to the operator's phone and mail, once when they begin and once when they end. A service outside asks `/healthz` every minute, because a dead machine can't report itself.

| Finding | When | First step |
| --- | --- | --- |
| The site doesn't answer | 3 minutes | `docker compose ps`; the log of the last minutes; take the last release back if there was one today |
| An event is parked | at once | `server -parked` names it and the log its error; repair, then `server -retry` |
| The oldest waiting event is old | 10 minutes | is a consumer hanging, or `pdf` down? restart that service |
| A journal is being made | 15 minutes | as above |
| Mail waits | 1 hour | the mail service; nothing is lost |
| A payment has no result | 24 hours | the bank's interface; enter the result as a payment by invoice if the bank confirms it |
| The last backup, the last piece of the log | 26 hours, 15 minutes | before anything else: space, network, keys of the storage |
| The last good rehearsal | 35 days | run it |
| Disk | 80 % full | exports, logs; a larger disk |
| The certificate ends | in 10 days | Caddy's log |

By day all of it comes at once. At night only the first and the backup ring; the rest waits until 8:00.

**If data of one organisation was shown to another,** or somebody unknown was inside: stop the program, keep logs and a copy of the database, tell the owner. The law gives 24 hours to report it to Roskomnadzor and 72 for the result; the owner decides with the lawyer what is said to whom.

## Keeping it current

Security updates of the machine install by themselves at night. Images and libraries are pinned, and a weekly CI job lists newer versions and known holes (`govulncheck`, `npm audit`); an update is a pull request like any other. PostgreSQL's minor versions are taken within a month, after a rehearsal.
