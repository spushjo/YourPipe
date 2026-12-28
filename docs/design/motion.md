# Motion to play

Summary: the boards on which the motion of the product can be played, and what is made up on them.
Read this when: you build something that moves and want to see it first.

What moves, how fast and in which order is decided in [Motion](../spec/interface/motion.md). On the page [Motion](https://claude.ai/artifact/2VFaVANL4bJ4MpuswTVqLe#page-motion) of the design it can be played on the approved screens. Press the small triangle above a board, and the board reacts to clicks; then "Play" inside it runs the whole scene, "5× slower" shows how it is made, and most of what one would click there can be clicked. Nothing starts by itself. There are no pictures of these boards here, because a still picture shows nothing of them.

| Board | Plays |
| --- | --- |
| [Opening a day](https://claude.ai/artifact/2VFaVANL4bJ4MpuswTVqLe#artboard-MotionDay) | the row stays under the pointer, the panel comes, a value taken from the file is lit in both places, four days further by key, closing |
| [The last obstacle, closing, the journal](https://claude.ai/artifact/2VFaVANL4bJ4MpuswTVqLe#artboard-MotionClose) | the tick and the ring, the dialog, the journal being made and ready, the notice |
| [Months, groups, closing several](https://claude.ai/artifact/2VFaVANL4bJ4MpuswTVqLe#artboard-MotionMonth) | the arrows, the line of the tabs, the bar for ticked rows, six periods closed one after another, the rows that leave |
| [Dropping files](https://claude.ai/artifact/2VFaVANL4bJ4MpuswTVqLe#artboard-MotionFiles) | the edge, three new files from upload to result, the number beside "Файлы". A file of your own can be dragged over it; it goes nowhere |
| [Every movement by its name](https://claude.ai/artifact/2VFaVANL4bJ4MpuswTVqLe#artboard-MotionParts) | each entry of the table in [Motion](../spec/interface/motion.md) by itself |
| [On a phone](https://claude.ai/artifact/2VFaVANL4bJ4MpuswTVqLe#artboard-MotionPhone) | the bar at the bottom, a dialog from the lower edge |

Made up for them: a check on 14 October as the last obstacle, three file names, the pauses of the server (0.9 s for closing, 2.4 s for the journal). The arrows of the month change only its name, and after "Взять из файла" the sentence about the correction keeps its old figure.

## Measured

On 28 December 2026 in Chromium, on the board of the day, a period of 28 days: opening and closing a day never held up a frame for more than 17 ms, and on a processor slowed down four times for 50 ms. With the page scrolled by 200, 420 and 900 px, the clicked row stood at the same pixel before and after.
