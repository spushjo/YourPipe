# API

Summary: conventions of the HTTP interface and every request of the five modules: address, who may, what it takes and gives, and its error codes.
Read this when: you add or call a request, need an error code, follow a long task, or generate the description and the types.

Fields are named as in [data-model.md](data-model.md), rules are in the module's document. Once a module is built, `backend/api/<module>.json` is exact about types. Choices without a source are mine.

## Conventions

- **Addresses** are `/api/v1/<module>/<things>`, in the plural and in lower case with hyphens. The module's name stays, even where it gives `/api/v1/periods/periods/{id}`: it is how the proxy finds the process ([architecture.md](architecture.md#the-path-of-a-request)), and leaving it out would need a list of all things in the `Caddyfile`. Nobody but the interface reads these addresses. Below, `/api/v1` is left out.
- **JSON** in both directions, fields in lower case with underscores. A field without a value is left out. Unknown fields in a request are refused as `platform.invalid`, so that a misspelt one is noticed.
- **Values.** Ids are UUIDs in small letters. Days are `2026-10-22`, months `2026-10`, moments RFC 3339 in UTC. Every decimal number is a string: `"2.88"`. Units are those of [data-model.md](data-model.md#quantities) and never in the value.
- **Methods.** `GET` reads. `POST` makes something or does an action, `PATCH` changes the fields it is given, `PUT` replaces, `DELETE` ends. Answers are 200 with the new state of the thing, and 202 when the work is finished later: an uploaded file, a file read again, a journal, a full download.
- **Versions.** Interface and program are released together. Within `v1`, fields and requests are added and never renamed. An open page notices a new version by the header `X-Version`, the commit of the program in every answer: the interface has the commit it was built from, and both images of a release have the same. If they differ, it offers to reload; for the time in between, requests of the version before keep working (S-11).
- **Caching.** `Cache-Control: no-store` for everything under `/api/`, `GET /accounts/site` aside; files come as attachments with their name.
- **Errors:** `{"error": {"kind", "code", "message", "data"}}`. The interface shows the Russian text of the `code`; `message` is English and for the log; `data` holds what the text needs, for each code as in [api-errors.md](api-errors.md). Kinds and their status are in [architecture.md](architecture.md#the-path-of-a-request). Every request can answer `platform.sign_in`, `platform.forbidden`, `platform.invalid`, `platform.too_many`, `platform.unavailable` and `platform.internal`; they are not repeated below. Every request that changes something for an organisation can answer the four codes of `accounts.check_write` ([list](accounts.md#what-another-module-asks)).

**A field that is missing, too long or not of its type** is always `platform.invalid`, in every module: `data` has the `field`, the `problem` (`missing`, `too_long`, `too_short`, `format`, `unknown`) and the `limit`. The interface puts the text beside the field. A module has a code of its own only where one of its rules is broken, such as a day outside the period.

### Ids of others

An id of another organisation is answered exactly like one that doesn't exist: `not_found`, with the code of the thing, such as `metering.point`. In a list it is simply not there. In a request that names an organisation, a foreign one gives `accounts.organisation`.

**A role that is missing.** Whoever has the role of a request in none of their organisations gets `platform.forbidden`, and so does everybody but a platform administrator on the requests marked PA. Whoever has it only in another organisation gets `not_found`, because a request sees only the organisations in which the user has its role ([ADR-0007](../adr/0007-users-and-organisations.md#decision)).

### Repeating a request

Every request may be sent twice, because a connection breaks after the work was done:

- a `POST` that stores something carries an `id` made by the client (UUIDv7). The second one finds the row and answers with it as it is now;
- with a taken id that belongs to something else, the answer is `not_found`, and nothing changes ([ADR-0007](../adr/0007-users-and-organisations.md#decision));
- `PUT`, `PATCH` and `DELETE` have the same result the second time. Something that is gone already answers like the first time;
- **a mailed link is the exception:** it works once, and the second request answers `accounts.link_expired`. The page then offers to sign in, because the first may have done its work.

### Long lists

Lists that can grow without end (imports, changes, notifications, uses) and the overview of a month take `limit` (50, at most 200) and `after`, and answer `{"items": […], "next": "…"}`; `next` is left out at the end, and `after` takes it as it came. They are ordered newest first by a pair of moment and id, so nothing is shown twice or missed when something is added meanwhile; the overview by due date, address and id. All other lists are complete.

### Following a task

Reading a file, making a journal, a full download and a payment are answered at once with a record that has a state. The interface asks for the record after 1, 2, 3 and then every 5 seconds while the page is open, and goes on when it is opened again. There are no websockets: these tasks take seconds.

## How requests are declared

A module declares its routes in Go with `web.JSON` or `web.File`: method, address, summary, roles, request type, answer type and its codes. `make gen` writes from this `backend/api/<module>.json` (OpenAPI 3.1), and from that the TypeScript types, the Zod schemas and the list of codes for each module in `frontend/src/shared/api/generated/<module>/`. A code without a Russian text, or a text without a code, fails `make gen-check`. Nothing is written by hand twice.

Who may, in the tables: **A** administrator, **K** journal keeper, **V** viewer; `AKV` includes support while access is open. **U** any signed-in user, **P** the payer, **PA** platform administrator, **–** nobody has to be signed in. A role holds in the organisation concerned.

## platform

| Request | Who | Does | Codes |
| --- | --- | --- | --- |
| `POST /platform/browser-failures` | – | `kind` (`script`, `answer`, `chunk`), `place`: file and line in our bundle, `route`: the pattern of the address, `version`; noted in `failure` as `browser.<kind>` ([what the interface sends](frontend.md#when-the-interface-itself-fails)); always 200 | |

`platform/web` answers it itself. `/healthz` stands outside `/api/` ([operations.md](operations.md#releasing-a-version)).

## accounts

| Request | Who | Does | Codes |
| --- | --- | --- | --- |
| `GET /accounts/site` | – | name of the product, version, email of support, whether a card can be paid with, the length of the trial, whether [sign-up is open](accounts.md#before-the-site-is-open), `consent_version` and `offer_version` that [hold](accounts.md#versions-of-the-legal-texts), and the prices of now (`counts`, `length`, `amount`), those that are set; may be cached for 5 minutes | |
| `POST /accounts/sign-ups` | – | name, email, `consent_version`, `came_from` ([what it holds](public-site.md#what-we-measure)); sends a letter; whether the address has an account makes no difference to the answer | `text_changed`, `not_open` |
| `POST /accounts/link-views` | – | token of any mailed link; says what it is for, and for an invitation the organisation's name, the role and whether the address has an account | `link_expired` |
| `POST /accounts/sign-up-answers` | – | token, password; makes the account and signs in | `link_expired`, `password` |
| `POST /accounts/email-answers` | – | token; the new address counts from now on | `link_expired` |
| `POST /accounts/sessions` | – | email, password; sets the cookie, gives `me` | `credentials`, `too_many_attempts` |
| `GET /accounts/sessions`; `DELETE /accounts/sessions/{id}`; `DELETE /accounts/sessions/current` | U | own sessions; ends one; signs out | `session` |
| `POST /accounts/password-links` | – | email; sends a link; always 200 | |
| `POST /accounts/passwords` | – | token, password | `link_expired`, `password` |
| `GET /accounts/me` | U | name, email, platform administrator or not, organisations with role and state, the open visit of support | |
| `PATCH /accounts/me`; `PUT /accounts/me/password`; `POST /accounts/me/email`; `DELETE /accounts/me` | U | name; old and new password; new address, with password; removes the account, with password | `credentials`, `password`, `last_administrator` |
| `GET /accounts/organisations/{id}` | AKV | name, time zone, `closed_at` and `remove_after`; the state of its subscription (`trial`, `paid`, `overdue`, `lapsed`, `none`) and, once it is overdue or missing, the day it lapses; `writable`, or the code that forbids changes; for A also paid and used units, paid date and the payer's name | `organisation` |
| `POST /accounts/organisations` | U | id, name, time zone | `subscription_lapsed`, `time_zone` |
| `PATCH /accounts/organisations/{id}` | A | name, time zone | `time_zone` |
| `POST /accounts/organisations/{id}/closing` | A | its name, the user's password | `credentials`, `name_differs` |
| `GET /accounts/members?organisation_id=` | AKV | members, and for A open invitations | |
| `PATCH /accounts/members/{id}`; `DELETE /accounts/members/{id}` | A; for their own membership `DELETE` by AKV | role; removes | `member`, `last_administrator` |
| `PUT /accounts/members/{id}/work-mail` | AKV, own | on or off | `member` |
| `POST /accounts/invitations`; `POST /accounts/invitations/{id}/again`; `DELETE /accounts/invitations/{id}` | A | id, organisation, email, role; sends again; withdraws | `already_member`, `invitation`, `too_many_members` |
| `POST /accounts/invitation-answers` | – or U | token; for an address without an account also name, password and `consent_version`, which makes it and signs in; joins | `link_expired`, `text_changed`, `invitation_other_email`, `password`, `already_member`, `too_many_members`, `subscription_lapsed` |
| `GET /accounts/buildings?organisation_id=&archived=` | AKV | buildings, each with `locked` and `locked_points` | |
| `POST /accounts/buildings`; `PATCH /accounts/buildings/{id}` | A | id, organisation, address, name | `unit_limit`, `no_subscription`, `address_taken`, `building` |
| `POST /accounts/buildings/{id}/archiving`; `POST /accounts/buildings/{id}/restoring` | A | | `building`, `unit_limit`, `no_subscription` |
| `GET /accounts/support-accesses?organisation_id=`; `POST /accounts/support-accesses`; `DELETE /accounts/support-accesses/{id}` | A | open and past ones; id, organisation, days, note; ends | `support_access`, `support_days` |
| `GET /accounts/support-accesses/{id}/uses` | A | list of uses | `support_access` |
| `GET /accounts/open-support-accesses`; `POST /accounts/support-visits`; `DELETE /accounts/support-visits/current` | PA | what is open now; enters; leaves | `support_access` |
| `GET /accounts/notifications`; `POST /accounts/notifications/reading` | U | own messages of all organisations and about the own subscription, [grouped](accounts.md#what-people-are-told), and `unread`, the number of groups with a new one; the id of the newest one seen: it and all older ones are read | `notification` |
| `GET /accounts/exports?organisation_id=`; `POST /accounts/exports`; `GET /accounts/exports/{id}`; `GET /accounts/exports/{id}/file` | AKV, not support | own ones of the last 7 days; id, organisation, `with_addresses` (A only); state; the ZIP | `export`, `export_not_ready` |
| `GET /accounts/changes?organisation_id=&building_id=&subject_id=&user_id=` | AKV | record of changes | |

### Subscription and payment

| Request | Who | Does | Codes |
| --- | --- | --- | --- |
| `GET /accounts/subscription` | U | own subscription: terms, what holds today, used units of both kinds, state and dates, renewal, card, organisations, units with `kept` and `locked`; `null` without one | |
| `GET /accounts/prices` | U | the prices of now | |
| `GET /accounts/prices/history` | PA | all prices ever set, with moment and person | |
| `POST /accounts/payment-quotes` | P or U | reason (`term`, `more_units`), counts, units, length, and an organisation to take over; gives the amount, the days, which units would be locked, and whether a term bought ahead gets the added units too | `no_price`, `pay_term_first`, `too_early`, `units`, `organisation` |
| `POST /accounts/payments` | P or U | id and the fields of the quote, its amount, `renews`, `keep`, `offer_version`; gives the payment and, without a stored card, the provider's address | as above, `quote_changed`, `text_changed`, `payment_open`, `payment_provider` |
| `POST /accounts/payments/{id}/abandoning` | P | asks the provider, then gives up a payment on whose page nothing was charged yet; gives the payment as it is now | `payment`, `payment_open` |
| `GET /accounts/payments`; `GET /accounts/payments/{id}` | P | own payments; one with its state and, while it is `created`, the provider's address | `payment` |
| `POST /accounts/payments/{id}/checking`; `POST /accounts/payments/{id}/settling` | PA | has the provider asked now what became of it, and gives the payment as it is then; settles one that is still `created` by hand as `paid` or `failed`, with a reason | `payment` |
| `PUT /accounts/subscription/renewal` | P | renews or not, next units, next length; shows the price that will be charged | `units`, `no_price` |
| `PUT /accounts/subscription/kept-units` | P | the ids that stay active | `units`, `choice_over` |
| `DELETE /accounts/subscription/card` | P | | |
| `POST /accounts/subscription/organisations`; `DELETE /accounts/subscription/organisations/{id}` | A of it; P | puts it under the own subscription, or starts the trial with it; stops covering | `organisation`, `unit_limit`, `subscription_lapsed` |
| `POST /accounts/payment-notifications/{provider}` | – | from the provider, checked by its signature; answers as the provider asks | |
| `POST /accounts/prices` | PA | id, counts, length, amount | `amount` |
| `GET /accounts/payers?email=` | PA | name and id of the user with exactly this address, their subscription with its terms, and its payments | `payer` |
| `POST /accounts/invoices`; `POST /accounts/invoices/{payment_id}/withdrawing` | PA | id, user, counts, units, first and last day, amount, number; reason | `payer`, `payment`, `units`, `amount`, `dates` |
| `PUT /accounts/payments/{id}/refund-note` | PA | the sum refunded so far, which replaces an earlier one, reason, and the last paid day if the subscription ends | `payment`, `amount`, `dates` |

"P or U": whoever has no subscription yet makes their own by paying. `quote_changed` protects the payer: if price or days changed since the quote, nothing is charged.

## metering

| Request | Who | Does | Codes |
| --- | --- | --- | --- |
| `GET /metering/quantities` | U | the list | |
| `GET /metering/points?building_id=` or `?organisation_id=` | AKV | points with all their meters and gaps; a meter that began by a replacement has its `replacement_id` | |
| `POST /metering/points` | AK | ids of point and meter, building, name, resource (heat if left out), serial number, model, opening day and readings, source | `serial_taken`, `name_taken`, `too_many_points`, `opening_day`, `values`, `accounts.unit_limit`, `accounts.no_subscription`, `accounts.building` |
| `PATCH /metering/points/{id}`; `POST /metering/points/{id}/archiving`; `POST /metering/points/{id}/restoring` | AK | name | `point`, `name_taken`, `serial_taken`, `too_many_points`, `accounts.unit_limit`, `accounts.no_subscription` |
| `PATCH /metering/meters/{id}`; `POST /metering/meters/{id}/preview` | AK | serial number, model, opening readings, source; reason; how many days from files would go with a corrected number, and the first of them: every closed period from that day on is named in the dialog | `meter`, `serial_taken`, `values` |
| `GET /metering/points/{id}/days?from=&to=` | AKV | each day: the values that count, source, offer, checks; at most 100 days | `point` |
| `GET /metering/points/{id}/days/{day}` | AKV | all revisions of a day, newest first, with their origin; which counts and why; the open offer; checks with their answers | `point` |
| `GET /metering/readings/{id}` | AKV | one revision with its origin: import and line, or person, moment and reason. File name and uploader come with `GET /ingestion/imports/{id}` | `reading` |
| `POST /metering/readings` | AK | id, point, day, values, reason, `seen` | `point`, `point_archived`, `day_outside`, `day_in_future`, `values`, `day_changed` |
| `POST /metering/readings/{id}/taking-back` | AK | id, reason, `seen`; the typed value that counts goes | `reading`, `not_typed`, `day_changed` |
| `POST /metering/choices` | AK | id, the reading that is chosen, `seen` | `reading`, `no_offer`, `day_changed` |
| `POST /metering/check-answers` | AK | id, reading, check, note | `reading`, `no_check` |
| `GET /metering/changes?organisation_id=&building_id=&subject_id=&user_id=` | AKV | record of changes | |

`seen` is the id of the newest revision of the day that the user had before them, left out if there was none ([why](metering.md#which-value-counts)).

## ingestion

| Request | Who | Does | Codes |
| --- | --- | --- | --- |
| `POST /ingestion/imports` | AK | a form with id, organisation and one file; 202 | `empty`, `too_large`, `too_many_files`, `accounts.organisation` |
| `GET /ingestion/imports?organisation_id=&state=&building_id=` | AKV | imports, newest first, and `waiting`: how many of the organisation wait | |
| `GET /ingestion/imports/{id}`; `GET /ingestion/imports/{id}/rows`; `GET /ingestion/imports/{id}/file` | AKV | state, reason, result with refused lines, name and version of the profile, name of the file, who uploaded it and when; its first 20 rows as a table, none if it can't be opened; the file as it came | `import` |
| `POST /ingestion/imports/{id}/retry` | AK | has it read again; with a pattern of dates if a keeper chose one; 202 | `import`, `date_pattern` |
| `POST /ingestion/imports/{id}/dropping` | AK | | `import`, `not_waiting` |
| `GET /ingestion/models` | U | names of models that a published profile reads, with the Russian texts of their status codes | |
| `GET /ingestion/changes?organisation_id=&building_id=&subject_id=&user_id=` | AKV | record of changes | |
| `GET /ingestion/device-models`; `POST /ingestion/device-models`; `PATCH /ingestion/device-models/{id}` | PA | all models; name, other names, resource | `model`, `name_taken` |
| `GET /ingestion/device-profiles`; `GET /ingestion/device-profiles/{id}`; `POST /ingestion/device-profiles`; `PUT /ingestion/device-profiles/{id}` | PA | versions with their use; a draft for a model and a name, from the last version if there is one; its definition | `profile`, `model`, `profile_field`, `profile_incomplete`, `published` |
| `POST /ingestion/device-profiles/{id}/samples`; `GET /ingestion/samples/{id}/rows`; `DELETE /ingestion/samples/{id}` | PA | a file; its first 50 rows as the reader gives them | `profile`, `sample`, `empty`, `too_large` |
| `POST /ingestion/device-profiles/{id}/trials` | PA | sample; gives what an import would | `profile`, `sample` |
| `POST /ingestion/device-profiles/{id}/publishing`; `POST /ingestion/device-profiles/{id}/withdrawing` | PA | | `profile`, `not_tried`, `profile_incomplete` |

## periods

| Request | Who | Does | Codes |
| --- | --- | --- | --- |
| `GET /periods/periods?point_id=` | AKV | periods and gaps of a point, newest first, each with state and month | `metering.point` |
| `GET /periods/periods/{id}` | AKV | days, state, blockers, `supplier_heat` if one was entered, what differs since closing; `content` as a [statement](data-model.md#the-statement): a draft with its `fingerprint` while open, the newest statement once closed, and, with open corrections, also the draft of the next one with its `fingerprint` and `later_periods`: the closed periods after it that will then need a further journal | `period` |
| `GET /periods/corrections?organisation_id=` | AKV | every closed period of the organisation that has open corrections: its id, point, first and last day, month, and `days[]`, those that differ; for the [list of files](screens.md#files) | |
| `GET /periods/statements/{id}` | AKV | a statement as it was frozen | `statement` |
| `PUT /periods/periods/{id}/end`; `DELETE /periods/periods/{id}/end` | AK | last day, reason; back to the closing date | `period`, `closed`, `end` |
| `POST /periods/periods/{id}/split`; `DELETE /periods/periods/{id}/split` | AK | id of the second part, its first day, reason; joins it with the part before | `period`, `closed`, `split_day`, `end` |
| `POST /periods/causes`; `POST /periods/causes/preview` | AK | point, cause, note, and for each day an id; for the days and a cause: correction and heat of each period concerned as they would be | `metering.point`, `cause_not_needed` |
| `POST /periods/supplier-heats`; `DELETE /periods/supplier-heats/{id}` | AK | id, period, heat, document; takes it back | `period`, `not_over`, `supplier_heat_not_needed` |
| `GET /periods/closing-days?organisation_id=` | AKV | the closing day of each building | |
| `GET /periods/closing-days/{building_id}`; `PUT /periods/closing-days/{building_id}`; `POST /periods/closing-days/{building_id}/preview` | AKV; A | day; what the next periods would be, and whether moves and splits are lost | `accounts.building`, `closing_day`, `end` |
| `POST /periods/meter-replacements`; `POST /periods/meter-replacements/preview` | AK | ids, point, kind, last day, opening day and readings, source, serial number and model, reason; what would follow | `metering.point`, `closed_after`, `metering.last_day`, `metering.opening_day`, `metering.values`, `metering.serial_taken` |
| `POST /periods/meter-replacements/{id}/taking-back`; `POST /periods/meter-replacements/{id}/taking-back/preview` | AK | reason; the moves and splits that would be lost, and the number of typed days that would not count any more | `metering.meter`, `closed_after` |
| `PUT /periods/meters/{id}/opening-day` | AK | day, reason | `metering.meter`, `closed`, `metering.opening_day` |
| `POST /periods/activity` | AK | organisation, the period if the page is about one, and the browser's random number of today; for the [measure of working time](operations.md#measures-of-success) | |
| `GET /periods/changes?organisation_id=&building_id=&subject_id=&user_id=` | AKV | record of changes | |

A blocker is `{"code", "days", "reason", "subject_id", "data"}` ([contents](api-errors.md#periods)): the days it concerns, for `supplier_heat` [its reason](periods.md#when-a-person-must-enter-the-suppliers-heat), and the period, journal or import that has to be opened to settle it.

## journals

| Request | Who | Does | Codes |
| --- | --- | --- | --- |
| `GET /journals/overview?organisation_id=&month=&group=&search=&supplier_id=` | AKV | the round of a month ([rule](screens.md#the-month)): the number in each group; and of the group its periods with building, point, meter, days, state, blockers, `fingerprint`, heat, whether it has open corrections or an open offer, numbers of missing, estimated, typed and suspicious days, due date and the newest journal with its state. The numbers follow supplier and search, which looks into address, name and serial number. Without `month` it takes [the one to start with](screens.md#the-month) and says which; `first_month` is the earliest that has a period. Without `group` it takes the first one that has a period, and says which | |
| `GET /journals/periods/{period_id}` | AKV | what `journals` adds to the page of a period: its own blockers, contract data that is missing, supplier and due date, all journals of the period, and whether the next one takes the place of the newest or stands beside it | `periods.period` |
| `GET /journals/journals?building_id=` or `?period_id=` | AKV | journals with their marks | |
| `POST /journals/journals` | AK | id, period, `fingerprint`, which may be left out for a closed period without open corrections; closes the period and makes its journal, or [makes it again](journals.md#making-a-journal-again); 202 | `periods.period`, the blockers of `periods` and `journals`, `periods.changed`, `periods.nothing_to_correct`, `being_made`, `nothing_new` |
| `GET /journals/journals/{id}`; `GET /journals/journals/{id}/files/{format}` | AKV | state, marks, contract data, for a corrected journal [what changed](journals.md#what-changed) since the last one that was sent; the file | `journal`, `not_ready` |
| `POST /journals/journals/{id}/marks` | AK | id, state (`sent`, `accepted`, `returned`), day, reason for `returned` | `journal`, `not_ready`, `outdated`, `mark`, `on_day` |
| `POST /journals/journals/{id}/marks/taking-back` | AK | id, reason | `journal`, `mark` |
| `GET /journals/suppliers?organisation_id=`; `POST /journals/suppliers`; `PATCH /journals/suppliers/{id}`; `POST /journals/suppliers/{id}/archiving` | AKV; AK | id, organisation, name, template | `supplier`, `template` |
| `GET /journals/building-suppliers?organisation_id=` | AKV | for each building supplier, due day, and which needed contract data are missing | |
| `GET /journals/requisites?building_id=`; `PUT /journals/requisites` | AKV; AK | supplier, due day, and the fields of the template with their values for the building and each point, each point with `to_check` after a new meter | `accounts.building`, `supplier`, `field` |
| `GET /journals/old-journals?building_id=`; `POST /journals/old-journals`; `GET /journals/old-journals/{id}/file`; `POST /journals/old-journals/{id}/hiding` | AKV; AK | a form with id, building, note and file; the file; reason | `old_journal`, `too_large`, `old_journals_full` |
| `GET /journals/templates` | U | published templates: name and id | |
| `GET /journals/journal-templates`; `GET /journals/journal-templates/{id}`; `POST /journals/journal-templates`; `PUT /journals/journal-templates/{id}` | PA | versions; a draft, as a form with the definition as JSON and the workbook as a file, which may be left out when only the definition changes | `template`, `template_field`, `template_workbook`, `template_published` |
| `POST /journals/journal-templates/{id}/trials`; `GET /journals/journal-templates/{id}/trials/{number}/{format}` | PA | makes both files of the [three made-up journals](journals.md#making-a-new-template) and waits for them; gives one, `number` from 1 to 3 | `template` |
| `POST /journals/journal-templates/{id}/publishing`; `POST /journals/journal-templates/{id}/withdrawing` | PA | | `template`, `not_tried` |
| `GET /journals/changes?organisation_id=&building_id=&subject_id=&user_id=` | AKV | record of changes | |

A code without a module's name in a table belongs to the module of the table: `period` is `periods.period`.
