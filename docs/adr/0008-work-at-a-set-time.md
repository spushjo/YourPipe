# ADR-0008: Work at a set time is a timer in accounts, and an event for everybody else

Status: Proposed

Date: 2026-12-26

## Context

[ADR-0002](0002-contracts-and-events.md) left timers out, because no scenario needed one. The specification does: periods begin by themselves, reminders go out two days before a due day (C-19), cards are charged on the paid date (D-28), mails are tried again, exports and links expire.

An event is the wrong start for these. It needs a transaction that something else began, and it names one organisation, while a mail to somebody who is signing up or the renewal of a subscription belongs to none.

## Decision

- A module may name **timers** beside its routes: a name, a pause between two runs, and a function. `platform/timer` runs each of them in every process that runs the module, and lets only one process at a time in, with a PostgreSQL advisory lock on the name. If the process dies, the lock is free again.
- A timer runs without an organisation. It sees only the tables without row security, so it can't touch readings, periods or journals. What must happen in an organisation it says with an event.
- Each step of a timer is safe to repeat: it takes rows that are due with `for update skip locked`, and what it did is in the row.
- **Only `accounts` has timers in the first version:**

| Timer | Pause | Does |
| --- | --- | --- |
| `accounts.day` | 5 minutes | publishes `accounts.day_started.v1` for each organisation where it is past 9:00 and that has no event for this day yet. `organisation` has row security, so it reads the open table `organisation_day` (id, time zone, last day started), which `accounts` keeps in step |
| `accounts.mail` | 5 seconds | sends mails that are due |
| `accounts.payments` | 5 minutes | charges renewals and retries that are due, asks about payments without a result, sends reminders |
| `accounts.clean` | 1 hour | deletes expired links, old sessions, mails and exports, as [accounts.md](../spec/accounts.md#personal-data) says |

- The other modules listen to `accounts.day_started.v1`. It names the organisation and the day. After an outage of three days there is one event, for today; consumers work with what is due by today, not with what is due exactly today.
- A test sets the clock: `platform/timer` and every rule about time take the time from a function that `backend/tests/world` can move.

## Alternatives

- **Cron outside the program.** One more thing to install and watch, and the tests could not reach it.
- **A timer in every module.** Each would need its own way past row security to find the organisations. One event a day does it for all.
- **Delayed events** (`next_attempt_at` in the event table). They fit "this once, later" and not "every day". A changed due day would have to find and change them.

## Consequences

- `platform` grows by one package. The first feature that needs it builds it.
- An event a day for each organisation is nothing beside its readings.
- The 5 minutes mean that something "at 9:00" happens by 9:05.
