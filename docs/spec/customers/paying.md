# Paying

Summary: prices, who pays, paying by card or by invoice, and renewal.
Read this when: you build anything that charges, computes a sum of money or shows a price.
Status: waiting for Q-41, Q-43, Q-45

## Purpose

**The problem.** A company can't book a charge without papers, nobody trusts a card that is charged by surprise, and a bank's answer can come twice, late or never.

**Whose job.** The payer's, once a month or a year: every building goes on working, bookkeeping has its papers, no sum surprises. And access follows the money without our help.

Money back, taking the data out and closing are in [Leaving](leaving.md).

**One rule runs through all of it: nobody is charged what they didn't see beforehand, and money that arrived buys something or goes back.**

## Out of scope

| What | Where it comes |
| --- | --- |
| What is counted, the trial, terms, what stops when nobody pays | [The subscription](subscription.md#what-is-counted) |
| Money back, taking the data out, closing | [Leaving](leaving.md) |

## Prices and sums

A platform administrator sets a price for a building by the month and by the year, 150 ₽ and 1 530 ₽ at the start (D-28). It counts from the moment it is saved.

- `PAY-01` **A term must keep its price**, also for units added in it. A renewal has the one named in its reminder, or in the choice to renew if that came later.
- `PAY-02` **The server must compute the sum.** If price, days or number have changed since the page showed it, nothing may be charged, and the new sum is shown.
- `PAY-03` **Units added in a running term** must cost the price of the term × units × days left ÷ days of the term, today included, rounded to the kopeck, and work once they are paid. If a term is bought ahead or waits for the trial's end, they are charged for it in full in the same payment. In the 14 days after a term one buys the next one first.

<!-- BEGIN GENERATED: money -->
| Case | Charged |
| --- | --- |
| Ten buildings for a year from 01.01.2027 | 15 300.00 ₽ |
| An eleventh on 15.06.2027: 200 of 365 days are left | 838.36 ₽ |
| One more on the last day of June, in a term of that month | 5.00 ₽ |
<!-- END GENERATED -->

## Who pays

D-52: a company or a sole trader (ИП), never a private person. The trial asks nothing. Before the first payment the payer names INN, name, address and an email for documents, for a company also the KPP.

- `PAY-04` Ten digits are a company, twelve a sole trader. The check digits must be right, and zeros alone must be refused, because they would pass. Every citizen has twelve such digits too, so the payer says which of the two they are.
- `PAY-05` **Each payment must keep the details of its day**; a change counts for later ones. [How long](leaving.md#what-we-keep-about-people).
- `PAY-06` Only the payer and platform administrators may see them.

`PAY-07` **Only the payer may pay, enlarge, reduce or cancel** (D-36). Administrators see the paid number, the used one, the date and who pays.

## Paying by card

Through T-Bank; other banks can be added (D-27). Card data never touches our server.

- `PAY-08` Beside the sum must stand the days and the sentence on [the offer](first-day.md#consent-and-offer) (I-17).
- `PAY-09` **There must be two equal choices, none made beforehand**: "Продлевать автоматически" and "Оплатить один раз" (D-28). Beside the first stand sum, day and how to stop. **Only the first may store the card** (our choice): then units can be added with one click on a sum one sees. Otherwise one goes to the bank's page.
- `PAY-10` **A payment must end only by the bank's final answer.** Silence, an error and "in progress" are none. We go on asking; after 24 hours [one of us looks](../operations/running.md#the-list-of-the-morning) and settles it by hand, with a reason. Only one that couldn't be started has failed at once.
- `PAY-11` **While one is unanswered, nothing else may be charged** for this subscription: no term, no units, no renewal. One can go on with it or, once the bank has said that nothing was charged, begin anew.
- `PAY-12` **"Paid" may come twice or late.** Twice must change nothing. Late, for a payment given up or failed, it still buys what it was for; if those days are covered by now, the days after them. One of us is told, for the payer may want it back.
- `PAY-13` A message from the bank may count only with its valid signature and the sum we asked for.

`PAY-14` **Receipts.** Law 54-FZ asks for one with the buyer's name and INN, made by the bank from what we send. **It is marked as prepayment**, or it would claim that a year has been delivered, and [the bank would take no closing receipt later](../../research/accounts-and-law.md#a-prepaid-term-needs-a-second-receipt). Whether a company needs that second one is Q-43. Each payment keeps the VAT rate it was made with. **Until tax system and rate are set, nobody can pay by card.**

## Renewal

| Counted from the paid date | What happens | Who is told by mail |
| --- | --- | --- |
| 14 days before | it doesn't renew and nothing is bought ahead | payer |
| 3 days before | the same; if it renews: sum, day, card, how to stop | payer |
| the day itself, 10:00 | the card is charged for the next term | payer: paid, or not and why |
| the day after | nothing is paid: until when everything works | payer, administrators |
| 3, 7, 14 days after | the card is charged again | payer |
| 3 days before reading only | that it is near (our choice) | payer, administrators |
| the first day of reading only | what still works, and that nothing is deleted | payer, administrators |

- `PAY-15` **The trial** has the first row 7 days and the second 1 day before its latest end, and one at once when a journal has ended it.
- `PAY-16` **"Не продлевать" and removing the card must work at once**, until the moment of the charge, and stop the three repeats too. Nothing else changes. A removed or replaced card is forgotten here at once, and at the bank as soon as it answers.
- `PAY-17` If the reminder went out late, because our mail was down, the charge must wait until three days after it (our choice).
- `PAY-18` After an outage each thing must be done once: one charge, the last mail.
- `PAY-19` Number and length may be changed until the charge.

## By invoice

D-27: from 5 000 ₽ on, "Получить счёт" stands beside the card.
<!-- BEGIN GENERATED: invoices -->
At today's prices that is from 34 buildings by the month (5 100.00 ₽) or 4 by the year (6 120.00 ₽).
<!-- END GENERATED -->

- `PAY-20` The payer sends number, length and [details](#who-pays). A platform administrator is told by mail, makes the invoice in our bookkeeping program and puts it with the request. Until the money is entered the payer may withdraw the request (our choice); if it comes all the same, it is a [late payment](#paying-by-card).
- `PAY-21` **It must hold its price for 10 calendar days** (our choice, as [Битрикс24](../../research/accounts-and-law.md#invoice-and-closing-documents) does). It prolongs nothing, and a transfer takes days: the page says so.
- `PAY-22` When the money is there, the administrator enters its day and sum. **The dates must follow the [same rule](subscription.md#terms) as with a card**, computed and shown before saving. A sum that differs is cleared first.
- `PAY-23` Paying by card meanwhile ends the request. If the transfer comes too, it is a [late payment](#paying-by-card).
- `PAY-24` It must not renew; the reminders say so. One entered by mistake is withdrawn, with its term and a reason.
- `PAY-25` **Each payment must show its receipt or its documents, or say when they come.** The closing document (УПД) lies there as a file. On which day it is due is Q-43.

`PAY-26` **Below 5 000 ₽ there is only the card**, also for one more building of a company that otherwise pays by invoice, until Q-41 is answered.

## Must never happen

- `PAY-27` A card is charged twice for one thing, after the renewal was stopped, or by anybody but the payer (I-14).
- `PAY-28` A payment names no company.

## Pages

Where a picture differs, this text counts.

| Page | Must be visible | More pictures |
| --- | --- | --- |
| [Paying](../../design/screens/subscription/pay.png), [adding](../../design/screens/subscription/add-units.png), [fewer](../../design/screens/subscription/fewer-units.png) | sum, days, how many buildings are in use and which get locked; the company; renewal as two choices; "Получить счёт" | [the company](../../design/screens/subscription/pay-company.png), [no answer yet](../../design/screens/subscription/pay-checking.png), [an open payment](../../design/screens/subscription/pay-open.png), [paid](../../design/screens/subscription/pay-done.png) |
| [Payments, ours](../../design/screens/platform/payments.png), [an invoice](../../design/screens/platform/invoice-dialog.png) | prices with history, a payer found by the exact email, requests for invoices, what waits for the bank | [making an invoice](../../design/screens/platform/invoice-make.png) |

## Good when

| What a person can tell us | Until then, a session checks |
| --- | --- |
| Whoever pays says beforehand what is charged, when and for which days | each row of `terms` and `charged` stands on the page before the button is pressed |
| Bookkeeping has all papers without asking | an invoice of 6 120 ₽ from the request to the file at the payment; each payment has a paper or a day |
| No payer finds a charge they had stopped | stop, remove the card, close the only organisation, each just before 10:00; the bank gets no request |
| We never have to sort out money by hand | the bank's message twice, late, before the payer is back, and never; the program killed right after the charge: one term, one charge |

## Build order

The names are those of `money.json`.

1. Counting and dates: the trial ends, reading only begins (`trials`, `works_until`).
2. Invoice, the way that needs no bank (`terms`, `invoice_from`, `inn`).
3. Card, against a [stand-in](../operations/installation.md#stand-ins) of the bank (`charged`).
4. Renewal: the clock through a year, fewer buildings. Then [Leaving](leaving.md#build-order).

## Open questions

How managing companies want to pay (Q-45), and what Q-41 and Q-43 leave open above.
