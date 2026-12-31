# The other pages

Summary: the organisation, the subscription, the account, the pages for platform administrators, and where smaller actions are.
Read this when: you design or build one of these pages, or look for the place of an action.

What holds on every page is in [Working pages](../working-pages.md), the pages of buildings and suppliers in [Buildings and meters](../buildings-and-meters.md#the-pages).

## Organisation

`/o/<id>/organisation`, with tabs. C-21. "Участники", "Поддержка" and "История" are in [Access](../access.md#the-pages). Under "Участники" one also switches one's own mails about work on or off.

| Tab | Content |
| --- | --- |
| "Общее" | name, time zone, the full download, closing the organisation. For administrators who don't pay for it: paid number, used units and date, who pays, and "Перевести на мою подписку" |

## Subscription

`/subscription`. C-20. Belongs to the user, not to an organisation.

- What is paid: "10 домов, оплачено до 31.12.2027", used units, the organisations it covers, renewal with date and amount, the card's last digits, payments with receipts.
- **Paying** (`/subscription/pay`): buildings or meters, number, month or year. Beside it the amount, the days it covers, the used number of both kinds, and which units would be locked. The amount comes from the server. A ticked box "Продлевать автоматически". Then "Оплатить картой", under it the sentence on the [offer](../first-day.md#what-one-agrees-to) with its link, and in small type "Нет карты? Напишите нам, выставим счёт".
- After the provider's page: "Проверяем оплату", then the result. While a payment is open: "Продолжить оплату", "Начать заново".
- "Добавить", "Уменьшить при продлении" with the choice of what stays, "Отключить продление", "Удалить карту".
- Whoever has none, and is an administrator, finds the way to one in their organisation under "Общее".

## Account and signing in

`/account` also has the theme and removing the account. Signing up is in [The first day](../first-day.md#signing-up); signing in, a forgotten password, invitations and the rest of the account are in [Access](../access.md#the-pages).

## For platform administrators

- **"Приборы"** and **"Формы"**: in [Other meters and other forms](../new-meter.md#the-pages).
- **"Оплаты"** (`/admin/payments`): four prices with history; find a payer by email, see their terms and payments; enter an invoice; note a refund; have the bank asked about a payment without a result, or settle it by hand. C-25.
- **"Доступы"** (`/admin/support`): in [Access](../access.md#support-looks-into-an-organisation).
- A new administrator on a signed letter: in [No administrator](../no-administrator.md#the-company-writes-to-us).

## Where smaller actions are

| Action | Where | Label |
| --- | --- | --- |
| Take a typed value back | the day | "Убрать введённое" |
| Take a mark back | period, beside the newest mark | "Снять отметку" |
| Stop covering an organisation | subscription, beside its name | "Больше не оплачивать" |
| Swap kept and locked units | subscription, while it is [possible](../modules/accounts/subscription.md#renewing-for-fewer-units) | "Выбрать, что оставить" |
| Withdraw an invoice; ask the bank; settle by hand | "Оплаты", beside the payment | "Отозвать счёт"; "Спросить банк"; "Оплачен", "Не прошёл" |
