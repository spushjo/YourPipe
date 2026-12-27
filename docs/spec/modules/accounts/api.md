# accounts: requests, errors, operations

Summary: every request of `accounts`, what each error holds and says, and what the other modules may ask.
Read this when: you add or call a request of `accounts`, need an error code or its Russian text, or call `accounts` from another module.

Conventions are in [API](../../system/api.md), those of the operations in [Events and operations](../../system/events.md#how-to-read-the-tables).

## Requests

| Request | Who | Does | Codes |
| --- | --- | --- | --- |
| `GET /accounts/site` | – | name of the product, version, email of support, whether a card can be paid with, the length of the trial, whether [sign-up is open](users.md#before-the-site-is-open), `consent_version` and `offer_version` that [hold](users.md#versions-of-the-legal-texts), and the prices of now (`counts`, `length`, `amount`), those that are set; may be cached for 5 minutes | |
| `POST /accounts/sign-ups` | – | name, email, `consent_version`, `came_from` ([what it holds](../../public-site/pages.md#what-we-measure)); sends a letter; whether the address has an account makes no difference to the answer | `text_changed`, `not_open` |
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
| `GET /accounts/notifications`; `POST /accounts/notifications/reading` | U | own messages of all organisations and about the own subscription, [grouped](messages.md#what-people-are-told), and `unread`, the number of groups with a new one; the id of the newest one seen: it and all older ones are read | `notification` |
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

## Errors

`accounts.user`, `accounts.session`, `accounts.organisation`, `accounts.member`, `accounts.invitation`, `accounts.building`, `accounts.support_access`, `accounts.notification`, `accounts.export`, `accounts.payment`, `accounts.payer` (not found); `accounts.credentials`, `accounts.origin` (forbidden); `accounts.link_expired`, `accounts.last_administrator`, `accounts.already_member`, `accounts.invitation_other_email`, `accounts.address_taken`, `accounts.export_not_ready`, `accounts.text_changed`, `accounts.not_open`, `accounts.organisation_closed`, `accounts.building_archived` (conflict); `accounts.too_many_attempts`, `accounts.too_many_members` (limit); `accounts.password`, `accounts.name_differs`, `accounts.time_zone`, `accounts.support_days` (invalid). Those of paying are in [Errors of subscription and payment](#errors-of-subscription-and-payment).

### Errors of subscription and payment

`accounts.payment`, `accounts.payer` (not found); `accounts.unit_locked`, `accounts.subscription_lapsed`, `accounts.no_subscription`, `accounts.no_price`, `accounts.pay_term_first`, `accounts.too_early`, `accounts.payment_open`, `accounts.quote_changed`, `accounts.choice_over` (conflict); `accounts.unit_limit` (limit); `accounts.payment_provider` (unavailable), only when a payment [could not be started](payment.md#by-card); `accounts.units`, `accounts.amount`, `accounts.dates` (invalid).

### What an error holds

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

### What an error says

| Code | Text |
| --- | --- |
| `accounts.credentials` | Неверный адрес или пароль. |
| `accounts.too_many_attempts` | Слишком много попыток. Вход с этим адресом откроется в {time}. Или задайте новый пароль: «Забыли пароль?» |
| `accounts.password` | Нужен пароль от 10 знаков, не совпадающий с адресом почты. |
| `accounts.origin` | Запрос пришёл не с нашего сайта. Обновите страницу. |
| `accounts.link_expired` | Ссылка уже не действует. Запросите новую. |
| `accounts.name_differs` | Название введено не так, как в системе. |
| `accounts.time_zone` | Выберите часовой пояс из списка. |
| `accounts.last_administrator` | Вы единственный администратор «{organisation}». Сначала назначьте другого или закройте организацию. |
| `accounts.already_member` | {name} уже в этой организации. |
| `accounts.invitation_other_email` | Приглашение отправлено на {email}, а вы вошли как {own}. Выйдите и откройте ссылку снова. |
| `accounts.too_many_members` | В организации уже 200 участников, больше добавить нельзя. |
| `accounts.address_taken` | {active: Дом с таким адресом уже есть.}{archived: Дом с таким адресом уже есть, он в архиве. Его можно вернуть.} |
| `accounts.building_archived` | Дом в архиве. Верните его, чтобы вносить изменения. |
| `accounts.organisation_closed` | Организация закрыта {date}. Данные можно смотреть и скачивать до {remove_after}. |
| `accounts.support_days` | Доступ можно открыть на срок от 1 до 7 дней. |
| `accounts.export_not_ready` | Выгрузка ещё готовится. Мы напишем, когда её можно будет скачать. |
| `accounts.user`, `session`, `organisation`, `member`, `invitation`, `building`, `support_access`, `notification`, `export` | Этого здесь нет или у вас нет доступа. |
| `accounts.unit_limit` | {numbers_payer: Оплачено: {paid}, занято: {used}. Чтобы добавить ещё, увеличьте подписку.}{numbers_administrator: Оплачено: {paid}, занято: {used}. Подписку оплачивает {payer}.}{others: В подписке нет места. Напишите администратору.} |
| `accounts.unit_locked` | Сверх оплаченного числа, только просмотр. Плательщик может выбрать, что оставить, или докупить. |
| `accounts.subscription_lapsed` | Подписка закончилась {date}. Всё можно смотреть и скачивать. Чтобы работать дальше, нужно оплатить. |
| `accounts.no_subscription` | У организации нет подписки. До {date} можно работать, но не добавлять новое. Переведите её на свою подписку. |
| `accounts.no_price` | Цена ещё не назначена. Напишите нам: {support_email}. |
| `accounts.pay_term_first`; `accounts.too_early` | Сначала оплатите новый срок, потом можно добавить; Новый срок можно оплатить с {date}. Сейчас можно только добавить {units}. |
| `accounts.payment_open` | {page: Предыдущая оплата не завершена. Продолжите её или начните заново.}{processed: Банк ещё проводит предыдущую оплату. Как только он ответит, можно будет платить снова.} |
| `accounts.quote_changed` | Сумма изменилась. Проверьте её и подтвердите ещё раз. |
| `accounts.payment_provider` | {refused: Банк отклонил оплату: {reason}.}{unreachable: Банк сейчас не отвечает. Попробуйте через несколько минут.} Деньги не списаны. |
| `accounts.text_changed` | Текст документа обновился. Откройте его по ссылке и подтвердите ещё раз. |
| `accounts.not_open` | Регистрация ещё не открыта. Напишите нам: {support_email}. |
| `accounts.choice_over` | Выбор можно было менять до {date}. Следующий раз — при продлении. |
| `accounts.units` | {number: Укажите число от 1.}{keep: Отмечено больше, чем оплачено.} |
| `accounts.amount`, `accounts.dates` | Проверьте сумму; Проверьте даты: срок пересекается с оплаченным. |
| `accounts.payment`, `accounts.payer` | Такого платежа нет; Пользователя с таким адресом нет. |

## Operations for other modules

| Operation | Asked with | Answers | Faults | Called by |
| --- | --- | --- | --- | --- |
| `accounts.authenticate` | `token`, `method`, `path` | the scope: `user_id`, `platform_administrator`, `roles` (organisation and role), `support_access_id?`. Notes the use of the session at most once a minute. For a session tied to a support access it writes the [use](organisations.md#access-for-support), with the last id in the path as its object | `platform.sign_in` | `platform/web` |
| `accounts.organisation` | nothing else | `name`, `time_zone`, `closed_at?` | `accounts.organisation` | all |
| `accounts.buildings` | `building_ids?`, all of the organisation if left out | for each: `building_id`, `address`, `name?`, `archived_at?`, `locked`, `locked_point_ids` | | all |
| `accounts.check_write` | `building_id?`, `metering_point_id?` | nothing | the four of [the list](#what-the-operations-decide), `accounts.building` | all |
| `accounts.claim_unit` | `unit_id`, `kind`, `building_id` | `claimed`: false if it was claimed already | `accounts.unit_limit`, `accounts.no_subscription`, `accounts.building` | `metering` |
| `accounts.release_unit` | `unit_id` | nothing, also if it was released already | | `metering` |
| `accounts.names` | `user_ids` | for each: `user_id`, `name` | | all |
| `accounts.notify` | `kind`, `items[]` with `subject_id`, `day`, `building_id?`, `data`; `mail` (`now`, `next_morning`, `none`); `except_user_id?` | nothing | | `periods`, `journals` |
| `accounts.clear_notice` | `kind`, `subject_ids` | nothing | | `periods`, `journals` |
| `accounts.add_export_files` | `export_id`, `module`, `files[]` with `path` and `bytes`; `last`, `failed` | nothing. With `last` from all five it is `ready`, with `failed` from one it is `failed`, and later files are ignored | `accounts.export` | all |

- **When the mail goes:** `now` for `journals_due`, `readings_missing` and `journal_returned`; for `correction_found` `next_morning` if a journal of the period was sent, otherwise `none`.
- **`notify`** knows the roles that get a [kind](messages.md#what-people-are-told). It stores a row for each member with one of them and for each item, unless this organisation has a message with the same kind, subject and day already, whoever has it: so a keeper who joined yesterday isn't told of everything old. An older message with the same kind and subject and another day is cleared in the same step. `now` also stores one mail for each member that names all new items; `next_morning` leaves that to `accounts.daily`.
- **`clear_notice`** marks the messages about these subjects as cleared, for everybody. A mail that waits for the morning isn't sent then. A cleared message stays stored for 90 days, so that the same news doesn't come twice.
- **Sizes:** one call of `add_export_files` carries at most 20 MB. A table that would be larger is handed over in parts, `<name> 2.csv` and so on, each with its head.

### What the operations decide

**`accounts.check_write`** says whether something may be changed: nothing, or the first of these that holds: `accounts.organisation_closed`, `accounts.building_archived`, `accounts.unit_locked`, `accounts.subscription_lapsed`. It takes the organisation and, where the request is about one, the building **and** the metering point.

**`accounts.names`** gives names only of those who are or were members of an organisation in scope, or of support that used an access to it.

Every request in the four other modules that changes something calls `accounts.check_write` first. The exceptions are those of D-38 ([list](subscription.md#what-a-lapsed-subscription-stops)). Background work doesn't stop because a subscription lapsed meanwhile: what was accepted while it was allowed is finished. `ingestion` alone asks before it takes a file, because the unit of the meter may be locked while the organisation as a whole may work.

**`accounts.day_started.v1`** appears once a day for each organisation, at 9:00 in its time zone, and says whether it is closed ([ADR-0008](../../../adr/0008-work-at-a-set-time.md)). Reminders and new periods hang on it. For a closed organisation only `accounts` acts on it.
