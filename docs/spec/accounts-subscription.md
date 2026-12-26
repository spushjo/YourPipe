# Subscription and payment

Summary: what a subscription counts, which organisations it covers, the trial, terms and their dates, adding and dropping units, payment by card and by invoice, reminders, and what stops when it lapses.
Read this when: you touch the tables `subscription`, `unit`, `price`, `payment` or `payment_card`, add a payment provider, or need to know whether an action is allowed after the paid date.

Part of the module `accounts`; people and roles are in [accounts.md](accounts.md). Sources: D-23, D-26 to D-28, D-36 to D-38. Where they are silent the choice is mine and says so.

## What is counted

- Each user has at most one subscription. It counts buildings or meters, has a paid number of units, a term of a month or a year, and a paid date.
- **A unit is an active building or an active metering point.** A "meter" on the price list is a metering point, so replacing or resetting the device needs no second unit.
- `accounts` keeps a row of `unit` for every active building and every active metering point, whichever the subscription counts. Only the counted kind is held against the paid number. So the number of the other kind is known when somebody chooses between the two prices, without asking another module.
- A unit is claimed before the building or point is stored and released when it is archived ([ADR-0007](../adr/0007-users-and-organisations.md#decision)). At the limit the answer is `accounts.unit_limit` with the paid number, and nothing else is stopped: files, closing and sending go on.
- What is counted (`counts`) is chosen when a term is bought by hand: the first payment, or one after the subscription had run out. Renewals and added units keep it.

## Which organisations a subscription covers

- An organisation joins the subscription of the user who creates it. One subscription covers any number of organisations; only units are limited.
- An administrator may put an organisation under their own subscription (D-36), also while the old one is paid. Their subscription needs room for its units: otherwise `accounts.unit_limit`, and they buy enough first. Somebody without a subscription gets a trial by this, if they never had one; it has room for one building. The former payer is told. Nothing is refunded.
- A payer may stop covering an organisation. So may somebody who removes their account, once their paid term has run out. The organisation then has no subscription: the 14 days of D-23 run from that day, and then it is lapsed. The administrators are told at once.
- A payer who is not a member of a covered organisation sees its name and the number of its units, and nothing else of it (D-01).

## The trial

D-26. It starts when a user creates their first organisation, not when they sign up: somebody who only accepts an invitation keeps theirs. The day it starts is day 1, day 30 is its last. It counts buildings, one unit. It is given once per user (`trial_used_at`). After it the 14 days run.

A user whose trial is used and who has not paid can't create an organisation: `accounts.subscription_lapsed`.

## Terms and dates

All dates of a subscription are days in the time zone of the first organisation it covered, stored with it as `time_zone`. The paid date is the last paid day.

| Payment | The term starts |
| --- | --- |
| during the trial, or in the 14 days after it | the day after the trial's last day |
| renewal, or by hand within 14 days after the paid date | the day after the old paid date |
| later | on the day of payment |

- A term of a month ends the day before the same day of the next month; a year likewise. If that day does not exist, the month's last day takes its place, and later terms return to the original one (`anchor_day`). A term from 31 January ends on 27 February, the next one runs from 28 February to 30 March.
- The paid number of units works from the moment of payment, even if the term starts later.
- A term may be bought by hand once the current one has 14 days or fewer left or doesn't renew; before that there is nothing to buy but units.

## Prices

A platform administrator sets four prices in roubles: building or meter, by month or by year. They count from the moment they are saved; older ones stay stored. While the needed price is missing, paying answers `accounts.no_price`. A price is above 0 and at most 1 000 000 ₽.

A subscription keeps the price of its term (`unit_price`), also for units added in it. A renewal takes the price that was valid when its reminder went out, so that the amount in the reminder is the amount charged.

## Adding units

The payer adds units at any time in a paid term. They are charged at once: price of the term × added units × days left ÷ days of the term, both counted with today, rounded to the kopeck. The units work once the payment is `paid`. In the trial there is nothing to add to; the payer buys a term. In the 14 days after the paid date the renewal comes first: `accounts.pay_term_first`.

<!-- BEGIN GENERATED: money -->
| Case, with made-up prices of 5 000 ₽ a year and 500 ₽ a month for a building | Charged |
| --- | --- |
| Ten buildings for a year from 1 January 2027 | 50 000.00 ₽ |
| An eleventh on 15 June 2027: 200 of 365 days are left, that day included | 2 739.73 ₽ |
| One more on 30 June 2027, the last day of a term of one month | 16.67 ₽ |
| Three more on the first day of that month | 1 500.00 ₽ |
<!-- END GENERATED -->

## Renewing for fewer units

D-37. Before the renewal the payer sets a smaller number (`next_units`, at least 1). If more units are in use, they name the ones to keep, in the organisations they are a member of.

1. On the first day of the new term the units that are not kept are locked. If fewer were named than fit, those added first fill the rest; if none were named, those added last are locked.
2. A locked building is read-only with all its points; where meters are counted, the metering point is. A change answers `accounts.unit_locked`; a file for it waits with the same code. Open corrections in it stay open.
3. For 14 days from that day the payer may swap kept and locked units. Then the choice stands until the next renewal.
4. Units unlock when more are bought, those added first before others, unless the payer names them. Archiving a kept unit makes room: the payer may unlock one in its place at any time, and nothing unlocks by itself. This follows from D-23, by which an archived unit stops counting at once.
5. The same happens when a term is bought by hand for fewer units than are in use.

A payer sees units of organisations they don't belong to only as a number, so they can't name them; there the order of adding decides. An administrator of such an organisation who wants to choose puts it under a subscription of their own.

## Payment

### By card

One part of `accounts` knows payments; a provider is a folder `accounts/pay/<name>` and a line in a list, like a driver (D-27). It offers four things and nothing else: start a payment and return the address of the provider's page; charge a stored card; ask what became of a payment; read a notification and check that it is genuine.

1. The payer chooses. The server computes the amount from its own data and stores a `payment` in the state `created`; the browser never sends an amount. It gets the provider's address and goes there. Card data never touches our server.
2. The provider notifies us. A genuine notification moves the payment to `paid` or `failed`. In one transaction the payment, the subscription's dates and units, and locked units change. A second notification finds the payment settled and changes nothing.
3. A payment still `created` after 15 minutes is asked about every 15 minutes. After 24 hours without a result it is `failed`. A later "paid" still counts and is logged as an error for us to look at.
4. When the payer returns before the notification, the page shows that the payment is being checked and follows its state.
5. The first payment asks the provider to remember the card and stores its token. Renewals and added units charge it without the provider's page; the payer sees the amount and confirms added units with one click. Without a stored card they go to the provider's page.
6. The payer may remove the card. Then nothing renews; the reminder asks to pay by hand. A payment on the provider's page stores the new card in its place.

Only the payer starts any of this (D-36). Others get `not_found`, because the subscription is not theirs to see beyond its number and date.

**T-Bank**, as its [documentation](https://developer.tbank.ru/eacq/api/init) and libraries describe it on 26 December 2026; the exact fields are taken from there when the provider is built:

- `Init` with `Recurrent=Y`, `OperationInitiatorType=1` and our user id as `CustomerKey` starts the first payment; amounts are in kopecks. The notification for `AUTHORIZED` brings the `RebillId`, which is the token. A repeated charge is a new `Init` and then [`Charge`](https://developer.tbank.ru/eacq/api/charge) with that `RebillId`.
- `CONFIRMED` means paid; `REJECTED`, `CANCELED` and an expired deadline mean failed; every other status changes nothing.
- A notification is genuine if its `Token`, a SHA-256 over its fields and the terminal's password, is right. It is answered with status 200 and the two letters `OK`; anything else makes the bank send it again.
- The receipt that law 54-FZ asks for is made by the bank from the `Receipt` in `Init`: the payer's email, one line ("Подписка, дома: 10, 1 год"), our tax system and VAT rate. The last two are settings of the installation; without them the program doesn't offer card payment.

### By invoice

A platform administrator finds the user by exact email and enters: what is counted, units, first and last day of the term, amount and the invoice's number. It is stored as a `payment` of the provider `invoice`, at once `paid`, and sets the subscription like a payment by hand. It does not renew. The payer and the administrators see it. An entry made by mistake is corrected by another one that names it; both stay.

### Refunds

The platform refunds nothing (D-28). If the law demands it, somebody does it at the bank and a platform administrator notes the sum and the reason at the payment. The note changes no date and no unit; if the subscription should end, they enter that as well: a paid date not earlier than today, with the reason.

## Reminders and retries

| When, counted from the paid date | What happens |
| --- | --- |
| 14 days before | if it doesn't renew: mail to the payer |
| 3 days before | mail to the payer. If it renews: with amount, day and the last digits of the card |
| on the paid date, at 10:00 | the card is charged for the next term |
| day 1 after | if nothing was paid: overdue; mail to the payer and the administrators, with the day it lapses |
| days 3, 7 and 14 after, at 10:00 | the card is charged again; each failure is mailed to the payer |
| day 15 after | lapsed; mail to the payer and the administrators |

The trial has reminders 7 days and 1 day before its last day instead, and no charge. A cancellation (`cancelled_at`) stops the renewal and changes nothing else; it can be taken back until the paid date. The hours are in the subscription's time zone.

## What a lapsed subscription stops

| | Trial, paid | Overdue, 14 days | Lapsed |
| --- | --- | --- | --- |
| Reading, downloading, the full download | yes | yes | yes, without an end |
| Uploading, entering, closing, sending, marking | yes | yes | no: `accounts.subscription_lapsed` |
| Adding a building or metering point | up to the limit | up to the limit | no |
| Paying; removing members; own name, password, email, account; access for support; archiving; closing the organisation (D-38) | yes | yes | yes |
| Inviting members, changing roles, restoring, contract data | yes | yes | no |

- A file that was uploaded before the end is read to its end. A correction that it causes is found, shown and stays open.
- Marking a journal as sent or accepted is not in D-38, so it waits until somebody has paid. What was delivered on paper is not affected.
- The first payment after a lapse makes everything work again at once. Periods for the time between exist, and the keeper fills them from the archive of the meters.
- `accounts.check_write` answers from the dates, not from a stored state, so nothing depends on a timer having run.
