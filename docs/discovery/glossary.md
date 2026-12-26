# Glossary

One name for each thing, in documents, code and database. The Russian words are what users read; the names on the right are proposals until `data-model.md` settles them. "Confirm" marks a meaning taken from context that the customer has not confirmed.

## The business

| Russian | Meaning | Name |
| --- | --- | --- |
| Пользователь | A person who signs in | user |
| Управляющая организация | A company that manages buildings | organisation |
| Участник | That a user belongs to an organisation, and their role there | membership |
| Подписка | What a user pays for; covers one or more organisations | subscription |
| Заказчик, клиент | The user who pays for a subscription. "Customer" in this folder means them; it is a word for talking to people, not for code. In the older ADRs read "organisation" (ADR-0007) | - |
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
| - | Наработка_2, Причина ненаработки_2, Vc | A second channel, perhaps make-up water; confirm | - | - |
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
| unit | What a subscription counts: a building or a meter (D-05) |

## Status codes seen

| Code | Meaning, to confirm |
| --- | --- |
| Ok | Normal operation |
| Vпод_min, Vобр_min | Flow in the supply or return pipe below the meter's minimum |
| Tпод_Тобр | Temperature difference too small, or return warmer than supply |
