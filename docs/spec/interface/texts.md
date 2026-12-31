# Texts that other areas still need

Summary: Russian texts for areas that aren't written yet: strips about payment, the offer when paying, and what follows from an action that can't be undone.
Read this when: you write or build `paying-and-leaving`.

How the product speaks, and when it asks before an action, is in [Working pages](../working-pages.md#how-it-speaks). `{…}` is filled in; a part in braces with a condition, such as `{payer: …}`, appears only then. All wording is our own choice.

## Strips under the top bar

One at a time, the first that applies.

| Strip | Text | Button |
| --- | --- | --- |
| closed | Организация закрыта {date}. Данные можно смотреть и скачивать до {remove_after}. | "Скачать всё" |
| lapsed | Подписка закончилась {date}. Всё можно смотреть и скачивать, но не менять. {others: Напишите администратору: {names}.} | payer "Оплатить"; administrator "Перевести на мою подписку" |
| overdue | Подписка не оплачена. Всё работает до {date}, потом останется только просмотр. | the same |
| without a subscription | the text of `accounts.no_subscription` | administrator "Перевести на мою подписку" |
| new version | Вышла новая версия. | "Обновить страницу" |

## Consent and offer

Under the button to pay, also where units are added and the card is charged: "Оплачивая, вы принимаете оферту.", with a link to `/oferta/` in a new window. The rest is in [The first day](../first-day.md#what-one-agrees-to).

## Before something that can't be undone

| Action | Text of the dialog | Button |
| --- | --- | --- |
| Close the organisation | Вернуть её будет нельзя. Все, кроме администраторов, сегодня потеряют доступ. Данные можно смотреть и скачивать до {date}, потом они удаляются навсегда. Under the name: Введите название целиком: {name} | "Закрыть навсегда" |
| Remove the account | Почта, пароль и карта будут стёрты. Ваше имя останется в истории организаций. {payer: Оплаченное действует до {date}, продления не будет.} | "Удалить аккаунт" |
| Stop covering an organisation | Через 14 дней в «{organisation}» останется только просмотр, если её не переведут на другую подписку. | "Больше не оплачивать" |
| Withdraw a profile or form | Новые файлы этого вида будут ждать. / Форму больше нельзя выбрать, у кого она есть, тому она служит дальше. | "Отозвать" |
