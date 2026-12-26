# ADR-0002: Modules meet in typed calls and in events from an outbox

Status: Accepted, amended by [ADR-0007](0007-users-and-organisations.md): there is no customer any more, read "organisation"

Date: 2026-12-26

## Context

Modules need answers from each other (which readings does this point have?) and news (readings arrived). Whatever carries them has to work the same inside one process and between two (S-06), survive a crash (S-04) and keep one customer's backlog away from the others (S-09).

## Decision

**A contract** is the package `contract` of a module and nothing else of it. It holds the operations others may call, the events it publishes, and the plain types of both. It imports only the standard library, `platform` and `decimal`.

**Calls.** An operation is declared once, `var Days = call.Define[DaysRequest, []Day]("metering.days")`. The owner answers it with `Handle`, others use `Call`. If the module runs in the same process, `Call` goes straight to the handler. If not, it goes over HTTP to the address given at start-up, with the scope (customer, organisations, user, role) signed by a secret the processes share. The caller's code is the same.

- An operation that changes something is safe to repeat: it carries an id chosen by the caller, and the second time answers like the first.
- An operation that reads takes a list of ids where a screen would need many.
- No call happens inside a database transaction. `call` refuses it, because a waiting transaction holds a connection, and because it would only seem to be one transaction once the modules run apart.
- A failure keeps its kind (`not_found`, `invalid`, `conflict`, `forbidden`, `sign_in`, `limit`) across the process border. A process that can't be reached is `unavailable`. Anything else is `internal`, and its text stays in the log.

**Events.** An event is declared in the publisher's contract, `event.Define[ReadingsAcceptedV1]("metering.readings_accepted.v1")`. `Publish` writes it in the transaction that made it true. It carries ids and dates, not values: the consumer asks for the state of now, so late and repeated news do no harm.

- An event names the organisation it is about, and its consumer sees that organisation and no other ([ADR-0003](0003-customer-isolation.md)). The rare event about a customer as a whole says so explicitly.
- A consumer has a name, `periods.settle`. It does its slow work without a transaction, then calls `Finish`, which writes the effect and the mark "done" together.
- The mark alone is not enough. The effect also has a natural key, for example period, day and revision for a correction: other news can lead to the same fact. The spike had this fault, and a redelivered event kept failing until the key was there.
- One customer's events reach a consumer one at a time and in order. Between customers the one served longest ago is next.
- So reactions that must not overtake each other belong to one consumer, even for different events. `ingestion.import` takes both a new file and a new meter. As two consumers, a meter added while its file was being read left the file waiting for ever; the spike showed it.
- Each consumer has one worker (`-workers 1`). More of them import faster and slow every page: see [ADR-0001](0001-one-program-made-of-modules.md#measured).
- An event of a kind that this version doesn't know, sent by a newer one beside it, is left for the newer one, like an outage.
- A failed attempt is repeated after 2, 4, 8 … seconds. After the eighth the event is parked: an error in the log that names it, and the queue goes on. `server -parked` lists such events and `server -retry` starts one again. A consumer whose record a user watches uses `Delivery.Last` to write into it, on the last attempt, that it failed.
- `unavailable` is not a failed attempt. The event is tried again every 10 seconds for as long as the outage lasts, and never parked for it. An answer that takes longer than 30 seconds does count, because the request itself may be the reason.
- Background work inside a module is the same thing: an event the module publishes to itself, such as `ingestion.import_received.v1`.

**Changing a contract.** New fields and operations may be added. A field is never renamed, removed or given another meaning; that is a new operation, or an event ending in `.v2` published beside the old one until nobody listens.

## Alternatives

- **Go interfaces, wired at start-up.** Familiar, and good inside one process. On the day a module leaves, somebody has to write a client and a server for every contract it uses or offers. Here that day changed 0 files.
- **Only calls, no events.** `metering` would have to know that `periods` exists, and a crash between two calls would lose a correction.
- **River**, a job queue on PostgreSQL. Mature, and it writes jobs in the same transaction. The limit per customer, which S-09 needs, is only in its [paid version](https://riverqueue.com/docs/pro/concurrency-limits). Our part is 261 lines (`event.go` and its SQL).
- **A message broker.** One more thing to run, back up and watch, and it needs the outbox anyway.

## Measured

- Turns between customers: with 400 large files of others waiting and three workers, a small file was accepted after 53 ms at the median. First come, first served: 6.2 s, which is the whole backlog.
- One file of 20 MB with 400 000 lines keeps the only worker for 3.1 s, and one of 26 280 lines, three years of hours, for 0.5 s.
- The scenario tests ran twice, with all modules in one process and with `ingestion` in a second one. In the product all of `backend/tests` does, in every `make verify`, so a contract that would not survive a move fails the day it is written.
- An outage longer than all eight attempts together parked the event until `unavailable` was told apart from failure. Since then the import finishes by itself when the other process is back.
- Moving a call into a transaction was refused with the message "call first, then write".

## Consequences

- Two processes share the database and with it the event tables. A module that also gets its own database needs a relay between the two sets of tables. That would be a change in `platform/event` only, but nobody has tried it.
- Addresses under `/internal/` are for the processes of one installation. The proxy never forwards them.
- There is no timer yet, because no scenario needs one before polling exists. The table already has the time of the next attempt to build it on.

## What would make us think again

- More than one parked event a week that needed no change in code: the retries are wrong.
- A consumer that has to serve one customer faster than one event at a time.
- Polling: a driver waits for the network, not for the processor. When the first one is built, its consumer needs more workers than the one that reads files.
