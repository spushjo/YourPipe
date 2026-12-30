# Motion of whole actions

Summary: the order of the steps where several parts move together: opening a day, closing one or many periods, files that arrive, and a table with every other place that moves.
Read this when: you build one of these actions, or look up what moves on a page.

The single motions, their times and their sources are in [Motion](motion.md).

## Opening a day

The most frequent step of all, dozens of times for one building. It is a click on a row of [the table of days](period.md#the-table-of-days).

| At | Happens |
| --- | --- |
| 0 | The row is marked as the open one. The table and its totals have their narrow form in one step, their content changes with `replace`; columns never slide. The chart gives up its room at once and fades out behind what moves there. The page is scrolled by exactly what that takes, so that the row stays under the pointer. The panel comes with `panel` |
| 250 | everything stands |

- **The row stays under the pointer** on opening and on closing, to the pixel, as far as the page can scroll. At the very top or end it can't scroll enough: there table and totals take their new place at once and glide the missing distance with `move`. The other way, a page with empty room above it, would look like a fault.
- **The next day,** by arrow, button or click on another row: the panel's content and the marked row change at once, without motion. Somebody who holds the arrow key passes ten days in a second, and the names of the values, the same for every day, would flicker. The table scrolls, without motion, only as far as the row needs to be in view, and never under the fixed head. On the first and the last day the arrow does nothing.
- **Closing:** the panel leaves with `panel` while the table already has its wide form, with `replace`. The chart is back with `fade` if it was there before.
- **An action in the panel** (cause named, value corrected, one of two values chosen) changes panel and table at the same moment. The changed numbers are lit in both. The part of the panel that is settled leaves with `unfold`, the marks in the row leave with `fade`, and the row keeps its height until the panel is closed.
- **Below 925 px** the day is a dialog over the page and comes as one, on a phone as a `sheet`. The table behind it doesn't change.

"Выбрать" and "Проверить" in the block of obstacles, and a link from an import to a day, [open that day](period.md#the-page-of-a-period) and scroll the table to it. If the way is longer than 800 px, the page first jumps to 800 px before the goal and scrolls the rest: on a long ride through a page one loses one's place (Telegram). It is the browser's own smooth scrolling, which ends when the user scrolls.

## From the last obstacle to the journal

### The last obstacle

A blocker that is solved, on the page or in the panel: its sign becomes a tick with `swap` and `draw`; after 500 ms, long enough to be seen, its row leaves with `unfold`. If others remain, that is all.

If it was the last one, there follows the only small celebration of the product, because this is the moment the whole evening aims at:

| At | Happens |
| --- | --- |
| 0 | the row's sign becomes a tick, and "Закрыть период" becomes active with `tint`, where it always stood |
| 500 | the row leaves with `unfold`. The title changes to "Всё готово. Можно закрыть." with `replace`; its sign becomes the green tick with `swap`, `draw` and `ring`; the sentence below it comes with `unfold`. What remains in the list, estimated days and empty contract data, stays where it is |
| 900 | everything stands |

0 is the moment the server has said that nothing is in the way any more; the button can be pressed from then on. A viewer sees the same with their own title and without the button. `ring` answers only what the user has just done on this page. If a file or somebody else removes the last obstacle, title and sign change with `replace`, and a page that is free of obstacles from the start shows no motion at all.

### Closing a period

| At | Happens |
| --- | --- |
| the button is pressed | `dialog`, over the page that darkens with `fade` |
| "Закрыть и сделать журнал" | the button is inactive, after 300 ms with `spin`. The dialog stays, because it holds the figures one agrees to |
| the server has closed it: 0 | the dialog leaves. The sign beside "открыт" becomes the one for "закрыт" with `swap`. The block of obstacles gives way to the block of the journal with `replace`; it says that the journal is being made, with `spin`. The buttons for downloading have their room already, but aren't there. `notice`: "Период закрыт, журнал готовится" |
| the journal is ready | the sign becomes a tick with `swap` and `draw`, the buttons come with `fade` into their room. `notice`: "Журнал готов", in the place of the first if that is still there |
| or it has failed | the sign becomes the red one with `swap`, the sentence and "Сделать журнал заново" come with `fade`. A notice that is still there leaves |

If the figures changed meanwhile, the dialog stays, the new ones stand in it and are lit, and the sentence about it comes with `unfold`. If closing fails, the reason comes the same way. Nothing shakes and nothing flashes.

### Closing several periods

What the dialog does while it runs is in [the month](month.md#the-page-of-the-month); this is how it moves.

1. It has one line for each period and from the start the height of all lines and of one reason of two lines, at most that of the window. If that isn't enough, the list scrolls inside, and it follows the line that is being worked on until the user scrolls it. So the dialog itself never grows or jumps.
2. The lines are worked through from above: "ждёт"; "закрывается" with `spin`; "закрыт", its tick with `swap` and `draw`, or the red sign with its reason. The bar above follows with `progress`, the number beside it changes without motion.
3. The page behind doesn't change as long as the dialog is open. When the user closes it, the rows of the closed periods leave together with `fade`, then the remaining ones close the gaps with `move`, and the numbers in the tabs change with `digit`. What failed stays, without its tick, and `bar` leaves.

Rows that leave one by one under a dialog would be motion nobody can follow, and the row one wants to look at next would run away (mine).

## Files that arrive

- **Dragging:** as soon as files are over the window, the page's edge comes with `fade`. Nothing else moves, because the hand is aiming. It leaves when the files leave the window or are dropped.
- **Dropped on the page of files:** the new rows stand at the top with `fade`, those below make room with `move`. Each has its bar with `progress`; at its end the bar gives way to "читается" with `replace` and `spin`, then to the result with `swap`. A result with more lines makes its row higher; the rows below follow with `move`.
- **Dropped on the month:** the strip that counts them comes with `unfold`; its numbers change with `digit`. The month and the files are the only pages that take files.
- **A file that waits** raises the number beside "Файлы" with `pop`. The number is always right at once, but pops at most once a second.
- **Many files:** from the 21st on, new rows are there without motion. One doesn't see 100 files come in, one sees the page tremble.

## Parts that come by themselves

News comes with the answer to a request ([how pages learn of it](frame.md#what-the-product-tells-unasked)), and that can be while the pointer is on its way to a button.

- **A strip** (a new version, the access of support ends, a subscription lapses) pushes the page down. It therefore comes with the next change of page, or after 3 seconds without pointer, key, touch or scrolling, whichever is first, with `unfold`. A strip that follows from the user's own click comes at once.
- **A notice** lies over the page and moves nothing. Its 5 seconds stand still under the pointer and while the focus is in it. The next one takes its place: the text changes with `replace`, and the time begins again. Two never stand one above the other. The notice of something that [is not saved yet](frame.md#what-is-not-saved-yet) stays, and a success meanwhile gets none; the page shows it anyway. Where the bar for ticked rows or the phone's bar is at the lower edge, the notice stands above it.
- **Results of work in the background** change the row they belong to and nothing around it.

## Everywhere else

| Where | What moves |
| --- | --- |
| Another page | the frame stands still. The chosen item of the left column changes with `tint`, the content with `replace`, scrolled to its beginning |
| The month: groups | `line`; the table changes with `replace` |
| The month: arrows | name, summary and table come with `shift`, the numbers in the tabs change without motion; the arrows stay under the pointer. Pressed again within 250 ms, the names follow without motion |
| The month: ticked rows | `bar` with the first tick; it leaves with the last one, also when a search or another group [removes the ticks](month.md#the-page-of-the-month). The table's end gets room for it, so that it hides no row |
| The month: a row changes its group while one looks | it stays where it is, with its new state, until the group is opened again or the page is loaded. The numbers in the tabs are right at once. A row must not run away from a pointer |
| More rows at the end of a list | they are there with `fade`; the place one reads doesn't move |
| Search and filters | the list changes without motion, at every letter. The field of the top bar comes over the organisation's name with `fade`, the darkened page behind it as well; both leave the same way, and the name is back with `replace` |
| A period: arrows | head and content with `shift`; the arrows stay under the pointer |
| Correction of a closed period | "Было" and "Стало" stand still. No figure turns into the other |
| The chart | there without motion, and it is never drawn point by point: a line that grows looks like heat that grows. Folding it is `unfold` |
| Adding a building | a saved part: its number becomes a tick with `swap` and `draw`, its form leaves and the next one comes with `unfold`, the focus goes to the first field |
| Replacing a meter | the line of time beside the form changes its bars with `move`; its dates are there at once |
| The first day | the finished steps have their ticks when the user comes back. A tick is drawn only if a step ends while they look, such as a file that has been read |
| Fields | border with `tint`; the text of an error comes with `unfold` after leaving the field or sending, not while typing, and leaves the same way as soon as the value is right |
| Checkbox, radio, switch | `tint`; the tick and the dot come and leave with `fade` |
| Theme | changes everywhere at once, without `tint`: a hundred colours that fade at their own pace look like a fault |
| The bell | a new message raises the number with `pop`. The bell doesn't ring or swing |
| Strips under the top bar | [below](#parts-that-come-by-themselves) |
