# ADR-0003: The database refuses what the code forgot

Status: Accepted

Date: 2026-12-26

## Context

A user sees only their own organisations and what belongs to them (D-01). Agents write the queries, at night, and one of them will forget a filter (S-03). A leak can't be taken back.

## Decision

Isolation holds three times. Each hold works when the others fail.

1. **In the query.** Every query on a customer's table names `customer_id`. It makes the intent readable and the plan good.
2. **In the row.** Every table with customer data has `customer_id`, and `organisation_id` if the row belongs to one organisation, both not null. The migration that creates it calls `platform.protect('<table>')`, which switches on row level security: a transaction sees only rows of its customer, and only of the organisations its user belongs to. Without a customer it sees nothing.
3. **In the role.** The program signs in as `yp_app`, which owns nothing. Each transaction takes the role of one module, which may use one schema. A query on another module's table is refused by PostgreSQL, whatever `slice_check.py` overlooked.

`platform.append_only('<table>')` protects a table and also withholds the right to change or delete its rows. Readings, uploaded files, statements, corrections, sent journals and their files are such tables. So a closed period can't be changed in place (S-05), not even by a wrong query.

How it reaches the code:

- `Store.Tx(ctx, …)` sets role, schema, customer and organisations for one transaction, from the scope in the context. Without a scope it fails.
- `Store.Unscoped` is for the few tables without a customer. They are listed with their reason in the test that looks for unprotected tables: sessions (read before the customer is known), device profiles, journal templates and quantities (the studio's).
- Background work acts for one customer at a time, with `scope.System(customer)`. The event brings the customer along.
- "Not yours" and "does not exist" give the same answer, byte for byte. Unique keys of customer data contain `customer_id`: PostgreSQL checks uniqueness [past row security](https://www.postgresql.org/docs/18/ddl-rowsecurity.html), so a key without it would tell one customer that another has the same meter.

## Alternatives

- **Only the filter in the query,** as in WTrain, with a test that each feature extends. The test guards what somebody thought of.
- **A schema or a database per customer.** Stronger, but every migration runs once per customer, and D-01 asks for one service.
- **Organisations only in the code.** Rejected because D-01 speaks of organisations, not only of customers.
- **Looking the organisation up through the building** instead of storing it on each row. It would tie every table to `accounts`, and it can't express that old records stay with the organisation that made them (question Q-17).

## Measured

One place of the spike was broken at a time, and the whole test suite run:

| Broken | Result |
| --- | --- |
| Filter gone from the query for one building | another customer still gets "not found" |
| Filter gone from every read query of four modules | the same |
| Filter gone and row security open | the isolation test fails, so it does look |
| A new table without `protect` | the table test fails |
| The right to change append-only tables given back | the test of what the database refuses fails |

Row security costs little: a month of one point took 0.41 ms with it and 0.39 ms without, among 330 000 readings.

## Consequences

- It does not help against a wrong customer in the scope, a file handed to the wrong person outside the program, or a log line. `REVIEW.md` covers those.
- If a building's history moves with it to another organisation, append-only rows need a function of `platform` that changes `organisation_id` and nothing else.
- Settings last for one transaction, so a connection pooler in transaction mode stays possible.

## What would make us think again

A customer whose contract demands a separate database, or row security above a tenth of a query's time.
