# Glossary

One name for each thing, in documents, code and database. The Russian words are what users read; the names on the right are proposals until the specification settles them. "Confirm" marks a meaning taken from context that the customer has not confirmed.

## The business

| Russian | Meaning | Name |
| --- | --- | --- |
| Пользователь | A person who signs in | user |
| Управляющая организация | A company that manages buildings | organisation |
| Участник | That a user belongs to an organisation, and their role there | membership |
| Подписка | What a user pays for; covers one or more organisations | subscription |
| Заказчик, клиент | The user who pays for a subscription, on behalf of a named company (D-52). "Customer" in this folder means them; it is a word for talking to people, not for code. In the older ADRs read "organisation" (ADR-0007) | - |
| Администратор платформы | A user who works for us and keeps device profiles and journal templates; that opens no organisation | platform administrator |
| Дом, объект | The place that is heated | building |
| Узел учёта | The point where heat enters a building and is measured; it stays when the device is replaced | metering point |
| Теплосчётчик, тепловычислитель | The device; has a model and a serial number | meter |
| Теплоснабжающая организация | Who sells the heat and accepts the journal | heat supplier |
| Журнал учёта, отчёт о теплопотреблении | The monthly report for one metering point | journal |
| Отчётный период | The days one journal covers | period |
| Архив прибора, посуточный архив | What the meter stores and exports, one row per day | meter archive, daily reading |
| Показания на начало / на конец | Running totals at the edges of a period | opening reading, closing reading |
| Профиль прибора | The description that lets the platform read a model's files | device profile |
| Форма, шаблон журнала | The supplier's layout of a journal | journal template |
| Расчётное значение | A value entered for a day without readings, marked as such | estimate |
| Корректировка, перерасчёт | The settlement of a change to a printed number after the period was closed, such as a real reading in place of an estimate | correction |

## The form and the meter archive

| On the form | In the archive | Meaning | Unit | Name |
| --- | --- | --- | --- | --- |
| Сутки | Дата | The day a row describes; confirm whether it starts or ends at the time shown | - | day |
| Qот | Q1_под | Heat for heating | Gcal | heat |
| Qг | - | Heat for hot water; empty in the sample | Gcal | hot water heat |
| V1, V2 | V1_под, V1_обр | Volume in the supply and return pipe | m³ | supply volume, return volume |
| М1, М2 | - | Mass in the supply and return pipe; the sample shows the volume here | t | supply mass, return mass |
| t1, t2 | T1_под, T1_обр | Mean temperature in the supply and return pipe | °C | supply temperature, return temperature |
| dt | - | t1 − t2 | °C | temperature difference |
| Погрешность расходомеров | - | V1 − V2 | m³ | flow difference |
| Тш | Наработка | Hours of normal operation | h | hours worked |
| Тн | - | Hours of abnormal operation; always 0 in the sample | h | hours lost |
| НС | Причина ненаработки | Why the meter did not work normally | code | status code |
| Ти, ДС, V3, М3, t3 | - | Empty in the sample; confirm | - | - |
| - | Наработка_2, Причина ненаработки_2, Vc | A separate channel that counts water, with its own hours and codes; confirm which water | - | - |
| tхв | - | Temperature of cold water; empty in the sample | °C | cold water temperature |
| Qкорр, Qи, Траб, Тнш | - | Correction, measured heat, hours worked and hours lost in the formula of point 61 | - | correction, measured heat, hours worked, hours lost |

## From the architecture

Names the architecture uses that the tables above lack. Users have not seen them yet: the document that first shows one to them adds the Russian word.

| Name | Meaning |
| --- | --- |
| quantity | What is measured, such as heat, supply volume or cold water volume. The list ships with the program (ADR-0004) |
| import | One uploaded file and what became of it |
| statement | The frozen figures of a closed period. A journal is made from it and never computed again |
| supplier | Who accepts a journal, for heat or anything else; the heat supplier is one of them |
| unit | What a subscription counts: a building or a metering point, which people call a meter (D-05) |

## From the specification

