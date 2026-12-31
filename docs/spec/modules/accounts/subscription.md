# Subscription

Summary: what a subscription counts, which organisations it covers, the trial, terms and their dates, prices, adding and dropping units, and what stops when it lapses.
Read this when: you touch `subscription`, `term`, `unit` or `price`, or need to know whether an action is allowed after the paid date.

How the money comes in is in [Payment](payment.md). Sources: D-23, D-26 to D-28, D-36 to D-38. Where they are silent the choice is mine and says so.

## What is counted

- Each user has at most one subscription. It counts buildings or meters and has a paid number of units. What was paid for is a row of `term`; the **paid date** is the last day of the last term.
- **A unit is an active building or an active metering point.** A "meter" on the price list is a metering point, so replacing or resetting the device needs no second unit.
- `accounts` keeps a row of `unit` for every active building and every active metering point, whichever the subscription counts. Only the counted kind is held against the paid number. So the number of the other kind is known when somebody chooses between the two prices, without asking another module.
- A unit is claimed before the building or point is stored and released when it is archived ([ADR-0007](../../../adr/0007-users-and-organisations.md#decision)). Both lock the row of the subscription and change its counter. At the limit the answer is `accounts.unit_limit` with the paid number, and nothing else is stopped: files, closing and sending go on.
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

D-26. It is a term that ends when the second journal is made, at the latest 75 days after its start, counts buildings, and has one unit. How the end and the reminders before it are computed is for `paying-and-leaving`. It starts when a user creates their first organisation or takes one over, not when they sign up: somebody who only accepts an invitation keeps theirs. It is given once per user (`trial_used_at`). After it the 14 days run.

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

## What a lapsed subscription stops

| | Trial, paid | Overdue, 14 days | Lapsed |
| --- | --- | --- | --- |
| Reading, downloading, the full download | yes | yes | yes, without an end |
| Uploading, entering, closing, sending, marking | yes | yes | no: `accounts.subscription_lapsed` |
| Adding a building or metering point; creating an organisation | up to the limit | up to the limit | no |
| Paying, also with a takeover; stopping to cover an organisation | yes | yes | yes |
| Removing members, leaving; own name, password, email, account; access for support; archiving, also what is locked; closing the organisation; [a new administrator when none answers](../../no-administrator.md), also accepting that invitation (D-38) | yes | yes | yes |
| Inviting members, accepting an invitation, changing roles, restoring, name and time zone, buildings, contract data | yes | yes | no |

- An organisation is lapsed when its subscription is, or when it has been without one for 14 days. A user who only had a trial is lapsed 14 days after it, also if they gave up every organisation meanwhile.
- A file that was uploaded before the end is read to its end. A correction that it causes is found, shown and stays open.
- Marking a journal as sent or accepted is not in D-38, so it waits until somebody has paid. What was delivered on paper is not affected.
- The first payment after a lapse makes everything work again at once. Periods for the time between exist, and the keeper fills them from the archive of the meters.
- `accounts.check_write` answers from the terms, not from a stored state, so nothing depends on a timer having run.
