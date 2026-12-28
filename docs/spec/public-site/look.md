# Look of the public pages

Summary: what has to impress, the first page scene by scene, how far motion and pictures may go, and how heavy a page may be.
Read this when: you draw a public page in `/screens`, or build one.

Whom the pages have to convince is in [Public pages](pages.md#whom-it-has-to-convince). All of this is my own choice.

## What has to impress

The look grows out of the product's: DTF's colours, type and calm surfaces (D-08), and none of DTF's name, logo or illustrations (D-09). What is new is scale: type up to 88 px, one idea to a screen, and one strong picture that moves because it explains something. The subject itself is the show: **a file of raw lines becomes a signed sheet, and a heap of files finds its buildings by itself.** `/screens` draws it, and the owner approves the pictures and the motion before anything is built.

## The first page, scene by scene

| Scene | What one sees | What it says | Shows |
| --- | --- | --- | --- |
| 1. From the file to the journal | the whole window. On blue the headline in two lines, below it at the left one sentence and the button. At the right lines of a meter's file fly one after another into the rows of the journal, a real sheet that lies slightly turned in space. Two rows at the end get no line: they fill in grey italics, and the mark "расчёт" is set on them | the whole product in five seconds | C-05, C-10, C-13 |
| 2. A heap of files | a street of seven houses. One is in full colour with lit windows, five are pale, of the seventh there is only a dashed outline. Above them lie six files as sheets, named as people name them ("Новый файл.xls", "1.csv"), each with the serial number that is inside. One picks a sheet up and drops it anywhere: it flies to the house with that number, and the house fills with colour from the ground up. The sheet whose number no meter has goes to the outline, which asks | one uploads everything at once and sorts nothing, and what isn't known is asked, not guessed | C-05, C-06 |
| 3. The meter's days came later | the two estimated days beside the real ones, with a handle to drag between the sent journal and the corrected one; the figures that change are marked | what happens in the month after, which Excel hides | C-15 |
| 4. All buildings at once | some hundred small sheets lie in a heap and sort themselves into three piles, "Нужно решение", "Ждут показаний", "Готово", as high as their numbers | it works for 5 buildings and for 300 | C-17 |
| 5. What it costs | the prices as they are set, buildings and meters, month and year, and a field for the number of buildings with the sum | no "ask us" | C-20 |
| 6. Whom one trusts | four facts with their reasons: data in Russia, what was sent never changes, everything can be downloaded at any time, who sells it | the [fears of those who come](pages.md#whom-it-has-to-convince) | C-21 |
| 7. Questions, and the button | five questions that open; the headline of the end | | C-01 |

The owner put this page together on 28 December 2026 from two proposals, scene by scene. Scene 2 replaced one in which a visitor asked a number of the journal where it came from: the owner wanted neither version of it. That C-16 exists is said at `/vozmozhnosti/`.

In scene 2 a press, Enter or the space bar does the same as dragging, and one button throws all that are left. The outline then offers "Добавить прибор", and pressing it builds the house. A file of the visitor's own that is dropped there is neither opened nor read, because [that comes later](pages.md#later): one sentence says where it can be uploaded.

In scene 3 the edge comes to rest in two places only: right of the days, so that every figure and mark beside them is the corrected journal's, or before a strip of the other sheet, so that all of them are the sent one's. Half-way a row would show the sent volume beside the corrected mass, which never stood in any journal. The corrected side shows below each new figure the one that was sent, struck through, and "расчёт" in the same way.

The sheet of scene 1 is the [printed form](../modules/journals/form.md#what-stands-in-each-cell) made shorter: its head, the columns with figures except V1 − V2, for which it is too narrow, the totals and one signature. The whole form is at `/zhurnal-ucheta-tepla/`.

"Бросить все" is a lighter button than "Попробовать бесплатно", because [no other has the same weight](pages.md#whom-it-has-to-convince).

Other pages use one scene of these at most and are otherwise made of text, tables and drawings of the form. `/vozmozhnosti/` follows one month along a line; `/zhurnal-ucheta-tepla/` has the form with every column explained at a touch.

## How far it may go

- **Everything in it is drawn by the browser:** HTML, SVG, CSS and at most one small script. No video, no pictures of people or buildings from a stock, no library for motion or 3D, nothing from another site.
- The sheet is real text in a real table, so that it stays sharp, can be read aloud and is found by a search.
- Motion runs over `transform`, `opacity` and `clip-path` only. Where it follows scrolling, it uses the browser's own scroll timelines (`animation-timeline`), in `@supports`; a browser without them shows the end state. The page is never held or moved against the hand that scrolls.
- The rules of [Motion](../interface/motion.md) are for the working pages. What a public page moves has names, times and curves of its own in the same tokens file, under `site-`, and `/screens` writes them into this document.
- **With less motion** (`prefers-reduced-motion`) every scene shows its end state at once, and scenes 2 and 3 can still be used.
- Scene 2 and 3 work by keyboard and by touch, and say aloud what they show.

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