| Russian | Meaning | Name |
| --- | --- | --- |
| День окончания периода | The day of the month on which a building's periods end | closing day |
| - | The day on which a period ends unless somebody moved its end: a closing day in a certain month | closing date |
| Срок сдачи | The day of the month on which the supplier wants the journal | due day |
| Причина потери часов | Why a meter lost more than an hour: the heat was off, or the meter failed | cause (`heat_off`, `meter_failed`) |
| Двусторонний акт | The paper on which both sides say why a meter lost hours; kept with the period (D-18) | act of failure |
| Прибор не работал | What a keeper says of a day without a line; it then counts like one with 0 hours worked | stood still |
| Расчёт поставщика | The heat the supplier calculated for days that weren't read (D-16) or on which the meter failed (D-42), with its document | supplier's heat |
| Проверка | A rule that finds suspicious readings; its severity is refuse, ask or note | check |
| Значение из файла | A file's value for a day that a person typed: waits for a choice | offer |
| Перерыв | Days between two meters that belong to no period | gap |
| - | What still keeps a period from being closed | blocker |
| Исправленный журнал | A further journal for a period whose journal was sent | corrected journal |
| Отметка | What a person records about a journal: sent, accepted, returned | mark |
| Старый журнал | A journal from before the platform, kept as a file | old journal |
| Доступ для поддержки | The time in which our support may look into an organisation | support access |
| Пояснения | The second sheet of a journal, which explains estimates, causes and changes | explanations |
| Приглашение | A link by mail with which a person joins an organisation in a role | invitation |
| История | Who changed what, when and why | record of changes |
| Код из приложения | What a platform administrator needs beside the password | second factor |
| - | A browser in which an account has signed in before; it has its own count of wrong passwords | known browser |
| Полная выгрузка | One file with everything of an organisation | full download |
| Оплаченный срок | What was paid for: a number of units from a first to a last day | term |
| Оплачено до | The last day of the last term | paid date |
| Модель прибора | What a profile is made for | device model |
| Образец | A file on which a profile is tried | sample |
| - | Which figures somebody saw before they closed a period, as one short text | fingerprint |
| Согласие | What a person agrees to before we store their name and email | consent |
| Оферта | The conditions a company accepts when its organisation is created, and again with each payment (D-53) | offer (`offer_version`); in the tables "offer" alone is the file's value above |
| Политика | What we store about people, why and how long | policy |
| - | The pages for whoever isn't signed in | public site |
| - | Programs that play the mail server and the bank for tests and the test server | stand-ins |

## From the research

Proposals from the research on [metering rules](../research/metering-rules.md), on [people and alternatives](../research/people-and-alternatives.md), on [readings](../research/readings-quality.md) and on [accounts and law](../research/accounts-and-law.md), until the specification settles them.

| Russian | Meaning | Name |
| --- | --- | --- |
| Общедомовой прибор учёта, ОДПУ | The meter, or all meters together, that measure a whole building's heat | building meter |
| Поверка | The official test that a device measures correctly; valid until a date, after which the device counts as failed | verification (`verified_on`, `verified_until`) |
| Межповерочный интервал | How long a verification of a device model is valid | verification interval |
| Пломба | What shows that nobody has opened the device | seal |
| Акт ввода в эксплуатацию, акт допуска | The paper from which on a unit's readings count | act of admission |
| Акт периодической проверки | The paper of the check before a heating season or after a repair | act of the yearly check |
| Нештатная ситуация, НС | Operation outside what the meter may measure, or none; `НС` on the form is its code | abnormal situation |
| Срок снятия показаний | The days on which housing law has the building meter read, the 23rd to the 25th | reading window |
| Норматив потребления | The heat per square metre that is billed when no meter counts | norm |
| Досчёт | Heat some suppliers add for the days from the reading to the end of the month | top-up |
| Диспетчеризация | Fetching the archives of meters through modems, as a service or a program | remote reading |
| Обслуживающая организация, сервисная компания | Who looks after metering units for others and often hands in their journals | service company |
| Небаланс масс | Supply mass minus return mass, in per cent of the supply mass | mass balance |
| Закрытая, открытая система | Whether all water returns to the supplier, or people draw hot water from the heating pipes. It decides how a meter computes heat | closed system, open system |
| Тепловой ввод, ТВ1, ТВ2 | One of several measurements inside a meter, such as heating and hot water, each with its own pipes | heat input |
| Время отсутствия счёта, ВОС | Hours in which the meter counted no heat; beside ВНР, the hours worked | hours without counting |
| Договорное значение, подстановка | A constant that a meter uses in place of a sensor that is out of range | substituted value |
| Реквизиты плательщика | The company or sole trader that pays: name, INN, KPP, address; kept with each payment as they were that day | payer's details |
| Поручение на обработку персональных данных | The part of the offer by which a company lets us process data about its people | processing instruction |
| УПД, закрывающие документы | What the customer's bookkeeping needs to show that a service was given | closing document |
| Закрывающий чек, зачёт предоплаты | The second receipt, when a prepaid term has been delivered | closing receipt |
| Акт об уничтожении, выгрузка из журнала | What proves that data about a person was erased; kept for 3 years | proof of erasure |

