# Motion to play

Summary: every motion of the product with its time and curve, the boards on which it can be played, and what is made up on them.
Read this when: you build something that moves and want to see it first.

What motion is for, and what must never move, is in [Working pages](../spec/working-pages.md#motion). On the page [Motion](https://claude.ai/artifact/2VFaVANL4bJ4MpuswTVqLe#page-motion) of the design it can be played on the approved screens. Press the small triangle above a board, and the board reacts to clicks; then "Play" inside it runs the whole scene, "5× slower" shows how it is made, and most of what one would click there can be clicked. Nothing starts by itself. There are no pictures of these boards here, because a still picture shows nothing of them.

| Board | Plays |
| --- | --- |
| [Opening a day](https://claude.ai/artifact/2VFaVANL4bJ4MpuswTVqLe#artboard-MotionDay) | on November: the row stays under the pointer, the panel comes, a value taken from the file is lit in the day, the sum and the heat, four days further by key, the line for October opens in the same panel, closing |
| [The last obstacle, closing, the journal](https://claude.ai/artifact/2VFaVANL4bJ4MpuswTVqLe#artboard-MotionClose) | the tick and the ring, the dialog, the journal being made and ready, the notice |
| [Months, groups, closing several](https://claude.ai/artifact/2VFaVANL4bJ4MpuswTVqLe#artboard-MotionMonth) | the arrows, the line of the tabs, the bar for ticked rows, six periods closed one after another, the rows that leave |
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
| `line` | the line below the tabs slides to the chosen one and takes its width | 200 | ease | all tabs |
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

Into the panel when a day opens, and back to its row when it closes. What one pressed may be gone by then: after "Взять из файла" its button is, and Escape still has to close the day.

## Measured

On 28 December 2026 in Chromium, on the board of the day, a period of 28 days: opening and closing a day never held up a frame for more than 17 ms, and on a processor slowed down four times for 50 ms. With the page scrolled by 200, 420 and 900 px, the clicked row stood at the same pixel before and after. On 30 December the same held for November, 31 days, in a Chromium window of 1 100 by 530: opening and closing dropped no frame, closing a period dropped two, the longest 49 ms.
