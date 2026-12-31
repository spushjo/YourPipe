# Messages and mail

Summary: which messages the product sends by itself, when, to whom, until when they stay, and their Russian texts.
Read this when: you tell somebody something, or add a kind of message or mail.

All wording is my own choice; [how the product speaks](../../working-pages.md#how-it-speaks) holds here too.

## What people are told

`accounts` stores a message for each person and sends the mail. A message appears in the bell on every page until its cause is gone; the module that sent it says so with `accounts.clear_notice`. Texts are in [Texts](#texts).

| Kind | When | To |
| --- | --- | --- |
| `journals_due` | in the morning two days before the day the supplier wants the journal ([below](#the-reminder-before-the-due-day)); one mail for the organisation, naming all such buildings | keepers, administrators |
| `readings_missing` | in the morning after a period ended, if it has no reading at all; one mail for the organisation | keepers, administrators |
| `correction_found` | the message at once; one mail the next morning, naming all buildings where a sent journal has got a correction since the last such mail and still has it | keepers, administrators |
| `journal_returned` | a journal was marked as returned | keepers and administrators, except who marked it |
| `support_opened` | access was opened | administrators |
| `role_request` | a member [asks for the administrator's role](../../no-administrator.md#members-ask-for-the-role); it ended, and how. Mails on days 1, 7 and 13 to administrators only | all members |
| `subscription` | see [Reminders](payment.md#reminders-and-retries) | the payer; the administrators when it is overdue, lapsed, given up or taken over |
| `export_ready` | the full download can be fetched | who asked |
| `organisation_removed_soon` | 30 days before the data is deleted | the administrators who remain |

"In the morning" is the event `accounts.day_started.v1`, 9:00 in the organisation's time zone. Messages about a subscription go out at 10:00 in the subscription's.

- Each member can switch off mails about work (`journals_due`, `readings_missing`, `correction_found`, `journal_returned`) for an organisation. The messages on the page stay.
- **What a message is about** (`subject_id`) and its `day`, which together with the kind make it unique, so that news delivered twice makes one message:

| Kind | Subject | Day | Gone when |
| --- | --- | --- | --- |
| `journals_due` | period | its due date | its newest journal is sent or accepted; building or point is archived |
| `readings_missing` | period | its last day | a reading arrived, it was closed, or building or point is archived |
| `correction_found` | period | the day it was found | it was closed again, or the change was undone |
| `journal_returned` | period | the day it was recorded | a new journal is made, or it is marked otherwise |
| `support_opened` | access | its first day | the access ended |
| `role_request` | request | the day of the news | the next news of the same request; its end after 30 days |
| `subscription` | subscription, for the payer; organisation, for administrators | the day of the news | the next news of the same subject, or it is paid: for the payer with the payment, for administrators by the news `covered` |
| `export_ready` | export | the day it was ready | the file is deleted |
| `organisation_removed_soon` | organisation | `remove_after` | never |

- **A newer message takes the place of an older one** with the same kind and subject: the older is cleared in the same step. So a period whose due date moved is in the bell once.
- **In the bell,** messages of the same kind, organisation and day are one line with their number, such as "Показания изменились после закрытия: 3 дома". `journals_due` and `readings_missing` are grouped by the day on which they were stored.
- A message is for whoever was a member when it was stored. Whoever joins later sees the month, not old messages.
- The payer's messages about their subscription belong to no organisation and lie in `payer_notification`; the bell shows both.
- The mails about work are stored with their organisation (`organisation_id`). When a membership ends, those that wait for this person and organisation are deleted in the same step, so nobody gets a mail about an organisation they have left. Mail that can't be sent is tried again after 1, 5, 15 and 60 minutes, then every 6 hours for 3 days, and is then `failed`. Nothing else waits for a mail.

### The reminder before the due day

`journals` decides it each morning, because it knows due days and sent journals:

1. The **due date** of a period is the first due day of a building on or after the period's last day. The period to 23 October with the due day 25 is due on 25 October, with the due day 5 on 5 November. If a month has no such day, its last day counts.
2. The **reminder date** is two days before the due date, but not before the period's last day, because until then nothing can be closed (D-32).
3. Every period whose reminder date is today or earlier, whose newest journal is not `sent` or `accepted`, and that has not been in such a mail yet, goes into the mail of today. So each period is named once, also after an outage.

A building without a due day has no reminder; its page says so.

## Texts

The bell shows the subject as one line. A mail has the subject, the text, one link, and at the end: "Это письмо отправил {product}. Письма о работе отключаются на странице «Участники»." The second sentence is only in mails about work. Links lead to the page named in the last column.

| Kind | Subject | Text | Link |
| --- | --- | --- | --- |
| `journals_due` | Скоро срок журналов: {n} дом \| {n} дома \| {n} домов | {address}, срок {date}: {state}. (one line for each; the state follows from the [group](../../interface/month.md#the-page-of-the-month): "нет показаний", "нужно решение", "можно закрыть", "ждёт прошлый месяц", "не отправлен", and "возвращён" for a returned one) | the month |
| `readings_missing` | Нет показаний за {month}: {n} дом \| {n} дома \| {n} домов | За период не пришло ни одного показания: {addresses}. Загрузите архив прибора. | the month |
| `correction_found` | Показания изменились после закрытия: {n} дом \| {n} дома \| {n} домов | {address}, {period}: пришли другие показания. Закройте период заново и передайте исправленный журнал. | the period, or the month |
| `journal_returned` | Поставщик вернул журнал: {address} | {period}. Причина: {reason}. | the period |
| `support_opened` | Открыт доступ для поддержки | {name} открывает доступ до {date}. Причина: {note}. Каждое действие видно в разделе «Поддержка». | the list of uses |
| `role_request` | {name} просит роль администратора | «{organisation}»: если никто из администраторов не откажет, {name} станет администратором {date}. Если вы согласны, ничего не делайте. | the page with the button, for administrators; the members |
| … given, refused, withdrawn | {given: {name} теперь администратор}{refused: {name} не получает роль администратора}{withdrawn: {name} больше не просит роль администратора} | «{organisation}». {given: За 14 дней никто не отказал.}{refused: Отказ: {administrator}.} | the members |
| `export_ready` | Выгрузка «{organisation}» готова | Её можно скачать до {date}. | the organisation |
| `organisation_removed_soon` | Данные «{organisation}» удаляются {date} | Организация закрыта {closed}. Через 30 дней все данные будут удалены навсегда. Скачайте то, что нужно сохранить. | the organisation |
| `subscription`, trial 7 days and 1 day before | Пробный период заканчивается {date} | Чтобы работать дальше, оплатите подписку. После {date} ещё 14 дней всё работает, потом останется только просмотр. | the subscription |
| … 14 and 3 days before, doesn't renew | Подписка заканчивается {date} | Автоматического продления нет. Оплатите новый срок, чтобы не прерываться. | the subscription |
| … 3 days before, renews | {date} подписка продлится: {amount} ₽ | {units}, {length}. Спишем с карты {card}. Изменить число или отключить продление можно до {date}, 10:00. | the subscription |
| … a charge failed | Не удалось продлить подписку | Банк отклонил оплату {amount} ₽ картой {card}. {next: Попробуем ещё раз {next}.}{last: Больше попыток не будет.} Можно оплатить другой картой. | the subscription |
| … overdue | Подписка не оплачена | Всё работает до {date}, потом останется только просмотр. {payer: Оплатите новый срок.}{administrator: Оплачивает {payer}. Организацию можно перевести на свою подписку.} | the subscription, or the organisation |
| … lapsed | Подписка закончилась | В «{organisations}» остался только просмотр. Данные не удаляются. | as above |
| … paid | Оплата получена: {amount} ₽ | {units}, оплачено до {date}. Чек появится на странице подписки, когда его сделает банк. | the subscription |
| … given up or taken over | «{organisation}» больше не в подписке {payer} | {given_up: До {date} всё работает. Переведите организацию на свою подписку.}{taken_over: Её оплачивает {name}.} | the organisation |

Mails that no message goes with:

| Mail | Subject | Text |
| --- | --- | --- |
| sign up | Завершите регистрацию | {name}, откройте ссылку и придумайте пароль. Ссылка действует 24 часа. Если вы не регистрировались, ничего не делайте. |
| sign up with a known address | У вас уже есть аккаунт | Кто-то ввёл этот адрес при регистрации. Аккаунт уже есть. Если вы забыли пароль, задайте новый по ссылке. |
| forgotten password | Новый пароль | Откройте ссылку, чтобы задать новый пароль. Она действует 1 час. Если вы этого не просили, ничего не делайте. |
| password changed | Пароль изменён | Пароль изменён {date} в {time}, на других устройствах вы вышли. Если это были не вы, задайте новый пароль по ссылке. |
| new address, to the new one | Подтвердите адрес | Откройте ссылку, чтобы входить с этим адресом. Она действует 24 часа. |
| new address, to the old one | Адрес для входа меняется | Новый адрес: {masked}. Если это были не вы, задайте новый пароль по ссылке. |
| new address that has an account | Этот адрес уже занят | Кто-то хотел указать этот адрес для своего аккаунта, но у него уже есть аккаунт. Ничего не изменилось. |
| invitation | {name} приглашает вас в «{organisation}» | Роль: {role}. Откройте ссылку, чтобы присоединиться. Она действует 7 дней. |
| [a letter from the head of the company](../../no-administrator.md#the-company-writes-to-us), to the old administrator | В «{organisation}» хотят назначить администратора | Руководитель компании написал нам, что вы больше не отвечаете, и просит назначить другого администратора. Если вы против, откройте ссылку и откажите до {date}. Если вы согласны, ничего не делайте. |

Roles are "администратор", "ведёт журналы", "только просмотр".