## From the decisions of 30 December 2026

| Russian | Meaning | Name |
| --- | --- | --- |
| Полный день | A day with flow and 24 hours worked; only such days feed an estimate | full day |
| Перерасчёт за прошлый период | The line in a journal that settles an estimate of an earlier one (D-41). "Correction" stays the word for a corrected journal | settlement |
| Распределено | A day whose value is its share of a sum that was measured (D-43, D-47); not an estimate | spread |
| Снимается вручную | A meter whose readings somebody writes down once a month (D-47) | manual reading |
| Горячее водоснабжение, ГВС | Hot water with its own pipes and its own heat input (D-45) | hot water |
| Температура холодной воды, tх | The one an open system's meter computes heat with; often a constant set in it (D-45) | cold water temperature |
| Повторены последние дни | The other way to estimate: the last full days once more, in their order (D-16) | repeated days |
| Образец | A meter's file that a keeper hands to us so that its model gets a profile | sample |
| Нет расхода | A day on which no water flowed, whatever hours the meter reports (D-34) | no flow |
| Заметка | A line on a period for colleagues; never printed (D-48) | note |
| Загрузка | The files one person hands over in one go, kept with their result (D-48) | upload |
| Срок журнала | The day by which the journal of one period has to be with the supplier: the first due day on or after its last day | due date |
| Письмо о работе | The one mail a morning that names what needs the keepers | mail about work |

## From the decisions of 31 December 2026

| Russian | Meaning | Name |
| --- | --- | --- |
| Счёт | What a company pays by bank transfer (D-27) | invoice |
| Запрос роли администратора | A member asks for the role because no administrator answers; silence for 14 days means yes (D-58) | role request |
| Письмо руководителя | The signed letter on which we invite a new administrator, if the only member of an organisation is gone (D-59) | head's letter |
| Передача дома | A building moves to another organisation with its history (D-29) | handover |
| Дата показаний на начало | The last day the old journal or the old device answers for; the first period starts the day after (D-35) | opening day |
| Реестр поверок, «Аршин» | The state's list of verified devices, which the platform may ask (D-46) | register |
| Запасной сервер | The second machine, always rented, on which backups are rehearsed and which can take over (D-54) | spare server |
| - | What one needs to restore everything without the first server (D-54) | rescue kit |

## From the specification of paying and leaving

| Russian | Meaning | Name |
| --- | --- | --- |
| Пробный период | The free time of D-26, for one building | trial |
| Плательщик | The user whose subscription it is; pays for a named company (D-52) | payer |
| Только просмотр | What is left when nobody has paid and the days after are over (D-23) | reading only; the state is `lapsed`, that of the days before `overdue` |
| Заблокирован | A building beyond the paid number: read-only (D-37) | locked |
| Перевести на мою подписку | An administrator puts an organisation under their own subscription (D-36) | takeover |
| Запрос счёта | What a payer sends to get an invoice, with its price | invoice request |
| Возврат | Money for the days of a paid year that weren't used (D-28) | refund |

## From the specification of operations

| Russian | Meaning | Name |
| --- | --- | --- |
| Дни сдачи | The 20th to the 27th of a month, in which nothing of ours changes and no subscription ends (D-23) | due days |
| - | A made-up archive that production turns into a journal every 15 minutes, to see that it can | probe |
| Репетиция восстановления | The monthly restoring on the spare server, from the kit alone | rehearsal |
| Утренняя сводка | The one silent message each morning with everything that needn't wake anybody | list of the morning |

## From the second supplier's form

| Russian | Meaning | Name |
| --- | --- | --- |
| Посуточная с нарастанием | The running total at the end of a day, as the form prints it for every day | running total |
| Тепловая энергия, MWh | Heat in the unit of the display; ÷ 1.163 gives Gcal (D-60) | heat in MWh |
| м.куб/ч, under the heading `Объем теплоносителя` | How much water flows in an hour. The form calls it volume and calls the volume `Расход`; go by the unit | flow rate |
| Абонент | Who buys the heat; on this form the managing company | organisation |

## Status codes seen

| Code | Meaning, to confirm |
| --- | --- |
| Ok | Normal operation |
| Vпод_min, Vобр_min | Flow in the supply or return pipe below the meter's minimum |
| Tпод_Тобр | Temperature difference too small, or return warmer than supply |
