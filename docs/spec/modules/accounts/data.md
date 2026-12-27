# accounts: tables

Summary: every table of `accounts` with its fields.
Read this when: you write a migration or a query in `accounts`.

How to read the table is in [Data](../../system/data.md#how-to-read-the-tables), unique keys and indexes are in [Storage](../../system/storage.md).

## Tables

| Entity | Kind | Fields |
| --- | --- | --- |
| `user_account` | open: read before anybody is known | `email text?`, in lower case, unique; `name text?`; `password_hash text?`; `platform_administrator boolean`; `trial_used_at timestamptz?`; `removed_at timestamptz?`. Email and password are null once the account is removed, the name once no organisation has the person in its records any more |
| `session` | open: read before anybody is known | `token_hash bytea`; `user_id`; `last_used_at`; `ended_at timestamptz?`; `support_access_id uuid?`, set while a platform administrator looks into an organisation |
| `user_link` | open: used before sign-in | a link sent by mail: `token_hash`; `purpose` (`sign_up`, `change_email`, `reset_password`, `invitation`); `user_id?`, null for `sign_up` and `invitation`; `organisation_id?`, `invitation_id?`, only for `invitation`: whoever opens the link has no scope yet, and this row says which organisation to look into; `email`; `name text?`, only for `sign_up`; `consent_version date?`, `came_from text?`, also only for `sign_up`; `expires_at`; `used_at?`; `replaced_at?` |
| `sign_in_failure` | open: written before anybody is known | `address_hash bytea`: HMAC-SHA-256 of the typed address in lower case, with `CALL_SECRET` as the key; `first_at timestamptz`; `number integer` ([rule](users.md#signing-up-email-and-password)) |
| `accepted_document` | open: belongs to a user; fixed | what a person agreed to: `user_id`; `document` (`consent`, `offer`); `version date`: that of the text they saw; `at timestamptz` ([rule](users.md#consent-and-offer)) |
| `organisation` | organisation; its own id is `organisation_id` | `name text`; `time_zone text`, an IANA name; `closed_at timestamptz?`; `remove_after date?` |
| `organisation_state` | open: timers and payments have no organisation ([ADR-0008](../../../adr/0008-work-at-a-set-time.md)); ids and dates only | `organisation_id`; `time_zone`, kept in step with the organisation; `subscription_id?`; `uncovered_since date?`, set while no subscription covers it; `closed boolean`; `last_day_started date?` |
| `membership` | organisation, and each user reads their own rows | `user_id`; `role` (`administrator`, `journal_keeper`, `viewer`); `support_access_id uuid?`; `ends_at timestamptz?`, only for support; `work_mail boolean`; `ended_at timestamptz?`; `ended_by?` |
| `invitation` | organisation | `email`; `role`; `expires_at`; `accepted_at?`; `withdrawn_at?` |
| `building` | organisation | `address text`; `name text?`, what the staff call it; `archived_at?` |
| `subscription` | open: covers several organisations, holds none of their data | `user_id`, unique: the payer; `time_zone text`; `used_buildings integer`, `used_meters integer`: the units neither released nor locked, changed only under this row's lock; `renews boolean`; `next_units integer?`; `next_length?` (`month`, `year`); `next_price numeric(12,2)?`; `anchor_day smallint?`; `cancelled_at?`; `choice_until date?` |
| `term` | open, as `subscription` | what was paid for: `subscription_id`; `payment_id?`, null for the trial; `counts` (`building`, `meter`); `units integer`; `length` (`trial`, `month`, `year`, `other`); `works_from date`, `first_day date`, `last_day date`; `unit_price numeric(12,2)?`; `withdrawn_at?` |
| `unit` | open: counted across organisations; ids and dates only | `unit_id`: the id of the building or metering point it stands for; `kind` (`building`, `meter`); `organisation_id`; `building_id`; `claimed_at`; `released_at?`; `released_with_building boolean`; `locked_at?`; `kept boolean`, named by the payer |
| `price` | open: the same for everybody; fixed | `counts`; `length` (`month`, `year`); `amount numeric(12,2)` in roubles; `valid_from timestamptz` |
| `payment` | open: belongs to a user, like the subscription | `subscription_id`; `provider` (`tbank`, `invoice`); `reason` (`term`, `renewal`, `more_units`); `amount numeric(12,2)`; `counts`; `units integer`; `length`; `unit_price`; `first_day date`, `last_day date`; `keep uuid[]`; `takes_over uuid?`, an organisation to be put under the subscription; `state`; `provider_payment_id text?`; `provider_url text?`: the page to pay on, while it is `created`; `error_code text?`; `paid_at?`; `receipt_url text?`; `refunded numeric(12,2)`, noted by hand; `invoice_number text?`; `note text?`; `offer_version date?`: the offer that the payer accepted with it, for a renewal that of the payment before, null for an invoice |
| `payment_card` | open, as `payment` | `subscription_id`, unique; `provider`; `token text`, the provider's name for the card; `masked text`, such as `*1234`; `expires text` |
| `support_access` | open: read by a platform administrator before they are let in | `organisation_id`; `organisation_name text`; `opened_by`; `ends_at`; `ended_at?`; `ended_by?`; `note text` |
| `support_use` | organisation, fixed | `support_access_id`; `user_id`; `at`; `method`; `path`; `object_id uuid?` |
| `notification` | organisation, and each user reads their own rows | `user_id`; `kind text`; `subject_id uuid`; `day date`; `building_id?`; `data jsonb`; `mail_next_morning boolean`; `read_at?`; `cleared_at?`: its cause is gone, and it is shown no more |
| `payer_notification` | open: belongs to a user, like the subscription | a message about their own subscription, which no organisation has to do with: `user_id`; `kind text`; `subject_id uuid`; `day date`; `data jsonb`; `read_at?`; `cleared_at?` |
| `mail` | open: addressed to a person, often before they belong anywhere | `address`; `organisation_id?`, for a mail about work; `kind text`; `data jsonb`, never a reading or a file; `key text`, unique; `state`; `attempts integer`; `next_attempt_at`; `sent_at?` |
| `export`, `export_file` | organisation | [the full download](full-download.md#how-it-is-made) |
| `accounts_measure` | open: counts, no content | `day date`; `name text`; `value integer` ([names](../../operations/monitoring.md#measures-of-success)) |
| `accounts_change` | organisation, fixed | see [Record of changes](record-of-changes.md#fields) |

A user has at most one subscription, and it covers every organisation whose row in `organisation_state` names it ([rules](subscription.md#which-organisations-a-subscription-covers)). Whether it is on trial, paid, overdue or lapsed follows from its terms.
