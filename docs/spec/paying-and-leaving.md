# Paying

Summary: the trial, what a subscription counts and costs, paying by card or invoice, renewal, and what stops when nobody pays.
Read this when: you build anything about money, or need to know whether an action is allowed after the paid date.

**Whose job.** The payer's, once a month or a year: every building goes on working, bookkeeping has its papers, no sum surprises. And access follows the money without our help.

Money back, taking the data out and closing are in [Leaving](leaving.md). "Our choice" marks a rule that has no other source.

**One rule runs through all of it: nobody is charged what they didn't see beforehand, and money that arrived buys something or goes back.**

## What is counted

- A subscription belongs to the user who pays, at most one each (D-36), and covers any number of organisations. It has a **paid number** and a **paid date**, the last day of its last term.
- **A unit is an active building**, or an active metering point if the subscription counts meters (D-23). A replaced device needs no second unit. At launch only buildings have a price (D-28), and what has none is offered nowhere. Both kinds are counted.
- Archiving frees a unit at once, but brings no money back. **At the limit only adding stops** (I-08); whoever adds is told the paid number and who pays.

## The trial

D-26: one building, no card, once for each user. It starts with the first organisation one creates; whoever only accepts an invitation keeps theirs.

1. **Its last day is the day on which a journal is made for a second month**, at the latest 75 days after the first day.
2. **Months are counted, not papers** (our choice): the parts of a split month, a corrected journal and further buildings begin no second one. Otherwise whoever pays early for 50 buildings would end it with the second one of the first evening, and never see an estimate settled, which D-26 is for.
3. Before the journal that ends it, the page says so, and until when everything works.
4. **Taking an organisation over starts no trial** (our choice). Otherwise colleagues could pass one building round for ever.

<!-- BEGIN GENERATED: trials -->
| Began on 01.10.2026 | Last day of the trial | Everything works until |
| --- | --- | --- |
| October and November are made | 24.11.2026 | 08.12.2026 |
| October is split, two journals on one day | 24.11.2026 | 08.12.2026 |
| October is corrected before November is made | 25.11.2026 | 09.12.2026 |
| only October is made | 15.12.2026 | 29.12.2026 |
<!-- END GENERATED -->

## Until when everything works

D-23. After the paid date, or the trial's last day, **everything works for 14 more days. Reading only never begins from the 20th to the 27th**, when journals are due, but on the 28th. The added days count like the 14. An organisation that nobody covers any more has the same days, but nothing can be added to it. They count from the day it was given up, or from the paid date if that is earlier: giving up buys no time.

<!-- BEGIN GENERATED: works-until -->
| Paid until | 04.10.2026 | 05.10.2026 | 11.10.2026 | 13.10.2026 | 31.12.2026 |
| --- | --- | --- | --- | --- | --- |
| Everything works until | 18.10.2026 | 27.10.2026 | 27.10.2026 | 27.10.2026 | 14.01.2027 |
<!-- END GENERATED -->

All days of a subscription are days in one time zone: that of the first organisation it covered.

### What stops when nobody has paid

