# Subscription and payment

Summary: what a subscription counts, which organisations it covers, the trial, terms and their dates, adding and dropping units, payment by card and by invoice, reminders, and what stops when it lapses.
Read this when: you touch the tables `subscription`, `term`, `unit`, `price`, `payment` or `payment_card`, add a payment provider, or need to know whether an action is allowed after the paid date.

Part of the module `accounts`; people and roles are in [accounts.md](accounts.md). Sources: D-23, D-26 to D-28, D-36 to D-38. Where they are silent the choice is mine and says so.

## What is counted

- Each user has at most one subscription. It counts buildings or meters and has a paid number of units. What was paid for is a row of `term`; the **paid date** is the last day of the last term.
- **A unit is an active building or an active metering point.** A "meter" on the price list is a metering point, so replacing or resetting the device needs no second unit.
- `accounts` keeps a row of `unit` for every active building and every active metering point, whichever the subscription counts. Only the counted kind is held against the paid number. So the number of the other kind is known when somebody chooses between the two prices, without asking another module.
- A unit is claimed before the building or point is stored and released when it is archived ([ADR-0007](../adr/0007-users-and-organisations.md#decision)). Both lock the row of the subscription and change its counter. At the limit the answer is `accounts.unit_limit` with the paid number, and nothing else is stopped: files, closing and sending go on.
- A locked unit is not held against the number: it is read-only until there is room for it.
- What is counted (`counts`) is chosen when a term is bought by hand. Renewals and added units keep it.

## Which organisations a subscription covers

- An organisation joins the subscription of the user who creates it. One subscription covers any number of organisations; only units are limited.
- **Taking over** (D-36): an administrator puts an organisation under their own subscription, also while the old one is paid. The former payer is told. Nothing is refunded.
  - Their subscription needs room for all its units, the locked ones too, which are unlocked by it: otherwise `accounts.unit_limit`, and they buy enough first.
  - Somebody who has no subscription and never had a trial starts one by this, if the organisation has at most one building. Otherwise they pay for a term and name the organisation in the same request; it moves when the payment is `paid`.
- **Giving up:** a payer may stop covering an organisation. The administrators are told at once.
- **An organisation without a subscription** (`uncovered_since`) works for 14 days, the time of D-23, but nothing can be added: `accounts.no_subscription`. Then it is lapsed.
- A payer who is not a member of a covered organisation sees its name and the number of its units, and nothing else of it (D-01). `accounts` reads the name for them in the scope of that organisation, one after another, as background work does.

## The trial

D-26. It is a term of 30 days, counts buildings, and has one unit. It starts when a user creates their first organisation or takes one over, not when they sign up: somebody who only accepts an invitation keeps theirs. It is given once per user (`trial_used_at`). After it the 14 days run.

## Terms and dates

All dates of a subscription are days in one time zone, stored with it as `time_zone`: that of the first organisation it covered, and Europe/Moscow until there is one, for a term entered from an invoice.

| Bought | The term starts | Its units work |
| --- | --- | --- |
| during the trial, or in the 14 days after it | the day after the trial's last day | at once (D-26) |
| in the 14 days after a paid date | the day after that date | at once |
| ahead, in a term that is still paid | the day after its last day | from that day on |
| later | on the day of payment | at once |

- "At once" means from the moment the payment is `paid`. A term bought ahead waits for its first day; otherwise a hundred units bought for next month would work for free in this one.
- A term of a month ends the day before the same day of the next month; a year likewise. If that day does not exist, the month's last day takes its place, and later terms return to the original one (`anchor_day`). A term from 31 January ends on 27 February, the next one runs from 28 February to 30 March.
- A term may be bought ahead once 14 days or fewer are left or the current one doesn't renew, and only one. Before that there is nothing to buy but units: `accounts.too_early`.
- The number that holds today is that of the newest term whose units work already.

## Prices

A platform administrator sets four prices in roubles: building or meter, by month or by year. They count from the moment they are saved; older ones stay stored. While the needed price is missing, paying answers `accounts.no_price`. A price is above 0 and at most 1 000 000 ₽.

A term keeps its price (`unit_price`), also for units added in it. A term bought by hand has the price of the moment the payer was shown the amount. A renewal has the price of the moment its reminder went out, or, if the renewal was switched on later than that, the one that was shown then (`next_price`). So the amount somebody was told is the amount charged.

## Adding units

The payer adds units at any time in a paid term. They are charged at once: price of the term × added units × days left ÷ days of the term, both counted with today, rounded to the kopeck. If a term has been bought ahead that counts the same, its added units are charged in the same payment, in full. If it counts the other kind, only the current term gets them, and the page says that the next one stays as it is. The units work once the payment is `paid`. In the trial and in the 14 days after the paid date there is no term to add to, and the payer buys one first: `accounts.pay_term_first`.

<!-- BEGIN GENERATED: money -->
| Case, with made-up prices of 5 000 ₽ a year and 500 ₽ a month for a building | Charged |
| --- | --- |
| Ten buildings for a year from 1 January 2027 | 50 000.00 ₽ |
| An eleventh on 15 June 2027: 200 of 365 days are left, that day included | 2 739.73 ₽ |
| One more on 30 June 2027, the last day of a term of one month | 16.67 ₽ |
| Three more on the first day of that month | 1 500.00 ₽ |
<!-- END GENERATED -->

A term entered from an invoice has the price that follows from it, its amount divided by its units.

## Renewing for fewer units

D-37. Before the renewal the payer sets a smaller number (`next_units`, at least 1). If more units are in use, they name the ones to keep, in the organisations they are a member of.

1. On the first day of the new term the timer `accounts.payments` locks the units that are not kept. If fewer were named than fit, those added first fill the rest; if none were named, those added last are locked.
2. A locked building is read-only with all its points; where meters are counted, the metering point is. A change answers `accounts.unit_locked`; a file for it waits with the same code. Open corrections in it stay open.
3. For 14 days from that day (`choice_until`) the payer may swap kept and locked units. Then the choice stands until the next term: `accounts.choice_over`.
4. Units unlock when more are bought, those added first before others, unless the payer names them. Archiving a kept unit makes room for a new one or for a locked one, which the payer may unlock at any time; nothing unlocks by itself. This follows from D-23, by which an archived unit stops counting at once.
5. The same happens when a term is bought by hand for fewer units than are in use.
6. **When a term begins that counts the other kind,** all locks of the kind that is no longer counted are lifted. The new kind is locked by the rules above if there is more of it than was paid for.
7. Whenever units of an organisation are locked or unlocked, `accounts.units_changed.v1` says so.

A payer sees units of organisations they don't belong to only as a number, so they can't name them; there the order of adding decides. An administrator of such an organisation who wants to choose puts it under a subscription of their own.

## Payment

### By card

One part of `accounts` knows payments; a provider is a folder `accounts/pay/<name>` and a line in a list, like a driver (D-27). It offers five things and nothing else: start a payment and return the address of the provider's page; charge a stored card; forget a stored card; ask what became of a payment; read a notification and check that it is genuine.

1. The payer chooses. The server computes the amount from its own data and stores a `payment` in the state `created`; the amount that the browser sends back is only compared with it (`accounts.quote_changed`). It gets the provider's address and goes there. Card data never touches our server.
2. The provider notifies us. A genuine notification moves the payment to `paid` or `failed`. In one transaction the payment, the terms, the organisation that is taken over and locked units change. A second notification finds the payment settled and changes nothing.
3. **A payment ends only by a final answer.** `paid` and `failed` are what the provider says is final; "still being processed", an error and silence are neither, and the payment stays `created`. One case is different: if the provider refuses to start the payment, or gives no answer to the start, then there is no page and nothing was charged. The payment is `failed` at once, the answer is `accounts.payment_provider`, and the payer can try again. The timer does so every hour until the day is over, before it counts a renewal as failed. As soon as a charge was sent, silence no longer means that. We ask every 15 minutes, from the 15th minute on, and after 24 hours every 3 hours. After those 24 hours [somebody of us is told](operations.md#what-wakes-a-person-up). They look at the bank, and a platform administrator settles the payment by hand as `paid` or `failed`, with a reason; that has the same effect as the provider's answer.
4. **One payment at a time.** While one is `created`, no other charge of any kind is made for this subscription: no term, no added units, no renewal by the timer. So nobody is charged twice because an answer was late. A request answers `accounts.payment_open`, and the page offers to go on with the open one (`provider_url`), or to start again if its page at the provider was opened and nothing was charged there. Starting again asks the provider first. If the old one turns out to be paid, that is the answer. If it is being processed, or the provider can't be reached, the code is the same; otherwise the old one is `abandoned`. A renewal that had to wait is tried on the next of its [days](#reminders-and-retries).
5. **A "paid" that comes late,** for a payment that was `failed` or `abandoned`, still buys what it was for. If its days are covered by then, its term starts after the last one, and it is logged as an error for us to look at. Money never disappears.
6. When the payer returns before the notification, the page shows that the payment is being checked and follows its state.
7. The first payment asks the provider to remember the card and stores its token. Added units charge it without the provider's page; the payer sees the amount and confirms with one click. Without a stored card they go to the provider's page. With each payment the payer accepts the [offer](accounts.md#consent-and-offer) shown beside the button.
8. **Renewal** is a box beside the amount, "Продлевать автоматически", ticked at first (D-28). It can be changed at any time until the charge, together with the next number of units and the next length. Switching it off is the cancellation of D-23 (`cancelled_at`): it changes nothing else.
9. The payer may remove the card. Then nothing renews; the reminder asks to pay by hand. A payment on the provider's page stores the new card in its place.

Only the payer starts any of this (D-36). Others get `not_found`; what they see of the subscription stands under [Roles](accounts.md#roles). `accounts.unit_limit` names the paid and the used number of the whole subscription, and only to the payer and to administrators.

**T-Bank**, as its [documentation](https://developer.tbank.ru/eacq/api/init) and libraries describe it on 26 December 2026; the exact fields are taken from there when the provider is built:

- `Init` with `Recurrent=Y`, `OperationInitiatorType=1` and our user id as `CustomerKey` starts the first payment; amounts are in kopecks. The notification for `AUTHORIZED` brings the `RebillId`, which is the token. A repeated charge is a new `Init` and then [`Charge`](https://developer.tbank.ru/eacq/api/charge) with that `RebillId`.
- `CONFIRMED` means paid; `REJECTED`, `CANCELED` and `DEADLINE_EXPIRED` mean failed; `NEW` and `FORM_SHOWED` mean that nothing was charged yet; every other status is no final answer. The provider's page lives for 24 hours, so one that nobody pays on ends by itself.
- A notification is genuine if its `Token`, a SHA-256 over its fields and the terminal's password, is right. It is answered with status 200 and the two letters `OK`; anything else makes the bank send it again.
- The receipt that law 54-FZ asks for is made by the bank from the `Receipt` in `Init`: the payer's email, one line ("Подписка, дома: 10, 1 год"), our tax system and VAT rate. The last two are settings of the installation; without them the program doesn't offer card payment.

### By invoice

D-27. A platform administrator finds the user by exact email and enters: what is counted, units, first and last day of the term, amount and the invoice's number. It is stored as a `payment` of the provider `invoice`, at once `paid`, with a term of the length `other`. Its days may not overlap a paid term (`accounts.dates`), and its units work from its first day, or at once in the first two cases of the [table](#terms-and-dates). It does not renew. The payer and the administrators see it. One entered by mistake is `withdrawn` with a reason, with its term, and entered again.

### Refunds

The platform refunds nothing (D-28). If the law demands it, somebody does it at the bank and a platform administrator notes the sum and the reason at the payment. The note changes no date and no unit. If the subscription should end, they say so in the same request and name the last paid day, today or later: the term ends there, terms bought ahead are withdrawn, nothing renews, and the usual 14 days follow.

## Reminders and retries

| When, counted from the paid date | What happens |
| --- | --- |
| 14 days before | if it doesn't renew and nothing was bought ahead: mail to the payer |
| 3 days before | if nothing was bought ahead: mail to the payer; if it renews, with amount, day and the last digits of the card |
| on the paid date | the card is charged for the next term, which starts the day after |
| day 1 after | if nothing was paid: overdue; mail to the payer and the administrators, with the day it lapses |
| days 3, 7 and 14 after | the card is charged again; each failure is mailed to the payer |
| day 15 after | lapsed; mail to the payer and the administrators |

All at 10:00 in the subscription's time zone. The trial has reminders 7 days and 1 day before its last day instead, and no charge. After an outage, what is due and still makes sense is done once: one charge, and the last reminder only. The payer's messages and mails are written by the timer itself; what administrators get, and the records in each organisation, by `accounts.notices` after the event [`accounts.coverage_changed.v1`](contracts.md#events), because the timer sees no organisation. A payment that ends an overdue or lapsed time publishes the same event with the news `covered` for each organisation, in the transaction that makes it `paid`.

## What a lapsed subscription stops

| | Trial, paid | Overdue, 14 days | Lapsed |
| --- | --- | --- | --- |
| Reading, downloading, the full download | yes | yes | yes, without an end |
| Uploading, entering, closing, sending, marking | yes | yes | no: `accounts.subscription_lapsed` |
| Adding a building or metering point; creating an organisation | up to the limit | up to the limit | no |
| Paying, also with a takeover; stopping to cover an organisation | yes | yes | yes |
| Removing members, leaving; own name, password, email, account; access for support; archiving, also what is locked; closing the organisation (D-38) | yes | yes | yes |
| Inviting members, accepting an invitation, changing roles, restoring, name and time zone, buildings, contract data | yes | yes | no |

- An organisation is lapsed when its subscription is, or when it has been without one for 14 days. A user who only had a trial is lapsed 14 days after it, also if they gave up every organisation meanwhile.
- A file that was uploaded before the end is read to its end. A correction that it causes is found, shown and stays open.
- Marking a journal as sent or accepted is not in D-38, so it waits until somebody has paid. What was delivered on paper is not affected.
- The first payment after a lapse makes everything work again at once. Periods for the time between exist, and the keeper fills them from the archive of the meters.
- `accounts.check_write` answers from the terms, not from a stored state, so nothing depends on a timer having run.

## Errors

`accounts.payment`, `accounts.payer` (not found); `accounts.unit_locked`, `accounts.subscription_lapsed`, `accounts.no_subscription`, `accounts.no_price`, `accounts.pay_term_first`, `accounts.too_early`, `accounts.payment_open`, `accounts.quote_changed`, `accounts.choice_over` (conflict); `accounts.unit_limit` (limit); `accounts.payment_provider` (unavailable), only when a payment [could not be started](#by-card); `accounts.units`, `accounts.amount`, `accounts.dates` (invalid).
