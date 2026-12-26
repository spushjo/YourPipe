---
paths:
  - "backend/**"
---

# Backend rules

One Go program made of modules. The map, the paths of a request and an event, and the versions are in `docs/spec/architecture.md`; the reasons and measurements in `docs/adr/`. If a rule stands in the way of a feature, stop and say so in the pull request; don't work around it.

## Where code goes

- A feature changes one module, `internal/modules/<name>`. If you need something from another, extend that module's contract in a commit of its own.
- One file per topic, with handler, rule and SQL together. No layers, no `utils`, no interface with one implementation.
- `internal/platform` knows no word of the business, and features don't change it: every module depends on it.
- `internal/app/app.go` changes only when a module is added.
- A reported number is computed in `periods/calc` and nowhere else. That package is pure: days and values come in as parameters. A change to a rule raises `calc.Version`.
- No branch on a meter's model or serial number outside a device profile or a driver.

## Other modules

- Import only their `contract`, and only along the arrows in ADR-0001. A new arrow needs an ADR.
- Never name another module's table, not in a join and not in a foreign key. Its role in the database would refuse it anyway.
- Call other modules before or between transactions, never inside `Store.Tx`. It is refused at run time: a waiting transaction holds a connection.
- A contract operation that changes something takes an id from its caller and may be repeated. One that serves lists takes many ids.
- In a contract, add; never rename, remove or change the meaning of a field. A new meaning is a new operation or an event `.v2`.
- An event carries ids and dates, and names its organisation. The consumer asks for the values of now.
- `fault.Unavailable` goes back to the caller as it is: the event worker waits for the other process without counting an attempt.
- Reactions that must not overtake each other share one consumer: only within a consumer are a customer's events handled one at a time.
- A consumer does slow work first, then writes its effect inside `Finish`, on a natural key with `on conflict do nothing`. The mark "done" doesn't cover other news that leads to the same fact.

## Data

- Every table of customer data has `customer_id uuid not null`, and `organisation_id uuid not null` if it belongs to one. Its migration calls `platform.protect`, or `platform.append_only` for what must never change.
- Every query on such a table names `customer_id` too. Row security is the second hold, not an excuse.
- Unique keys on customer data contain `customer_id`, and `organisation_id` if the table has it. Otherwise the error tells one what another has.
- An organisation named in a request is checked with `accounts.organisation` before anything is stored under it.
- "Not yours" is answered exactly like "does not exist": `fault.NotFound`, same code.
- `Store.Unscoped` only for tables on the list in the table test. Background work acts for one organisation, `scope.System(customer, organisation)`.
- Migrations: next number in your module, forward only, never edit a released one, and the version now running must still work on the result. Remove a column one release after its last use.
- Quantities, volumes and hours are `decimal.Decimal`, `numeric` or `jsonb`, never `float64`: sums would depend on the order. Round only where `01-domain-model` says.
- Nothing is deleted that another module may point to; archive it.

## Routes and errors

- Declare routes in the module with `web.JSON`, with a summary, the roles, and typed request and response. Then `make gen`; never edit a generated file.
- Return a `fault` for what a user can act on, with a code `<module>.<case>` and its Russian text in the module's translation file. Return other errors as they are; they are logged and shown as "internal".
- Never put personal data, file contents or a session into a log line or an error text.

## Tests

- Tests are black-box, over HTTP, against PostgreSQL (`make db`), in `backend/tests/<module>/`. They run in parallel, each with its own database.
- Each new route is asked by another customer and by a user of another organisation. Each new table shows up in the table test by itself.
- Expected numbers come from `tools/reference/expected/`.
- `slice_check.py tables` compares words: an SQL comment, a column, or a string with `from` or `update` in it, that equals the name of another module's table counts as a crossing. Give tables two-word names if one is an everyday word.
