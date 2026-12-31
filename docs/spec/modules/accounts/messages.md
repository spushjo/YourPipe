# Messages and mail

Summary: messages about payment, support, a new administrator and data that will be removed, and the texts of all mails that aren't about work.
Read this when: you write `first-day` or `paying-and-leaving`, or build one of these mails before that.

How messages work and the mail about work are in [What people are told unasked](../../told-unasked.md). All wording is my own choice; [how the product speaks](../../working-pages.md#how-it-speaks) holds here too.

## What people are told

Texts are in [Texts](#texts).

| Kind | When | To |
| --- | --- | --- |
| `support_opened` | access was opened | administrators |
| `role_request` | a member [asks for the administrator's role](../../no-administrator.md#members-ask-for-the-role); it ended, and how. Mails on days 1, 7 and 13 to administrators only | all members |
| `subscription` | see [Reminders](payment.md#reminders-and-retries) | the payer; the administrators when it is overdue, lapsed, given up or taken over |
| `export_ready` | the full download can be fetched | who asked |
| `organisation_removed_soon` | 30 days before the data is deleted | the administrators who remain |

Messages about a subscription go out at 10:00 in its time zone.

- **What a message is about** (`subject_id`) and its `day`, which together with the kind make it unique, so that news delivered twice makes one message:

| Kind | Subject | Day | Gone when |
| --- | --- | --- | --- |
| `support_opened` | access | its first day | the access ended |
| `role_request` | request | the day of the news | the next news of the same request; its end after 30 days |
| `subscription` | subscription, for the payer; organisation, for administrators | the day of the news | the next news of the same subject, or it is paid: for the payer with the payment, for administrators by the news `covered` |
| `export_ready` | export | the day it was ready | the file is deleted |
| `organisation_removed_soon` | organisation | `remove_after` | never |

- The payer's messages about their subscription belong to no organisation and lie in `payer_notification`; the bell shows both.

## Texts

The bell shows the subject as one line. A mail has the subject, the text, one link, and at the end: "Это письмо отправил {product}." Links lead to the page named in the last column.

| Kind | Subject | Text | Link |
| --- | --- | --- | --- |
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
