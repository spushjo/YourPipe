# ADR-0007: Users belong to organisations, and nothing stands above them

Status: Accepted

Date: 2026-12-26

Supersedes [ADR-0003](0003-customer-isolation.md). Where ADR-0001, 0002, 0004, 0005 or 0006 say "customer", read "organisation"; what changes in them is listed [below](#what-changes-in-the-other-decisions).

## Context

ADR-0003 put a `customer` above the organisations and gave every row a `customer_id` beside its `organisation_id`. The owner asked why it is there when "user" is the ordinary word. Looking for the answer showed four faults, all in the spike of the first design:

1. **The boundary that matters was held once, not three times.** D-01 says that a user sees only their own organisations. The queries named `customer_id` alone. With row security open and every filter in place, a user read a building of an organisation they are not in and added 34 readings to its meter. The drills of ADR-0003 broke the filters, or the filters and row security together, never row security alone.
2. **`customer_id` said nothing new.** An organisation has one customer, so the second key on every row followed from the first.
3. **A person could belong to one customer only,** with one role for everything. Somebody who keeps the journals of two unrelated companies needed two logins.
4. **Who keeps the device profiles had no place.** The spike gave them a made-up customer.

## Decision

- A **user** is a person who signs in. An **organisation** is a company that manages buildings. A **membership** joins the two and carries the role, so one user may have another role in each organisation.
- A **subscription** belongs to the user who pays, and covers one or more organisations. The "customer" of D-01 and D-05 is this user. It is not a table, a column or a type.
- A **platform administrator** is a user with a mark on their account. They keep device profiles and journal templates. The mark opens no organisation: without a membership they see nothing of anybody's.

Isolation has one key, `organisation_id`, and holds three times. Each hold works when the others fail.

1. **In the query.** Every query on a protected table names `organisation_id`: `= any(…)` with the organisations in scope, or the one it is about. One query can't, because it is looking for them: when a request comes in, `accounts` reads the memberships of the user who sent it, by `user_id`.
2. **In the row.** Every table with data of an organisation has `organisation_id`, not null. The migration that creates it calls `platform.protect('<table>')`, which switches on row level security: a transaction sees and writes only rows of the organisations in scope. With none in scope it sees nothing. `platform.protect` refuses a table without the column.
3. **In the role.** The program signs in as `yp_app`, which owns nothing. Each transaction takes the role of one module, which may use its own schema and two functions of `platform`: one publishes an event, the other marks one as done. A query on another module's table is refused by PostgreSQL, whatever `slice_check.py` overlooked.

`platform.append_only('<table>')` protects a table and also withholds the right to change or delete its rows. Readings, uploaded files, statements, corrections, sent journals and their files are such tables. So a closed period can't be changed in place (S-05), not even by a wrong query.

How it reaches the code:

- The scope holds the user, the mark of a platform administrator, and the role in each organisation. `Store.Tx(ctx, …)` sets role, schema, user and organisations for one transaction from it. Without a scope it fails.
- A route that names roles **narrows the scope** to the organisations in which the user has one of them, before its handler runs. If none is left, the answer is `forbidden`. So no handler compares roles, and a record of an organisation where the role is missing is "not found" on that route. `web.Admin` in place of the roles asks for a platform administrator.
- Background work acts for one organisation, with `scope.System(organisation)`. The event brings it along.
- An organisation that a request names is checked with `accounts.organisation` before anything is stored under it. It answers from the scope, not from the memberships, so it respects the narrowing.
- **An id that comes from the client may be taken,** by a repeat or by somebody else's record. A request that creates something inserts with `on conflict (<the id>) do nothing`. If that made no row, the request changes nothing and answers like a read in the organisation it names: with the record as it is stored, or "not found". The id has to be named there. Without it PostgreSQL also passes over a collision on another key, such as a serial number the organisation already has; that one is answered as `conflict`. Where the specification calls the collision a repeat, as with the same file uploaded twice, the answer is the record that exists.
- **Creating an organisation** is the one request that writes under an organisation its user is not in yet. Its transaction runs with `scope.System(<the new id>)`, so row security lets it write that organisation and its first membership and nothing else. If the id is taken, that same scope opens somebody else's organisation. So only the insert that made the organisation's row may go on to add the member; otherwise the transaction ends and the answer is read with the user's own scope.
- "Not yours" and "does not exist" give the same answer, byte for byte. A unique key on protected data other than the id contains `organisation_id`: PostgreSQL checks uniqueness [past row security](https://www.postgresql.org/docs/18/ddl-rowsecurity.html), so a key without it would tell one organisation that another has the same meter.
- **A reference between two protected tables of a module contains `organisation_id` too:** `foreign key (organisation_id, metering_point_id) references metering_point (organisation_id, id)`. PostgreSQL checks references past row security as well, and a plain one accepts a point that the writer can't see. An id of another module's record has no reference; the module asks for it through the contract, and stores under the organisation it gets back.
- `Store.Unscoped` and tables without protection are listed with their reason in the test that looks for unprotected tables: `user_account` and `session` (read before anybody is known), `subscription` (covers several organisations; holds a limit and a count, no data of theirs), device profiles, journal templates and quantities (the same for everybody). The event tables are on the list because no module has any right to them, only to the two functions.
- The primary key of `organisation` is called `organisation_id`, so that the table is protected like every other.
- `membership` has one more policy, for reading only: a user sees their own rows. It answers the one question that comes before the scope, which organisations this is.
- **Counting units** locks the subscription's row, which holds the count. Units of the other organisations it covers are not visible to the one that adds, and need not be.
- **A unit is claimed before its record is stored,** under the record's id, because the two are transactions of two modules. A repeat finds the unit claimed and stores the record. Whenever the request ends without that record stored in the organisation it names, because the id or another key is taken, the unit is released. Any other failure releases nothing, because a second copy of the request may be about to store the record. So if the process dies in between, the count is one too high until the request is repeated.

The table is `user_account` because `user` is a reserved word in PostgreSQL. `create table user` fails, and `select * from user` does not: it returns the name of the database role.

## What changes in the other decisions

| ADR | Was | Is |
| --- | --- | --- |
| 0001 | `accounts` owns customers, organisations, buildings, people, roles | users, memberships with their roles, organisations, buildings |
| 0002 | the scope is customer, organisations, user, role | the scope above |
| 0002 | one customer's events reach a consumer one at a time, and customers take turns | the same for organisations; every event names one, and none is about a customer as a whole |
| 0002 | an event carries ids and dates | and a serial number, where a consumer has to look for one: `metering.meter_added.v1` has the meter's id and number, and neither ever changes |
| 0004 | profiles are set up by the studio's administrator | by a platform administrator |

## Alternatives

- **Calling the customer "user" and changing nothing else.** Every row would carry the id of one person, and that person's colleagues would act under it. The faults above would stay.
- **Keeping the customer and adding `organisation_id` to every query.** It repairs the first fault and leaves the other three, with two keys to get right instead of one.
- **A subscription for each organisation.** One table simpler, but D-01 and D-05 speak of somebody who manages several organisations and pays by subscription.
- From ADR-0003, still rejected: only the filter in the query; a schema or database for each organisation; looking the organisation up through the building.

## Measured

On the branch `spike/users`, commit `bb60e2b`, which is the spike of ADR-0003 rebuilt this way. All its scenario tests pass, with all modules in one process and with `ingestion` apart. One place was broken at a time:

| Broken | ADR-0003 | Here |
| --- | --- | --- |
| Row security open, every filter in place | a user reads and writes in an organisation they are not in | nothing leaks |
| Every filter gone, row security in place | nothing leaks | nothing leaks |
| Both | the isolation test fails, so it does look | six tests fail |
| A taken organisation id adds a member | no such request | the test of creating an organisation fails: the stranger is in |
| A taken meter id keeps the unit it claimed | the answer is 500, and the unit stays counted | the test of a taken meter id fails |
| A serial number the organisation already has keeps the unit | the answer is 500, and the unit stays counted | the same test fails |
| Roles do not narrow the scope | one role for everything | the role test fails |
| No lock on the subscription | not tried | both tests of the limit fail |

S-09, with 500 files of three years waiting in ten organisations: another user's page took 9.1 to 9.6 ms at p95 in three runs, against 7.6 to 7.8 ms idle: at most 1.3 times, where twice is allowed. Their file was accepted after 0.43 s at most; 5 s are allowed. All on the laptop of the first measurements.

Tried on PostgreSQL 18.7 alone: with row security on, a row with a plain reference to another organisation's point was accepted, although a `select` did not show that point. With `organisation_id` in the reference it was refused. The spike has no such reference.

## Consequences

- **Turns are now per organisation,** so a user with many has many turns. The wait of others grows by one file for each organisation that is importing, some 0.04 s with three years of daily rows and 0.5 s with three years of hourly ones. Ten organisations sending hourly history at once would reach the mark of 5 s.
- A new organisation is visible to its creator only. Everybody else is added to it; `accounts/organisations.md` may offer to copy the members of another one.
- It does not help against a wrong organisation in the scope, a file handed to the wrong person outside the program, or a log line. `REVIEW.md` covers those.
- If a building's history moves with it to another organisation, append-only rows need a function of `platform` that changes `organisation_id` and nothing else.
- Settings last for one transaction, so a connection pooler in transaction mode stays possible.

## What would make us think again

- S-09 fails in `make load-test` because one user imports into many organisations: let organisations under one subscription share a turn.
- A contract that demands a separate database, or row security above a tenth of a query's time.
