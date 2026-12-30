# Storage

Summary: which locks a step takes and in which order, and what happens when two people change a member or a payment at once.
Read this when: you write code that reads something first and changes it afterwards, beyond [Two at once](../invariants.md#two-at-once).

All of this is my own choice, so that two sessions don't choose differently; where it follows from an ADR, the ADR is named.

## Who waits for whom

A step that reads something and then writes because of what it read takes a lock first, at the beginning of its transaction. The lock is `pg_advisory_xact_lock` over the hash of a name and an id, which `platform/db` offers as `tx.Lock(name, id)`; it ends with the transaction. A lock on a row (`for update`) is not possible on most tables here: the program has no right to change rows of an append-only table, and PostgreSQL asks for this right.

| Lock | Taken by | Protects |
| --- | --- | --- |
| `metering.point` | `accept`, typing, taking back, choosing, answering a check, everything that changes a meter or point | the number of the next revision; `seen` and what is stored belong together |
| `metering.serial`, over organisation and number in lower case | adding, correcting, replacing, restoring | one device for each serial number |
| `periods.point` | closing, settling, moving, splitting, naming a cause, supplier's heat, making periods | the chain of periods and their statements |
| `journals.period` | ordering a journal, marks, `journals.make` when it writes | `correction_number`, the state of the newest journal |
| `ingestion.import` | reading, reading again, dropping | the state of an import |
| the row of `subscription`, `for update` ([ADR-0007](../../adr/0007-users-and-organisations.md#decision)) | claiming and releasing units, terms, payments, putting an organisation under it | the number of used units |
| `accounts.organisation` | changing roles, removing members, closing | that one administrator remains |

- A step that needs several takes them in the order of the table, and several of one kind in the order of their ids, so that two steps never wait for each other. A closing day locks every point of its building.
- A read takes no lock.
- **What was read from another module can be old** by the time it is stored, because [no call happens inside a transaction](../../adr/0002-contracts-and-events.md#decision). For a statement this is repaired by itself: readings that arrive while a period is being closed publish their event, `periods.period_closed.v1` follows, and `periods.settle` compares again after it.

## Two people at once

| They do | Result |
| --- | --- |
| remove each other as the last two administrators | the second gets `accounts.last_administrator` |
| pay twice from two windows | the second gets `accounts.payment_open` |
