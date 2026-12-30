# Texts that other areas still need

Summary: Russian texts for areas that aren't written yet: strips about support and payment, consent and offer, hints beside fields, and what follows from an action that can't be undone.
Read this when: you write or build `access`, `first-day`, `hard-months`, `new-meter` or `paying-and-leaving`.

How the product speaks, and when it asks before an action, is in [Working pages](../working-pages.md#how-it-speaks). `{…}` is filled in; a part in braces with a condition, such as `{payer: …}`, appears only then. All wording is our own choice.

## Strips under the top bar

One at a time, the first that applies.

| Strip | Text | Button |
| --- | --- | --- |
| you look as support | Вы смотрите «{organisation}» как поддержка, до {date}, {time}. Каждый шаг записывается. | "Выйти" |
| closed | Организация закрыта {date}. Данные можно смотреть и скачивать до {remove_after}. | "Скачать всё" |
| lapsed | Подписка закончилась {date}. Всё можно смотреть и скачивать, но не менять. {others: Напишите администратору: {names}.} | payer "Оплатить"; administrator "Перевести на мою подписку" |
| overdue | Подписка не оплачена. Всё работает до {date}, потом останется только просмотр. | the same |
| without a subscription | the text of `accounts.no_subscription` | administrator "Перевести на мою подписку" |
| access is open | Поддержка видит эту организацию до {date}, {time}. | "Закрыть доступ" |
| new version | Вышла новая версия. | "Обновить страницу" |

## Consent and offer

| Where | Text |
| --- | --- |
| signing up, invitation without an account: the box, empty at first | Даю согласие на обработку персональных данных (from "согласие" on it is a link to `/soglasie/`) |
| below it, small | Как мы храним данные, написано в политике. (`/politika/`) |
| under the button to pay, also in "Добавить дома" when the card is charged | Оплачивая, вы принимаете оферту. (`/oferta/`) |
| above the form, while sign-up isn't open | the text of `accounts.not_open` |
| the box left empty, after pressing the button | Без согласия мы не можем создать аккаунт. |

The three links open in a new window, so that nothing typed is lost.

## Hints beside fields

| Field | Hint |
| --- | --- |
| closing day of a building | Обычно с 23 по 25. Смотрите договор: в этот день заканчивается каждый период. |
| opening day | Последний день старого журнала. Новый период начнётся на следующий день. |
| opening readings | Из старого журнала в Excel, строка «на конец»: тепло — P10, подача — F10, обратка — G10, часы — S10. Подача и обратка там стоят под заголовком «тонны», но это кубометры: так и вводите. |
| where they were read | Например: журнал за сентябрь, табло прибора. Попадёт на первый журнал. |
| last day of the old meter | Последний день, который старый прибор отработал целиком. |
| due day | День месяца, к которому поставщик ждёт журнал. За два дня мы напомним. |
| supplier's heat | Цифра и название документа, в котором она стоит. |

## Before something that can't be undone

| Action | Text of the dialog | Button |
| --- | --- | --- |
| Archive a building or point | Он уйдёт из обзора и перестанет считаться в подписке. Показания и журналы останутся. Вернуть можно, если в подписке есть место. | "В архив" |
| Remove a member | {name} сразу потеряет доступ. Сделанное останется в истории под этим именем. | "Удалить из организации" |
| New closing day | Текущий период закончится {day}, как раньше. Дальше: {period_1}, {period_2}. / Все периоды дома будут построены заново. Перенесённые концы и разделения пропадут. | "Изменить день" |
| Replace or reset a meter | Период {period} закончится {last_day}. {gap: Перерыв {gap}: {n} дней без журнала. }Новый период начнётся {first_day}.{closed: Журнал за {period} придётся исправить.} | "Записать замену" |
| Correct the opening day | Все периоды прибора будут построены заново, первый начнётся {first_day}. Перенесённые концы и разделения пропадут. | "Изменить день" |
| Correct a serial number under which files were read | Файлы с № {old} сняты с другого прибора. {n} дней из них перестанут учитываться здесь, а файлы будут прочитаны заново.{closed: Журналы за {periods} придётся исправить.} | "Исправить номер" |
| Take a replacement back | Прибор № {serial} снова станет работающим, периоды после {day} будут построены заново.{lost: Пропадут: {moves and splits}.}{typed: Введено вручную для нового прибора: {n} дней, они перестанут учитываться.} | "Отменить замену" |
| Close the organisation | Вернуть её будет нельзя. Все, кроме администраторов, сегодня потеряют доступ. Данные можно смотреть и скачивать до {date}, потом они удаляются навсегда. Under the name: Введите название целиком: {name} | "Закрыть навсегда" |
| Remove the account | Почта, пароль и карта будут стёрты. Ваше имя останется в истории организаций. {payer: Оплаченное действует до {date}, продления не будет.} | "Удалить аккаунт" |
| Stop covering an organisation | Через 14 дней в «{organisation}» останется только просмотр, если её не переведут на другую подписку. | "Больше не оплачивать" |
| Withdraw a profile or form | Новые файлы этого вида будут ждать. / Форму больше нельзя выбрать, у кого она есть, тому она служит дальше. | "Отозвать" |
