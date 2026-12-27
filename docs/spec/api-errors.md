# Error data

Summary: the second part of the API: what `data` holds for each error code, so that the Russian text can be filled in, and how a text with a condition is chosen.
Read this when: you return a `fault`, show an error, or change a text that has something in braces.

The shape of an error is in [api.md](api.md#conventions), the kinds and their status in [architecture.md](architecture.md#the-path-of-a-request), the texts in [screens-texts.md](screens-texts.md). All of this is my own choice.

## Rules

- **`data` has exactly the names that the text has in braces,** and what the page needs to lead on, such as an id. A code that is not in a table below has no `data`.
- A value is raw and typed as everywhere in the [API](api.md#conventions): a day `2026-10-22`, a number as a decimal string, a count as a JSON number. The interface formats it. `data` never holds a Russian sentence.
- **It tells nobody more than they may see.** What belongs to somebody else is left out, and the text has a form without it: only the payer and administrators get `paid` and `used`.
- A text with a **condition** is several texts in the translation file, one for each `variant`, which `data` names: `accounts.unit_limit` with `"variant": "numbers_payer"` shows the text `accounts.unit_limit.numbers_payer`. The interface never decides by itself which one fits.
- `request_id` comes with every error, beside `code`, and stands in the header `X-Request-Id` of every answer.
- A code that the interface doesn't know, from a newer version, is shown as `platform.internal` with the request's number.
- `make gen-check` fails when a text has a name in braces that the declaration of its code in Go lacks.

## platform

| Code | `data` |
| --- | --- |
| `platform.invalid` | `field`: the path of the field, such as `opening.heat` or `days[2].id`; `problem` (`missing`, `too_long`, `too_short`, `format`, `unknown`); `limit?`; `type?` for `format` (`number`, `day`, `month`, `email`, `id`). The first field that is wrong, in the order of the declaration |
| `platform.too_many` | `retry_after`: seconds, also as the header `Retry-After` |

## accounts

| Code | `data` | Variants |
| --- | --- | --- |
| `accounts.too_many_attempts` | `time`: the moment it opens again | |
| `accounts.last_administrator` | `organisation`, `organisation_id` | |
| `accounts.already_member` | `name` | |
| `accounts.invitation_other_email` | `email`, `own` | |
| `accounts.address_taken` | `building_id` | `active`, `archived` |
| `accounts.building_archived` | `building_id` | |
| `accounts.organisation_closed` | `date`, `remove_after` | |
| `accounts.unit_limit` | `paid?`, `used?`, `payer?`, `counts` | `numbers_payer`, `numbers_administrator`, `others` |
| `accounts.unit_locked` | `building_id`, `metering_point_id?` | |
| `accounts.subscription_lapsed`, `accounts.no_subscription` | `date` | |
| `accounts.no_price` | `support_email` | |
| `accounts.too_early` | `date`, `units` | |
| `accounts.payment_open` | `payment_id` | `page`: it can be gone on with; `processed`: the bank is at work |
| `accounts.quote_changed` | `quote`: the new one, as `POST /accounts/payment-quotes` answers | |
| `accounts.payment_provider` | `reason?` | `refused`, `unreachable` |
| `accounts.choice_over` | `date` | |
| `accounts.text_changed` | `document` (`consent`, `offer`) | |
| `accounts.not_open` | `support_email` | |
| `accounts.units` | | `number`, `keep`: more was ticked than paid |

## metering

| Code | `data` |
| --- | --- |
| `metering.serial_taken` | `address`, `point`, `metering_point_id`, `building_id` |
| `metering.name_taken` | `name` |
| `metering.opening_day`, `metering.last_day` | `from`, `to` |
| `metering.day_outside` | `day` |
| `metering.values` | `check`: the code of the check; `field`; and the names below |
| `metering.day_changed` | `reading_id`: the newest revision |

A check has the same names whether it refuses a typed day, stands at a day, or at a line of a file:

| Check | `data` |
| --- | --- |
| `hours_range` | `hours` |
| `negative`, `temperature_range` | `quantity`, `value` |
| `future_day`, `repeated_day` | `day` |
| `heat_mismatch` | `heat`, `computed` |
| `return_above_supply` | `return`, `supply` |
| `total_restarted` | `quantity`, `before`, `value` |
| `supply_above_return` | `percent`, rounded to one decimal |
| `heat_without_hours`, `colder_supply` | none |

## ingestion

| Code | `data` |
| --- | --- |
| `ingestion.profile_incomplete` | `quantities[]` |
| `ingestion.profile_field` | `field` |
| `ingestion.name_taken` | `model` |

The reasons of a waiting file are no errors of a request; what they hold is in [data-model-storage.md](data-model-storage.md#the-reason-of-a-waiting-file).

## periods

A [blocker](periods.md#closing) has `code`, `days[]`, `reason?`, `subject_id?` and `data?`, both in the list on the page and as the `data` of the error when closing is refused:

| Code | `subject_id` | `data` |
| --- | --- | --- |
| `periods.not_over` | | `last_day` |
| `periods.earlier_open`, `periods.earlier_correction`, `periods.earlier_choice` | the period before | `period`: `month`, `first_day`, `last_day` |
| `periods.causes`, `periods.choices`, `periods.unanswered_checks` | | `n`, the number of `days` |
| `periods.supplier_heat` | | its `reason` is `missing`, `failed`, `nothing_to_repeat` or `no_hours` |
| `journals.earlier_unsent`, `journals.earlier_returned` | the journal concerned | `period`, as above, with its `period_id` |

| Code | `data` | Variants |
| --- | --- | --- |
| `periods.changed` | `fingerprint?`: the one of now | |
| `periods.end` | `from`, `to`: the first and last day that would do, only for `range` | `range`; `none`: no day would do, or undoing breaks the limit; `meter`: the period ends with its meter; `closing_day`: a new closing day while an end is moved too far |
| `periods.split_day` | `from`, `to`, only for `range` | `range`; `none`: the period has one day |

## journals

| Code | `data` | Variants |
| --- | --- | --- |
| `journals.outdated` | `date`: the day on which the first correction was found | |
| `journals.mark` | `state` | |
| `journals.on_day` | `from` | |
| `journals.template_field` | `cell`, `name` | |
| `journals.template_workbook` | `what[]`, only for `contents`: some of `formulas`, `macros`, `links`, `sheets`, each with a word of its own in the texts | `contents`; `size`: above a [limit](operations-environments.md#files-from-outside); `unreadable`: no workbook |
