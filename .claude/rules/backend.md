---
paths:
  - "backend/**"
---

# Backend rules

One Go program made of modules. The modules and the paths of a request and an event are in `docs/spec/system/architecture.md`, the records and their states in `data-model.md` beside it, what every request shares in `api.md`, all topics on `docs/spec/README.md`, versions in `docs/spec/development/repository.md`; the reasons and measurements in `docs/adr/`. If a rule stands in the way of a feature, stop and say so in the pull request; don't work around it.

## Where code goes

- A feature changes one module, `internal/modules/<name>`. If you need something from another, extend that module's contract in a commit of its own.
- One file per topic, with handler, rule and SQL together. No layers, no `utils`, no interface with one implementation.
- `internal/platform` knows no word of the business, and features don't change it: every module depends on it.
- `internal/app/app.go` changes only when a module is added.
- A reported number is computed in `periods/calc` and nowhere else; only the density of water comes from the contract of `metering`. That package is pure: days and values come in as parameters. A change to a rule raises `calc.Version`.
- No branch on a meter's model or serial number outside a device profile or a driver.

## Other modules

- Import only their `contract`, and only along the arrows in ADR-0001. A new arrow needs an ADR.
- Never name another module's table, not in a join and not in a foreign key. Its role in the database would refuse it anyway.
- Read-then-write takes a lock first, `tx.Lock(name, id)`; the names and their order are in `docs/spec/system/architecture.md`, "Locks".
- Call other modules before or between transactions, never inside `Store.Tx`. It is refused at run time: a waiting transaction holds a connection.
- A contract operation that changes something takes an id from its caller and may be repeated. One that serves lists takes many ids.
- In a contract, add; never rename, remove or change the meaning of a field. A new meaning is a new operation or an event `.v2`.
- Every event and what follows from it stands in the same document under "Events"; a new one gets its row in the same pull request.
- An event carries ids, dates and serial numbers, never readings, and names its organisation. The consumer asks for the values of now.
- `fault.Unavailable` goes back to the caller as it is: the event worker waits for the other process without counting an attempt.
- Reactions that must not overtake each other share one consumer: only within a consumer are an organisation's events handled one at a time.
- A consumer does slow work first, then writes its effect inside `Finish`, on a natural key with `on conflict do nothing`. The mark "done" doesn't cover other news that leads to the same fact.

## Data

- Every table with data of an organisation has `organisation_id uuid not null`. Its migration calls `platform.protect`, or `platform.append_only` for what must never change.
- Every query on such a table names `organisation_id` too, also when it looks for one id. Row security is the second hold, not an excuse.
- A unique key on such a table, other than the id, contains `organisation_id`. Otherwise the error tells one organisation what another has. A foreign key between two such tables contains it as well: PostgreSQL checks both past row security.
- An id from the client may be taken. Insert with `on conflict (id) do nothing`; if that made no row, change nothing and answer like a read. A collision on another key is a `conflict`, unless the spec calls it a repeat, like the same file twice.
- An organisation named in a request is checked with `accounts.organisation` before anything is stored under it.
- "Not yours" is answered exactly like "does not exist": `fault.NotFound`, same code.
- `Store.Unscoped` only for tables on the list in the table test. Background work acts for one organisation, `scope.System(organisation)`.
- Migrations: next number in your module, forward only, never edit a released one, and the version now running must still work on the result. Remove a column one release after its last use.
- Quantities, volumes and hours are `decimal.Decimal`, `numeric` or `jsonb`, never `float64`: sums would depend on the order. Round only where the specification says, in `docs/spec/numbers.md`, "Units and rounding".
- Nothing is deleted that another module may point to; archive it.

## Routes and errors

- Declare routes in the module with `web.JSON` or `web.File`, with a summary, the roles, and typed request and response. The roles narrow the scope; no handler compares them. Then `make gen`; never edit a generated file.
- Return a `fault` for what a user can act on, with a code `<module>.<case>` and its Russian text in the module's translation file. Return other errors as they are; they are logged and shown as "internal".
- Never put personal data, file contents or a session into a log line or an error text.

## Tests

- Tests are black-box, over HTTP, against PostgreSQL (`make db`), in `backend/tests/<module>/`. They run in parallel, each with its own database.
- Each new route is asked by a user of another organisation, and if it names roles, by somebody who has the role only elsewhere. Each new table shows up in the table test by itself.
- Expected numbers come from `tools/reference/expected/`.
