# Payment

Summary: payment by card and by invoice, refunds, and the calendar of reminders and repeated charges.
Read this when: you touch `payment` or `payment_card`, add a payment provider, or change what happens around the paid date.

What is bought is in [Subscription](subscription.md). Sources: D-27, D-28, D-36 to D-38. Where they are silent the choice is mine and says so.

## By card

One part of `accounts` knows payments; a provider is a folder `accounts/pay/<name>` and a line in a list, like a driver (D-27). It offers five things and nothing else: start a payment and return the address of the provider's page; charge a stored card; forget a stored card; ask what became of a payment; read a notification and check that it is genuine.

1. The payer chooses. The server computes the amount from its own data and stores a `payment` in the state `created`; the amount that the browser sends back is only compared with it (`accounts.quote_changed`). It gets the provider's address and goes there. Card data never touches our server.
2. The provider notifies us. A genuine notification moves the payment to `paid` or `failed`. In one transaction the payment, the terms, the organisation that is taken over and locked units change. A second notification finds the payment settled and changes nothing.
3. **A payment ends only by a final answer.** `paid` and `failed` are what the provider says is final; "still being processed", an error and silence are neither, and the payment stays `created`. One case is different: if the provider refuses to start the payment, or gives no answer to the start, then there is no page and nothing was charged. The payment is `failed` at once, the answer is `accounts.payment_provider`, and the payer can try again. The timer does so every hour until the day is over, before it counts a renewal as failed. As soon as a charge was sent, silence no longer means that. We ask every 15 minutes, from the 15th minute on, and after 24 hours every 3 hours. After those 24 hours [somebody of us is told](../../operations/monitoring.md#what-wakes-a-person-up). They look at the bank, and a platform administrator settles the payment by hand as `paid` or `failed`, with a reason; that has the same effect as the provider's answer.
4. **One payment at a time.** While one is `created`, no other charge of any kind is made for this subscription: no term, no added units, no renewal by the timer. So nobody is charged twice because an answer was late. A request answers `accounts.payment_open`, and the page offers to go on with the open one (`provider_url`), or to start again if its page at the provider was opened and nothing was charged there. Starting again asks the provider first. If the old one turns out to be paid, that is the answer. If it is being processed, or the provider can't be reached, the code is the same; otherwise the old one is `abandoned`. A renewal that had to wait is tried on the next of its [days](#reminders-and-retries).
5. **A "paid" that comes late,** for a payment that was `failed` or `abandoned`, still buys what it was for. If its days are covered by then, its term starts after the last one, and it is logged as an error for us to look at. Money never disappears.
6. When the payer returns before the notification, the page shows that the payment is being checked and follows its state.
7. The first payment asks the provider to remember the card and stores its token. Added units charge it without the provider's page; the payer sees the amount and confirms with one click. Without a stored card they go to the provider's page. With each payment the payer accepts the [offer](../../first-day.md#what-one-agrees-to) shown beside the button; a renewal keeps the version of the payment before it.
8. **Renewal** is a box beside the amount, "Продлевать автоматически", ticked at first (D-28). It can be changed at any time until the charge, together with the next number of units and the next length. Switching it off is the cancellation of D-23 (`cancelled_at`): it changes nothing else.
9. The payer may remove the card. Then nothing renews; the reminder asks to pay by hand. A payment on the provider's page stores the new card in its place.

Only the payer starts any of this (D-36). Others get `not_found`; what they see of the subscription stands under [Roles](../../access.md#who-may-do-what). `accounts.unit_limit` names the paid and the used number of the whole subscription, and only to the payer and to administrators.

**T-Bank**, as its [documentation](https://developer.tbank.ru/eacq/api/init) and libraries describe it on 26 December 2026; the exact fields are taken from there when the provider is built:

- `Init` with `Recurrent=Y`, `OperationInitiatorType=1` and our user id as `CustomerKey` starts the first payment; amounts are in kopecks. The notification for `AUTHORIZED` brings the `RebillId`, which is the token. A repeated charge is a new `Init` and then [`Charge`](https://developer.tbank.ru/eacq/api/charge) with that `RebillId`.
- `CONFIRMED` means paid; `REJECTED`, `CANCELED` and `DEADLINE_EXPIRED` mean failed; `NEW` and `FORM_SHOWED` mean that nothing was charged yet; every other status is no final answer. The provider's page lives for 24 hours, so one that nobody pays on ends by itself.
- A notification is genuine if its `Token`, a SHA-256 over its fields and the terminal's password, is right. It is answered with status 200 and the two letters `OK`; anything else makes the bank send it again.
- The receipt that law 54-FZ asks for is made by the bank from the `Receipt` in `Init`: the payer's email, one line ("Подписка, дома: 10, 1 год"), our tax system and VAT rate. The last two are settings of the installation; without them the program doesn't offer card payment.

## By invoice

D-27. A platform administrator finds the user by exact email and enters: what is counted, units, first and last day of the term, amount and the invoice's number. It is stored as a `payment` of the provider `invoice`, at once `paid`, with a term of the length `other`. Its days may not overlap a paid term (`accounts.dates`), and its units work from its first day, or at once in the first two cases of the [table](subscription.md#terms-and-dates). It does not renew. The payer and the administrators see it. One entered by mistake is `withdrawn` with a reason, with its term, and entered again.

## Refunds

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

All at 10:00 in the subscription's time zone. The trial has reminders 7 days and 1 day before its last day instead, and no charge. After an outage, what is due and still makes sense is done once: one charge, and the last reminder only. The payer's messages and mails are written by the timer itself; what administrators get, and the records in each organisation, by `accounts.notices` after the event [`accounts.coverage_changed.v1`](../../system/events.md#events), because the timer sees no organisation. A payment that ends an overdue or lapsed time publishes the same event with the news `covered` for each organisation, in the transaction that makes it `paid`.
