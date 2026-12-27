# Monitoring

Summary: what wakes a person up, what is logged and what never is, and how the measures of success are counted.
Read this when: you add a log line, background work or a measure, or something is broken in production.

A rule without a source is my own choice.

## What wakes a person up

`server -check` looks at everything below and prints what is wrong. A systemd timer runs it every 5 minutes; it sends new findings to `ALERT_EMAIL` and `ALERT_URL`, once when they begin and once when they end. A service outside asks `/healthz` every minute, because a dead machine can't report itself.

| Finding | When | First step |
| --- | --- | --- |
| The site doesn't answer | 3 minutes | `docker compose ps`; the log of the last minutes; take the last release back if there was one today |
| An event is parked | at once | `server -parked` names it and the log its error; repair, then `server -retry` |
| The oldest waiting event is old | 10 minutes | is a consumer hanging, or `pdf` down? restart that service |
| A journal is being made | 15 minutes | as above |
| An import or a journal failed by our fault (`ingestion.failed`, `failed`), or a request was answered with `platform.internal`, or the interface reported [a failure of its own](../interface/frontend.md#when-the-interface-itself-fails), which the program counts by hour and code in the table `failure` of `platform`, with the number of the newest request | at once, once an hour for the same code | the log of this request or event; people were told that we see it |
| Mail waits | 1 hour | the mail service; nothing is lost |
| A payment has no final answer | 24 hours | look it up at the bank; a platform administrator [settles it](../modules/accounts/payment.md#by-card) as paid or failed. Until then nothing else is charged for this customer |
| In production the last backup, the last piece of the log | older than 26 hours, than 15 minutes, or never made. `server -check` writes something itself every 5 minutes, so there is always a new piece | before anything else: space, network, keys of the storage |
| The last good rehearsal, in production | 35 days | run it |
| Disk | 80 % full | exports, logs; a larger disk |
| The certificate ends | in 10 days | Caddy's log |

By day all of it comes at once. At night, from 22:00 to 8:00 Moscow time, only the first and the backup are sent; the rest waits until 8:00.

**If data of one organisation was shown to another,** or somebody unknown was inside: stop the program, keep logs and a copy of the database, tell the owner. The law gives 24 hours to report it to Roskomnadzor and 72 for the result; the owner decides with the lawyer what is said to whom.

## What is logged

One JSON object per line on standard output, kept by the machine's journal, which deletes by age: time, level, request id, module, method, the route's pattern (`/periods/periods/{id}`), status, duration, `user_id`, `organisation_id`, error code; for events the consumer, event id and attempt.

**Never:** names, emails, addresses, serial numbers, names or contents of files, readings, the query string, tokens, cookies, card tokens, bodies of requests, texts typed by people. An error from the database is logged with its code and the constraint's name, not with its detail, which quotes values. A test sends each request with a marked value in every field and searches the log for it.

Caddy logs the address of the caller, time, path without the query, and status, for 14 days, to see attacks.

## Measures of success

The [measures](../product/capabilities.md#measures-of-success) span organisations, and row security shows a module one at a time. So each organisation is counted by itself: on `accounts.day_started.v1` the consumers `periods.measure` and `journals.measure` write rows of month, name and number into `periods_measure` and `journals_measure`. These tables hold counts and no content, so they are on the list of tables without protection.

| Measure | Rows, for the month of the period | Counted from |
| --- | --- | --- |
| Estimated days without a mark | `estimated_days`, `estimated_days_unmarked` | `journals`: estimated days of each statement against the marks in the stored Excel file |
| Estimated days not settled at the next sending | `estimated_days_sent`, `estimated_days_unsettled` | `journals`: at the moment a journal of the period after it is marked as sent for the first time, the estimated days of the newest sent journal; unsettled are those whose readings had arrived by then: the days that [`periods.statements`](../modules/periods/api.md#operations-for-other-modules) answers as `arrived` for that statement. The question is asked when the event is handled, seconds after the sending |
| Working time | `working_minutes`, one row for each period, because the aim is a median | `periods`, see below |
| Wrong averages | none | the reference figures, in `make verify` |
| Returned journals | `journals_sent`, `journals_returned` | `journals`: the marks |
| Where customers come from | `sign_up:<came_from>` in `accounts_measure`, by day: finished sign-ups with the [page and source](../public-site/pages.md#what-we-measure) they began with; `trial`, `paid` for first trials and first payments | `accounts`, in the step itself |

`working_minutes` grows with each day's signals, and the two rows about the next sending are written by the event of this sending; neither is counted again. The others are counted anew each day for the last 3 months, because journals are sent and returned late. `server -measures` prints them by month, the working time as the median of its periods.

**Working time.** While a keeper or administrator has a page of an organisation open, the interface sends `POST /api/v1/periods/activity` with the organisation, the period if the page is about one, and a random number that the browser makes for one day: on opening, on every action, and once a minute if there was a key or pointer in the last 5 minutes. The next morning `periods.measure` takes the pauses of up to 5 minutes between two signals with the same number. A pause counts for the period of its first signal. If that one had none, as on the page of the month or of files, it is shared equally among the periods that this number worked on and that were closed on that day; if there are none, it is dropped. The signals name no person, are deleted after counting, and no figure about a person exists: the measure is for us, not for watching staff.
