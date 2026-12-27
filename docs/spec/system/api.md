# API

Summary: conventions of the HTTP interface, how requests are declared, what an error looks like, and the requests and errors that belong to no module.
Read this when: you add or call a request in any module, return or show an error, or generate the description and the types.

Each module's requests and errors are in its own `api.md`. Once a module is built, `backend/api/<module>.json` is exact about types. Choices without a source are mine.

## Conventions

- **Addresses** are `/api/v1/<module>/<things>`, in the plural and in lower case with hyphens. The module's name stays, even where it gives `/api/v1/periods/periods/{id}`: it is how the proxy finds the process ([The path of a request](architecture.md#the-path-of-a-request)), and leaving it out would need a list of all things in the `Caddyfile`. Nobody but the interface reads these addresses. Below, `/api/v1` is left out.
- **JSON** in both directions, fields in lower case with underscores. A field without a value is left out. Unknown fields in a request are refused as `platform.invalid`, so that a misspelt one is noticed.
- **Values.** Ids are UUIDs in small letters. Days are `2026-10-22`, months `2026-10`, moments RFC 3339 in UTC. Every decimal number is a string: `"2.88"`. Units are those of [Quantities](data.md#quantities) and never in the value.
- **Methods.** `GET` reads. `POST` makes something or does an action, `PATCH` changes the fields it is given, `PUT` replaces, `DELETE` ends. Answers are 200 with the new state of the thing, and 202 when the work is finished later: an uploaded file, a file read again, a journal, a full download.
- **Versions.** Interface and program are released together. Within `v1`, fields and requests are added and never renamed. An open page notices a new version by the header `X-Version`, the commit of the program in every answer: the interface has the commit it was built from, and both images of a release have the same. If they differ, it offers to reload; for the time in between, requests of the version before keep working (S-11).
- **Caching.** `Cache-Control: no-store` for everything under `/api/`, `GET /accounts/site` aside; files come as attachments with their name.
- **Errors:** `{"error": {"kind", "code", "message", "data"}}`. The interface shows the Russian text of the `code`; `message` is English and for the log; `data` holds what the text needs, for each code as in [Rules for error data](#rules-for-error-data). Kinds and their status are in [The path of a request](architecture.md#the-path-of-a-request). Every request can answer `platform.sign_in`, `platform.forbidden`, `platform.invalid`, `platform.too_many`, `platform.unavailable` and `platform.internal`; they are not repeated in the tables. Every request that changes something for an organisation can answer the four codes of `accounts.check_write` ([list](../modules/accounts/api.md#what-the-operations-decide)).

**A field that is missing, too long or not of its type** is always `platform.invalid`, in every module: `data` has the `field`, the `problem` (`missing`, `too_long`, `too_short`, `format`, `unknown`) and the `limit`. The interface puts the text beside the field. A module has a code of its own only where one of its rules is broken, such as a day outside the period.

### Ids of others

An id of another organisation is answered exactly like one that doesn't exist: `not_found`, with the code of the thing, such as `metering.point`. In a list it is simply not there. In a request that names an organisation, a foreign one gives `accounts.organisation`.

**A role that is missing.** Whoever has the role of a request in none of their organisations gets `platform.forbidden`, and so does everybody but a platform administrator on the requests marked PA. Whoever has it only in another organisation gets `not_found`, because a request sees only the organisations in which the user has its role ([ADR-0007](../../adr/0007-users-and-organisations.md#decision)).

### Repeating a request

Every request may be sent twice, because a connection breaks after the work was done:

- a `POST` that stores something carries an `id` made by the client (UUIDv7). The second one finds the row and answers with it as it is now;
- with a taken id that belongs to something else, the answer is `not_found`, and nothing changes ([ADR-0007](../../adr/0007-users-and-organisations.md#decision));
- `PUT`, `PATCH` and `DELETE` have the same result the second time. Something that is gone already answers like the first time;
- **a mailed link is the exception:** it works once, and the second request answers `accounts.link_expired`. The page then offers to sign in, because the first may have done its work.

### Long lists

Lists that can grow without end (imports, changes, notifications, uses) and the overview of a month take `limit` (50, at most 200) and `after`, and answer `{"items": […], "next": "…"}`; `next` is left out at the end, and `after` takes it as it came. They are ordered newest first by a pair of moment and id, so nothing is shown twice or missed when something is added meanwhile; the overview by due date, address and id. All other lists are complete.

### Following a task

Reading a file, making a journal, a full download and a payment are answered at once with a record that has a state. The interface asks for the record after 1, 2, 3 and then every 5 seconds while the page is open, and goes on when it is opened again. There are no websockets: these tasks take seconds.

## How requests are declared

A module declares its routes in Go with `web.JSON` or `web.File`: method, address, summary, roles, request type, answer type and its codes. `make gen` writes from this `backend/api/<module>.json` (OpenAPI 3.1), and from that the TypeScript types, the Zod schemas and the list of codes for each module in `frontend/src/shared/api/generated/<module>/`. A code without a Russian text, or a text without a code, fails `make gen-check`. Nothing is written by hand twice.

Who may, in the tables: **A** administrator, **K** journal keeper, **V** viewer; `AKV` includes support while access is open. **U** any signed-in user, **P** the payer, **PA** platform administrator, **–** nobody has to be signed in. A role holds in the organisation concerned.

A code without a module's name in a table belongs to the module of the table: `period` is `periods.period`.

## Requests

| Request | Who | Does | Codes |
| --- | --- | --- | --- |
| `POST /platform/browser-failures` | – | `kind` (`script`, `answer`, `chunk`), `place`: file and line in our bundle, `route`: the pattern of the address, `version`; noted in `failure` as `browser.<kind>` ([what the interface sends](../interface/frontend.md#when-the-interface-itself-fails)); always 200 | |

`platform/web` answers it itself. `/healthz` stands outside `/api/` ([Releasing a version](../operations/releasing.md#releasing-a-version)).

## Rules for error data

- **`data` has exactly the names that the text has in braces,** and what the page needs to lead on, such as an id. A code that is not in a table below has no `data`.
- A value is raw and typed as everywhere in the [API](#conventions): a day `2026-10-22`, a number as a decimal string, a count as a JSON number. The interface formats it. `data` never holds a Russian sentence.
- **It tells nobody more than they may see.** What belongs to somebody else is left out, and the text has a form without it: only the payer and administrators get `paid` and `used`.
- A text with a **condition** is several texts in the translation file, one for each `variant`, which `data` names: `accounts.unit_limit` with `"variant": "numbers_payer"` shows the text `accounts.unit_limit.numbers_payer`. The interface never decides by itself which one fits.
- `request_id` comes with every error, beside `code`, and stands in the header `X-Request-Id` of every answer.
- A code that the interface doesn't know, from a newer version, is shown as `platform.internal` with the request's number.
- `make gen-check` fails when a text has a name in braces that the declaration of its code in Go lacks.

### What an error holds

| Code | `data` |
| --- | --- |
| `platform.invalid` | `field`: the path of the field, such as `opening.heat` or `days[2].id`; `problem` (`missing`, `too_long`, `too_short`, `format`, `unknown`); `limit?`; `type?` for `format` (`number`, `day`, `month`, `email`, `id`). The first field that is wrong, in the order of the declaration |
| `platform.too_many` | `retry_after`: seconds, also as the header `Retry-After` |

### What an error says

| Code | Text |
| --- | --- |
| `platform.sign_in` | Вы вышли из системы. Войдите снова, введённое сохранится. |
| `platform.forbidden` | Это действие недоступно для вашей роли. |
| `platform.not_found` | Страница не найдена. |
| `platform.invalid`, `missing` | Заполните это поле. |
| `platform.invalid`, `too_long`; `too_short` | Не больше {limit} знаков; Не меньше {limit} знаков. |
| `platform.invalid`, `format` | Проверьте, что здесь введено. |
| `platform.browser` | Не получилось показать страницу. Обновите её. Если не поможет, напишите нам. |
| `platform.invalid`, `unknown` | Страница устарела. Обновите её. |
| `platform.too_many` | Слишком много запросов. Подождите минуту. |
| `platform.unavailable` | Эта часть системы сейчас недоступна. Остальное работает. Попробуйте через несколько минут. |
| `platform.internal` | Ошибка на нашей стороне. Мы её уже видим. Если срочно, напишите нам и назовите номер {request_id}. |

The fields of `format`: a number is "Введите число, например 2,88", a day "Введите дату, например 23.10.2026", an email "Проверьте адрес: в нём нет знака @ или домена".
