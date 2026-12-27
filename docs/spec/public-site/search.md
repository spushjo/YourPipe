# Search engines

Summary: how search engines find and read the public pages, and the title and description of each.
Read this when: you add or change a public page, its head or its address, or touch `robots.txt` or the sitemap.

All of this is my own choice.

## What every page needs

- **The first answer holds everything:** text, headings, links, title, description. A page without a script is the page.
- **Head of each page:** `title` up to 60 characters and `description` up to 160, both from the [texts](texts.md) and different on every page; `link rel="canonical"` with the full address; `lang="ru"`; OpenGraph with title, description and a picture of 1200 × 630 with the page's headline ([how it is made](../../adr/0011-public-pages-as-finished-html.md#decision)); the marks for search engines of the [table of pages](pages.md#pages) as JSON-LD, which hold nothing that isn't visible on the page.
- **One `h1`**, and headings in their order. Each article answers its question in the first paragraph, and links to the guide, to two other articles, and to the capability that solves it.
- **`sitemap.xml`** lists the pages marked "yes" with the day of their last change, which stands in the page's source and is changed with its text.
- **`robots.txt`** allows everything but `/api/`, `/internal/` and `/link`, and names the sitemap. The product's own pages are not forbidden there but answered with `X-Robots-Tag: noindex`: a page that must not be read can't say that it shouldn't be listed.
- **The test server and every other installation** set `SITE_INDEXED=no`: `robots.txt` forbids everything, and each answer has `noindex`.
- One address for each page: `http` leads to `https`, `www.` to the name without it, a missing `/` at the end to the one with it. An unknown address answers 404 and not the first page.
- **Yandex Webmaster and Google Search Console** know the site by a file that the owner gets there; its name and content are settings (`SITE_PROOFS`). After a release the script [tells](../operations/releasing.md#releasing-a-version) Yandex and Bing the changed addresses by IndexNow.
- **Which words people search** has to be looked up in Yandex Wordstat before the texts are final. Nobody has done it yet: the words in the texts are those of the evidence ("журнал учёта тепловой энергии", "теплосчётчик", "архив", "пункт 61", "передать показания"). It is a step of the feature that builds each page, with an account the owner has.

## Title and description

| Page | `title` | `description` |
| --- | --- | --- |
| `/` | Журнал учёта тепла из архива теплосчётчика — {product} | Загрузите архив теплосчётчика и получите журнал учёта тепловой энергии в PDF и Excel. Видно, откуда каждое число. 30 дней бесплатно. |
| `/vozmozhnosti/` | Возможности: от архива прибора до журнала — {product} | Как проходит месяц: загрузка архивов, проверка показаний, расчёт пропущенных дней, закрытие периода, журнал и исправления после отправки. |
| `/ceny/` | Цены за дом или прибор — {product} | Подписка по числу домов или приборов, на месяц или на год. Первый дом 30 дней бесплатно, без карты. Оплата картой или по счёту. |
| `/pribory/` | Какие теплосчётчики поддерживаются — {product} | Модели приборов, архивы которых читаются, форматы CSV, XLS и XLSX, и как подключить новую модель. |
| `/pribory/elf-03/` | Эльф-03: архив и журнал учёта тепла — {product} | Что есть в посуточном архиве теплосчётчика Эльф-03, что означают его столбцы и коды и как сделать из него журнал учёта. |
| `/zhurnal-ucheta-tepla/` | Журнал учёта тепловой энергии: как заполнить | Разбираем форму по столбцам: Тш, Тн, V1, М1, t1, Qот. Откуда берётся каждое число и где чаще всего ошибаются. |
| `/spravka/` | Справка по учёту тепла в доме — {product} | Короткие ответы: дни без показаний, пункт 61 методики, кубометры и тонны, средняя температура, замена теплосчётчика. |
| `/spravka/net-pokazaniy/` | Нет показаний теплосчётчика за последние дни | Архив сняли раньше конца периода. Как посчитать эти дни, как отметить их в журнале и что делать, когда показания придут. |
| `/spravka/punkt-61/` | Пункт 61 методики: корректировка тепла | Когда потерянные часы добавляют тепло, а когда нет. Формула из журнала учёта и расчёт на примере. |
| `/spravka/kuby-i-tonny/` | Кубометры и тонны в журнале учёта тепла | Прибор считает объём, а в форме стоит масса. Почему это не одно и то же и как перевести м³ в тонны. |
| `/spravka/srednyaya-temperatura/` | Средняя температура за месяц в журнале | Почему пустые строки и дни простоя портят среднюю, какие дни берём мы и о чём спросить поставщика. |
| `/spravka/zamena-pribora/` | Замена или сброс теплосчётчика среди месяца | Что записать, чтобы журнал сошёлся: последний день старого прибора, показания на начало, дни без учёта. |
| `/kontakty/` | Контакты — {product} | Кто оказывает услугу, реквизиты, почта и телефон поддержки. |
| `/oferta/` | Публичная оферта — {product} | Условия, на которых оказывается услуга, оплата и возврат. |
| `/politika/` | Политика обработки персональных данных — {product} | Какие данные мы храним, зачем, где и как долго. |
| `/soglasie/` | Согласие на обработку персональных данных — {product} | Текст согласия, которое даётся при регистрации. |
| `/404.html` | Страница не найдена — {product} | |

A `title` has at most 60 characters. The name of the product has at most 15 ([setting](../operations/settings.md#on-the-server)), so the words before it have at most 42. The titles without a name in the table stay without one.
