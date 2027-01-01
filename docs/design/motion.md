# Motion to play

Summary: every motion of the product with its time and curve, the boards on which it can be played, and what is made up on them.
Read this when: you build something that moves and want to see it first.

What motion is for, and what must never move, is in [Working pages](../spec/pages/working-pages.md#motion). On the page [Motion](https://claude.ai/artifact/2VFaVANL4bJ4MpuswTVqLe#page-motion) of the design it can be played on the approved screens. Press the small triangle above a board, and the board reacts to clicks; then "Play" inside it runs the whole scene, "5× slower" shows how it is made, and most of what one would click there can be clicked. Nothing starts by itself. There are no pictures of these boards here, because a still picture shows nothing of them.

| Board | Plays |
| --- | --- |
| [Opening a day](https://claude.ai/artifact/2VFaVANL4bJ4MpuswTVqLe#artboard-MotionDay) | on November: the row stays under the pointer, the panel comes, a value taken from the file is lit in the day, the sum and the heat, the questions that count down and pass on the filled button, four days further by key, the line for October opens in the same panel, closing |
| [The last obstacle, closing, the journal](https://claude.ai/artifact/2VFaVANL4bJ4MpuswTVqLe#artboard-MotionClose) | the tick and the ring, the dialog, the journal being made and ready, the notice |
| [Months, groups, closing several](https://claude.ai/artifact/2VFaVANL4bJ4MpuswTVqLe#artboard-MotionMonth) | the arrows, the groups beside the rows, the bar for ticked rows, 31 periods closed one after another, the rows that leave |
| [Dropping files](https://claude.ai/artifact/2VFaVANL4bJ4MpuswTVqLe#artboard-MotionFiles) | the edge, three new files from upload to result, the number beside "Файлы". A file of your own can be dragged over it; it goes nowhere |
| [Every movement by its name](https://claude.ai/artifact/2VFaVANL4bJ4MpuswTVqLe#artboard-MotionParts) | each entry of [the table](#the-motions) by itself |
| [On a phone](https://claude.ai/artifact/2VFaVANL4bJ4MpuswTVqLe#artboard-MotionPhone) | the bar at the bottom, a dialog from the lower edge |

Made up for them: a check on 14 October as the last obstacle, V1 of 285,80 typed for 3 November, three file names, the pauses of the server (0.9 s for closing, 2.4 s for the journal). The arrows of the month change only its name.

## The motions

A part uses one of these by name; no page has a time or a curve of its own. "Out" is the curve `cubic-bezier(0.22, 1, 0.36, 1)`: quick at first, then settling. Where the times come from is in [Where we leave DTF](departures.md#motion).

| Name | What one sees | ms, coming / leaving | Curve | For |
| --- | --- | --- | --- | --- |
| `fade` | appears and disappears in its place | 200 / 150 | ease | a page that loads, the darkened page behind a dialog or the search, a single row, the edge while files are dragged |
| `replace` | the old one fades out where it stood, the new one fades in at its place; together 250 | 150 after 100 / 150 | ease | what gives way to something else: a page, a group, a table, a sentence |
| `menu` | grows from 96 % out of the corner beside its button, with a fade | 180 / 150 | Out | menus, selects, the calendar, the messages of the bell |
| `dialog` | grows from 90 %, leaves towards 96 %, with a fade | 150 / 150 | ease | dialogs, from 640 px on |
| `sheet` | comes up from the lower edge by its own height | 150 / 150 | ease | dialogs below 640 px, and with them the day |
| `panel` | comes 32 px from the right with a fade, leaves the same way | 250 / 150 | Out / ease | the day beside the table |
| `unfold` | grows from no height, its content 6 px from above, with a fade; leaves the same way back | 180 / 180 | Out | what is only missing, earlier values, the text of an error under a field, strips |
| `notice` | comes 16 px from below with a fade, leaves 8 px downwards | 180 / 150 | Out / ease | the short notice at the bottom |
| `bar` | comes up from the lower edge, leaves with a fade | 250 / 150 | `cubic-bezier(0.27, 1.01, 0.53, 1.01)` / ease | the bar for ticked rows |
| `tint` | a colour changes | 150 | linear | pointer over it, pressed, chosen, the border of a field, an inactive button that becomes active |
| `press` | shrinks to 98 % and back | 150 | ease-out | an item of a menu |
| `turn` | the arrow turns by half | 180 | Out | beside everything that unfolds |
| `line` | the line below the tabs slides to the chosen one and takes its width | 200 | ease | all tabs; the groups of the month have no line, they change with `tint` |
| `shift` | as `replace`, but the new content comes 24 px from the side one goes to | 150 after 100 / 150 | Out / ease | the arrows for the month, the period and the calendar's month |
| `move` | a part glides from its old place to its new one | 200 | Out | rows after one has gone or come between them |
| `swap` | the old sign shrinks to a quarter and blurs by 2 px, the new one grows in the same place | 250 | ease-in-out | a sign of state: waits, runs, done, failed |
| `draw` | the line of a tick is drawn from its beginning | 400 | Out | the tick of something done, together with `swap` |
| `ring` | a ring leaves the sign and fades at twice its size | 400 | ease | once: the last obstacle of a period is gone |
| `pop` | the number grows to 140 % and settles | 250 | ease-in | the number of the bell and beside "Файлы", when it rises; they don't use `digit` |
| `digit` | only the digits that differ change: old one 10 px out, new one 10 px in, downwards if the number rises | 200 | ease-out | counts in tabs, in the strip of uploaded files and in the bar for ticked rows |
| `highlight` | the background stands in `accent-subtle` for 800 ms, then fades | 2 000 | linear | a number that changed |
| `progress` | the bar grows to its new length | 200 | linear | upload, closing several periods |
| `spin` | a sign turns, once in the time given | 500, loop | linear | a button or a state that waits for the server |
| `skeleton` | the grey outline goes to half its opacity, then back in the same time | 1 000, loop | linear | a page that loads |
| `tab` | the sign one tapped goes from 86 % over 118 % to its size | 300 | `cubic-bezier(0.72, -0.22, 0.23, 0.78)` for each half | the bar at the bottom, on a phone |
| `tab-bar` | that bar goes from 98 % over 103.4 % to its size | 300 | `cubic-bezier(0.48, -0.27, 0.43, 1.15)` for each half | with `tab` |
| `ripple` | a circle at the finger, 7 % opaque, spreads and fades | 450 | ease-out | with `tab` |

At once change only reported numbers, which `highlight` then lights, the theme, a list one filters, the next day in an open panel, and what one presses again before it has settled.

## Where the focus goes

Into the panel when a day opens, and back to its row when it closes; the rest is in [Panel of a day](behaviour.md#panel-of-a-day). What one pressed may be gone by then: after "Взять из файла" its button is, and Escape still has to close the day.

## Measured

On 28 December 2026 in Chromium, on the board of the day, a period of 28 days: opening and closing a day never held up a frame for more than 17 ms, and on a processor slowed down four times for 50 ms. With the page scrolled by 200, 420 and 900 px, the clicked row stood at the same pixel before and after. On 30 December the same held for November, 31 days, in a Chromium window of 1 100 by 530: opening and closing dropped no frame, closing a period dropped two, the longest 49 ms.

## The public pages

They can be played on [the boards of the site](screens/public-site/README.md).

The owner found an early version clunky and distracting (28 December 2026). Hence:

1. **By itself only one thing moves, once:** the archives of scene 1 are read when the page opens. Nothing is bound to scrolling, and nothing appears because one scrolls.
2. **Everything else answers a press**, and only what was asked for changes.
3. **Straight, short and flat.** Nothing turns, bounces or flies.
4. **Numbers and text stand still.** They fade in at their place, and no digit runs, as in [the product](../spec/pages/working-pages.md#motion). The label of a button changes without motion.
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

A colour that changes, under the pointer or on what is chosen, is `tint` from [the product](#the-motions). At once change only the theme and the label of a button. A link inside a page scrolls there with the browser's own smooth scrolling.

How the design builds it:

- **The four steps** are one grid with a row for each title and each sentence. The rows of the sentences are `0fr`, that of the open step is `1fr`, and one transition of `grid-template-rows` moves them all. Two transitions would let the card grow and shrink on the way. The white ground belongs to the card, not to the open step: an earlier version gave each step its own, which came apart while it opened, and the owner refused it (30 December 2026). Google's page for Chrome, its Material and Telegram's web client do the same.
- **An answer and a group** are grids whose one row goes from `0fr` to `1fr`: the browser finds the height, no script measures it. An answer is a `<details>`, so that it works without script and is found by the browser's search. A browser without `::details-content` opens it at once.
- **The surface of the table** is cut from the right with `clip-path`, so that nothing in it is laid out anew; what lies under the panel can't be reached by keyboard.
- **The journal** stands in the HTML once, in a `<dialog>`; the script puts a copy into step 3 and scales both to their field with `zoom`.
- **Every state of a row of scene 1 is in the HTML**, and an attribute of the row says which one is shown. What stands there without script is the month after its archives were read.
