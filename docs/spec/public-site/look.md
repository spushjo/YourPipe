# Look of the public pages

Summary: what has to impress, the first page scene by scene, the other pages, narrow windows and the dark theme, what moves, how far that may go, and how heavy a page may be.
Read this when: you draw a public page in `/screens`, or build one.

Whom the pages have to convince is in [Public pages](pages.md#whom-it-has-to-convince). All of this is my own choice, except where it names the owner.

## What has to impress

**The product itself.** The owner refused a first look with headlines of 88 px, blue grounds, sheets of paper and drawn houses, and asked for pages that are "clean, professional, impressive" and follow the design system, because "it would be strange to see difference between public facing site and dashboard" (28 December 2026). From that comes one rule: **a public page is made of the dashboard's own parts.**

- The bar, the grounds, the white surfaces, tables, marks, tabs, buttons, icons and colours are those of the product, from the same tokens and components. Whoever signs up finds what they have seen.
- What a public page may have besides is larger type, more air, and light blue as the ground of the first window and of the end. The list is in [Components](../../design/components.md#on-the-public-pages-only).
- Nothing is drawn for show: no illustration, no photograph, no paper, no pattern, no gradient. Where a picture is needed, it is a piece of the product that works, with one thing to see on it.
- Never a dense table. A picture has six rows at most, or one chart, or one sum.

DTF's name, logo and illustrations stay out (D-09).

## The first page, scene by scene

| Scene | What one sees | What it says | Shows |
| --- | --- | --- | --- |
| 1. A month that works | on light blue, which goes on from the bar, the headline in two lines, beside it one sentence and the button. Below them the page of the month of a made-up company, with the product's left column and six buildings | the whole product in one look, and one may touch it | C-05, C-07, C-08, C-10, C-13, C-17 |
| 2. How a month goes | at the left one white card with four numbered steps, a line between them; the open one has its sentence and a blue number. At the right a second card of the same height with this step's piece of the product | what one does, and what the platform does | C-05, C-06, C-07, C-10, C-13 to C-15 |
| 3. Three cards | 120 buildings in three groups with their numbers, the group that needs a decision open; one number with where it came from and who changed it; the letter before the due date | it works for 5 buildings and for 300; a number can be followed; no date is missed | C-16, C-17, C-19 |
| 4. Whom one trusts | four facts, each with an icon in the product's manner | the [fears of those who come](pages.md#whom-it-has-to-convince) | C-21 |
| 5. What it costs | the islands of the paying page: what is counted, how many, for how long. Beside them the sum | no "ask us" | C-20 |
| 6. Questions, and the button | five questions that open; the headline of the end on light blue | | C-01 |

**Scene 1 can be used.** It is the [page of the month](../interface/month.md#the-page-of-the-month) with its columns, marks and links. The primary button always names the next step, and "Загрузить архивы" beside it reads the files again from the start.

1. The six archives are read one after another. This plays once by itself when the page opens.
2. One building asks. "Проверить значения: 1 день" opens the [panel of the day](../interface/period.md#the-day) beside the table: the heat of 14 November stands ten times too high in a small chart. "Исправить" shows the fields "Q, тепло" with 1,84 and "Причина"; after "Сохранить" the point comes down to its neighbours, the panel closes, and the row says "вручную: 1". "Значение верное" keeps the value with a "Примечание". "Закрыть периоды: 5" and "Закрыть" in a row can be pressed before that too, and leave this building open.
3. When all six are closed, "Посмотреть PDF" shows the journal of ул. Садовая, 12 in a dialog, as large as the window allows.

It leaves out the tabs, because six rows fit under each other; the column "Дни", which is the same in all six; search and the supplier; ticking the rows and the dialog before closing; and in the panel the other values of the day, in whose place stands the chart, and its earlier values. In the product the link of a row leads to the [page of the period](../interface/period.md#the-page-of-a-period), where the panel opens. The PDF is downloaded there; only here it is shown. Nothing on it does what the product can't. As there, a correction needs a reason and a confirmed value a note, and what is missing or not between 0 and 20 is said below the field.

**The four steps of scene 2:**

| Step | Piece of the product | What one can press |
| --- | --- | --- |
| 1. Загрузите архивы | the field for files and five files, named as people name them, each with the building it has found; the fifth has a serial number that no meter has | "Выбрать файлы" reads them again, "Добавить прибор" makes the building |
| 2. Проверьте показания | three lines of another building's file that could not be read, each with its day, the reason, and the line with the wrong place underlined | "Загрузить исправленный файл": the three lines are read. "Ввести вручную" in a row does it for one: its reason gives way to the typed value with the mark "вручную", and the line of the file stays as it was |
| 3. Передайте журнал | the journal: its sum and state, and the whole [printed form](../modules/journals/form.md#what-stands-in-each-cell), small. Over its lower corner lies a cut-out large enough to read: the last three days, two of them marked "расчёт", and the total | "Отметить отправку"; "Посмотреть PDF" or the sheet itself opens the dialog |
| 4. Уточните последние дни | the heat of the last 14 days as the product's chart, the two estimated ones dashed, above it the sum and the state of the journal | "Загрузить показания": the two points move to what the meter later sent, the line becomes solid, the sum reads "69,47 → 69,37 Гкал", and the supplier needs a corrected journal. "Закрыть заново": it is ready, not sent |

What has been pressed in steps 2 to 4 can be taken back with the same button; where it says "Вернуть как было" it has no ground, because the product has no such button. The buttons inside the pictures are 34 px high like the product's, the one for the trial 48 px, because [no other has the same weight](pages.md#whom-it-has-to-convince).

A file of the visitor's own that is dropped on step 1 is neither opened nor read, because [that comes later](pages.md#later): one sentence says where it can be uploaded.

## The other pages

They follow the same rule, and [what we take from Google](practices.md). All have the head, the end and the foot of the first page; the section one is in is marked in the head. What stands on each is in [The pages behind the first](inner-pages.md).

## Narrow windows

- **From 1 000 px on** the arrangement is that of the table above. The content is 1 200 px wide at most, with 40 px at the sides; in a wider window only the grounds grow.
- **Below 1 200 px** the headline has 50 px instead of 58, and the columns move closer.
- **The journal in the dialog** is as wide as the dialog, but at least 768 px; in a narrower window it moves sideways.
- **In a window lower than 640 px** the headline has 46 px and less air around it, so that the page of the month begins in sight.
- **Below 1 000 px** everything is one column, scene 1 loses the left column, and the four steps of scene 2 stand open below each other, because there is no place beside them. Contents are folded into one row, and the form of the guide moves sideways.
- **Below 640 px** surfaces have corners of 16 px and a row of a table puts its values below each other. The button in the head stays, as "Попробовать".

## The dark theme

Everything follows DTF's dark colours by itself, because every colour is a token: the bar and the first window have `brand-header`, the page `background`, the surfaces `background-content`. Only the printed journal stays white, because it shows what is printed.

## Words that can always be read

The owner found words that could not be read (28 December 2026). Since then:

- **Contrast holds in every state:** at rest, under the pointer, pressed, with the keyboard on it, chosen; 4.5 to 1, from 24 px on 3 to 1. Grey text (`text-secondary`) stands on white surfaces only; on light blue and on the grey ground text has `text-primary`.
- **No word crosses an edge or leaves its field**, at every width from 1 000 px on.
- **What one presses and what it changes are in sight together** in a window of 1 100 by 480 px: a sum stands beside the button that changes it, and the panel of a day with its buttons is no higher than the table.
- **It is measured in the browser**, in both themes, with the pointer on every link and button.

## What moves on the first page

The owner found an early version clunky and distracting (28 December 2026). Hence:

1. **By itself only one thing moves, once:** the archives of scene 1 are read when the page opens. Nothing is bound to scrolling, and nothing appears because one scrolls.
2. **Everything else answers a press**, and only what was asked for changes.
3. **Straight, short and flat.** Nothing turns, bounces or flies.
4. **Numbers and text stand still.** They fade in at their place, and no digit runs, as in [Motion](../interface/motion.md#what-motion-is-for). The label of a button changes without motion.
5. **What changes keeps its room:** the button of scene 1 is as wide as its longest label, both cards of scene 2 as high as the highest step, whichever is open, and the table keeps its columns while the panel stands beside it.

| Name | What one sees | ms | Curve | Where |
| --- | --- | --- | --- | --- |
| `site-read` | the rows say "читается", then one after another what was found | starts after 900; 170 from row to row, each changes with `site-note` | | scene 1; the files of step 1, 150 apart |
| `site-panel` | the surface of the table becomes narrower from the right while its text stays, and the panel of the day fades in beside it; when it closes, it fades out, the surface grows back, and the covered columns fade in | 220, the panel 200 after 60 / 150, the columns 150 after 100 | `cubic-bezier(0.4, 0, 0.2, 1)`, the panel ease | scene 1 |
| `site-point` | the points of a chart move up or down to their new value, and the line follows | 320, in step 4 300 | ease-in-out | the panel of scene 1, step 4 |
| `site-close` | the rows get "журнал готов" one after another | 150 from row to row, each changes with `site-note` | | scene 1 |
| `site-step` | the room of the open step passes to the pressed one, so that only the titles between them move, and the two cards never change. The old sentence fades out, the new one in; the number turns blue; at the right the content changes as in `site-note` | 250, the sentence 150 / 200 after 50 | `cubic-bezier(0.4, 0, 0.2, 1)`, the sentence ease | scene 2 |
| `site-open` | what belongs to a question or a group is uncovered from above and pushes what is below it; the arrow turns, and the group that was open closes | 240 | `cubic-bezier(0.4, 0, 0.2, 1)` | scenes 3, 6; the contents of a text, when they are folded |
| `site-dialog` | the journal and the dark ground behind it fade in and out | 200 / 150 | ease | scene 1, step 3 |
| `site-note` | the old sentence, mark or button fades out where it stood, and the new one fades in at its place, as `replace` in the product | 150 after 100 / 150 | ease / ease-out | scenes 1, 2; the explanation of a column |
| `site-sum` | a new sum fades in; the old one is gone at once, so that two sums never lie on each other | 200 | ease | scenes 2, 5 |

A colour that changes, under the pointer or on what is chosen, is `tint` from [the product](../interface/motion.md#the-motions). At once change only the theme and the label of a button. A link inside a page scrolls there with the browser's own smooth scrolling.

How it is built:

- **The four steps** are one grid with a row for each title and each sentence. The rows of the sentences are `0fr`, that of the open step is `1fr`, and one transition of `grid-template-rows` moves them all. Two transitions would let the card grow and shrink on the way. The white ground belongs to the card, not to the open step: an earlier version gave each step its own, which came apart while it opened, and the owner refused it (30 December 2026). Google's page for Chrome, its Material and Telegram's web client do the same.
- **An answer and a group** are grids whose one row goes from `0fr` to `1fr`: the browser finds the height, no script measures it. An answer is a `<details>`, so that it works without script and is found by the browser's search. A browser without `::details-content` opens it at once.
- **The surface of the table** is cut from the right with `clip-path`, so that nothing in it is laid out anew; what lies under the panel can't be reached by keyboard.
- **The journal** stands in the HTML once, in a `<dialog>`; the script puts a copy into step 3 and scales both to their field with `zoom`.
- **Every state of a row of scene 1 is in the HTML**, and an attribute of the row says which one is shown. What stands there without script is the month after its archives were read.

## How far it may go

- **Everything in it is drawn by the browser:** HTML, SVG, CSS and at most one small script. No video, no pictures of people or buildings from a stock, no library for motion or 3D, nothing from another site.
- Tables are tables and text is text, so that they stay sharp, can be read aloud and are found by a search. The small journal in step 3 is a button for a screen reader, "Посмотреть PDF"; the one in the dialog is a table.
- The page is never held or moved against the hand that scrolls.
- **With less motion** (`prefers-reduced-motion`) every change happens at once, and everything can still be used.
- Everything one can press works by keyboard and by touch, and what it changes is said aloud.

## How heavy it may be

Measured on the CI machine with a phone's screen and a slow connection (1.6 Mbit/s, 150 ms, processor four times slower), for each page of the table:

| What | At most |
| --- | --- |
| Largest part of the first window drawn | 2.5 s |
| Layout moved by itself (CLS) | 0.05 |
| Longest time without an answer to a touch | 200 ms |
| Script, compressed | 60 KB on `/`, 25 KB elsewhere |
| Everything before one scrolls, compressed, fonts included | 300 KB on `/`, 200 KB elsewhere |

If a scene can't be had within that, the scene gets simpler, not the limit higher.