| | Trial, paid | The days after | Reading only |
| --- | --- | --- | --- |
| Reading, downloading, [the full download](leaving.md#the-full-download) | yes | yes | yes, without an end |
| Uploading, typing, closing, making a journal, marking it | yes | yes | no |
| Adding a building or point, creating an organisation | up to the limit | up to the limit | no |
| Paying, also with a takeover; no longer covering an organisation | yes | yes | yes |
| Removing members, leaving; one's own name, password, email, account; access for support; archiving, also what is locked; closing the organisation; [a new administrator when none answers](no-administrator.md) and accepting that invitation (D-38) | yes | yes | yes |
| Other invitations, roles, restoring, name and time zone, buildings and meters, contract data, handing a building over | yes | yes | no |

- **It follows from the dates, not from a job that has run.** A file taken before is still read.
- [Mails about work](told-unasked.md) stop, because they would ask for what can't be done. A strip on every page says who pays and how to take over.
- **The first payment makes everything work again at once.** The periods in between are there, and the keeper fills them from the meter's archive.

## Terms

A **term** is a number of units from a first to a last day.

- **It starts the day after the last paid or trial day, if the payment comes while everything still works. Later it starts on the day of the payment** (D-26, D-28). The day is the bank's, not the one on which we heard of it (our choice).
- **Bought during the trial, its units work at once** (D-26). Its first day is known when the trial ends; until then the page names the latest.
- A month ends the day before the same day of the next month, a year likewise. Where that day doesn't exist, the month's last one takes its place, and the next term goes back to the first one's day.

<!-- BEGIN GENERATED: terms -->
| Paid | On | Bought | The term |
| --- | --- | --- | --- |
| in the trial, which ends on 24.11.2026 | 10.11.2026 | a year | 25.11.2026 to 24.11.2027 |
| paid until 11.10.2026, everything still works | 26.10.2026 | a month | 12.10.2026 to 11.11.2026 |
| paid until 11.10.2026, reading only | 28.10.2026 | a month | 28.10.2026 to 27.11.2026 |
| the first payment of all | 31.01.2027 | a month | 31.01.2027 to 27.02.2027 |
| its renewal | 27.02.2027 | a month | 28.02.2027 to 30.03.2027 |
<!-- END GENERATED -->

- **One term can be bought ahead**, once 14 days or fewer are left or if the running one doesn't renew. Its units work from its first day. Otherwise a hundred of them would work free in this one (our choice).

## Prices and sums

A platform administrator sets a price for a building by the month and by the year, 150 ₽ and 1 530 ₽ at the start (D-28). It counts from the moment it is saved.

1. **A term keeps its price**, also for units added in it. A renewal has the one named in its reminder, or in the choice to renew if that came later.
2. **The server computes the sum.** If price, days or number have changed since the page showed it, nothing is charged and the new sum is shown.
3. **Units added in a running term** cost the price of the term × units × days left ÷ days of the term, today included, rounded to the kopeck, and work once they are paid. If a term is bought ahead or waits for the trial's end, they are charged for it in full in the same payment. In the 14 days after a term one buys the next one first.

<!-- BEGIN GENERATED: money -->
| Case | Charged |
| --- | --- |
| Ten buildings for a year from 01.01.2027 | 15 300.00 ₽ |
| An eleventh on 15.06.2027: 200 of 365 days are left | 838.36 ₽ |
| One more on the last day of June, in a term of that month | 5.00 ₽ |
<!-- END GENERATED -->

## Who pays

D-52: a company or a sole trader (ИП), never a private person. The trial asks nothing. Before the first payment the payer names INN, name, address and an email for documents, for a company also the KPP.

- Ten digits are a company, twelve a sole trader. The check digits must be right, and zeros alone are refused, because they would pass. Every citizen has twelve such digits too, so the payer says which of the two they are.
- **Each payment keeps the details of its day**; a change counts for later ones. [How long](leaving.md#what-we-keep-about-people).
- Only the payer and platform administrators see them.

**Only the payer may pay, enlarge, reduce or cancel** (D-36). Administrators see the paid number, the used one, the date and who pays.

## Paying by card

Through T-Bank; other banks can be added (D-27). Card data never touches our server.

1. Beside the sum stand the days and the sentence on [the offer](first-day.md#what-one-agrees-to) (I-17).
2. **Two equal choices, none made beforehand**: "Продлевать автоматически" and "Оплатить один раз" (D-28). Beside the first stand sum, day and how to stop. **Only the first stores the card** (our choice): then units can be added with one click on a sum one sees. Otherwise one goes to the bank's page.
3. **A payment ends only by the bank's final answer.** Silence, an error and "in progress" are none. We go on asking; after 24 hours [one of us looks](operations.md#the-list-of-the-morning) and settles it by hand, with a reason. Only one that couldn't be started has failed at once.
4. **While one is unanswered, nothing else is charged** for this subscription: no term, no units, no renewal. One can go on with it or, once the bank has said that nothing was charged, begin anew.
5. **"Paid" may come twice or late.** Twice changes nothing. Late, for a payment given up or failed, it still buys what it was for; if those days are covered by now, the days after them. One of us is told, for the payer may want it back.
6. A message from the bank counts only with its valid signature and the sum we asked for.

**Receipts.** Law 54-FZ asks for one with the buyer's name and INN, made by the bank from what we send. **It is marked as prepayment**, or it would claim that a year has been delivered, and [the bank would take no closing receipt later](../research/accounts-and-law.md#a-prepaid-term-needs-a-second-receipt). Whether a company needs that second one is Q-43. Each payment keeps the VAT rate it was made with. **Until tax system and rate are set, nobody can pay by card.**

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

- **The trial** has the first row 7 days and the second 1 day before its latest end, and one at once when a journal has ended it.
- **"Не продлевать" and removing the card work at once**, until the moment of the charge, and stop the three repeats too. Nothing else changes. A removed or replaced card is forgotten here at once, and at the bank as soon as it answers.
- If the reminder went out late, because our mail was down, the charge waits until three days after it (our choice).
- After an outage each thing is done once: one charge, the last mail.
- Number and length can be changed until the charge.

## By invoice

D-27: from 5 000 ₽ on, "Получить счёт" stands beside the card.
<!-- BEGIN GENERATED: invoices -->
At today's prices that is from 34 buildings by the month (5 100.00 ₽) or 4 by the year (6 120.00 ₽).
<!-- END GENERATED -->

1. The payer sends number, length and [details](#who-pays). A platform administrator is told by mail, makes the invoice in our bookkeeping program and puts it with the request.
2. **It holds its price for 10 calendar days** (our choice, as [Битрикс24](../research/accounts-and-law.md#invoice-and-closing-documents) does). It prolongs nothing, and a transfer takes days: the page says so.
3. When the money is there, the administrator enters its day and sum. **The dates follow the [same rule](#terms) as with a card**, computed and shown before saving. A sum that differs is cleared first.
4. Paying by card meanwhile ends the request. If the transfer comes too, it is a [late payment](#paying-by-card).
5. It doesn't renew; the reminders say so. One entered by mistake is withdrawn, with its term and a reason.
6. **Each payment shows its receipt or its documents, or says when they come.** The closing document (УПД) lies there as a file. On which day it is due is Q-43.

**Below 5 000 ₽ there is only the card**, also for one more building of a company that otherwise pays by invoice, until Q-41 is answered.

## Fewer buildings from the next term on

D-37. Before the renewal the payer sets a smaller number and names the buildings that stay.

1. On the first day of the new term the others are **locked**: read-only, with all their points. The page says before [what they still owe](buildings-and-meters.md#archiving-and-bringing-back).
2. If too few were named, those added first fill the rest. If none, those added last are locked.
3. For 14 days, the first one included, the payer may swap; then the choice stands until the next term.
4. More units unlock those added first, unless the payer names others. A place freed by archiving is given only by the payer.
5. The same holds for a term bought by hand for fewer units than are in use, and for one that counts the other kind.
6. A payer sees buildings of an organisation they don't belong to only as a number (D-01), so there the order of adding decides.

A locked building can be read, downloaded and archived. A file for it waits.

## Who covers an organisation

- **Taking over** (D-36): an administrator puts an organisation under their own subscription, also while the old one is paid. It needs a paid term with room for all its buildings, the locked ones too, which that unlocks. Both can be one payment; the organisation moves when it is paid. The former payer is told, and nothing is given back.
- **Giving up:** a payer stops covering an organisation. Its administrators are told at once and have [the 14 days](#until-when-everything-works).
- **If a subscription covers nothing any more, it doesn't renew**, however that came about, and the page offers [the money for the rest of a year](leaving.md#money-back) (our choice). Otherwise somebody pays for years for a closed company.

## Must never happen

- A card is charged twice for one thing, after the renewal was stopped, or by anybody but the payer (I-14).
- A payment names no company.

## The pages

Where a picture differs, this text counts.

| Page | Must be visible | More pictures |
| --- | --- | --- |
| [Subscription](../design/screens/subscription/subscription.png) | paid, used, until when, what comes next and how to stop it; organisations; payments with papers; the company; leaving with money back | [invoice asked for](../design/screens/subscription/invoice-asked.png), [there](../design/screens/subscription/invoice-ready.png), [taking over](../design/screens/organisation/take-over.png) |
| [Paying](../design/screens/subscription/pay.png), [adding](../design/screens/subscription/add-units.png), [fewer](../design/screens/subscription/fewer-units.png) | sum, days, how many buildings are in use and which get locked; the company; renewal as two choices; "Получить счёт" | [the company](../design/screens/subscription/pay-company.png), [no answer yet](../design/screens/subscription/pay-checking.png), [an open payment](../design/screens/subscription/pay-open.png), [paid](../design/screens/subscription/pay-done.png) |
| [Payments, ours](../design/screens/platform/payments.png), [an invoice](../design/screens/platform/invoice-dialog.png) | prices with history, a payer found by the exact email, requests for invoices, what waits for the bank | [making an invoice](../design/screens/platform/invoice-make.png) |

## Good when

| What a person can tell us | Until then, a session checks |
| --- | --- |
| Whoever pays says beforehand what is charged, when and for which days | each row of `terms` and `charged` stands on the page before the button is pressed |
| Nobody writes to us because a journal couldn't be sent | the clock goes over each row of `works_until`: on the last day a period is closed, on the next it is refused |
| Bookkeeping has all papers without asking | an invoice of 6 120 ₽ from the request to the file at the payment; each payment has a paper or a day |
| No payer finds a charge they had stopped | stop, remove the card, close the only organisation, each just before 10:00; the bank gets no request |
| We never have to sort out money by hand | the bank's message twice, late, before the payer is back, and never; the program killed right after the charge: one term, one charge |

## The order of building

The names are those of `money.json`.

1. Counting and dates: the trial ends, reading only begins (`trials`, `works_until`).
2. Invoice, the way that needs no bank (`terms`, `invoice_from`, `inn`).
3. Card, against a [stand-in](installation.md#stand-ins) of the bank (`charged`).
4. Renewal: the clock through a year, fewer buildings. Then [Leaving](leaving.md#the-order-of-building).

## Not known

How managing companies want to pay (Q-45), and what Q-41 and Q-43 leave open above.
