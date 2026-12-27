# Motion

Summary: what moves in the interface, how fast and along which curve, the order of the steps where several parts move together, what stands still, and how it is built.
Read this when: you build anything that appears, leaves, changes its state or its place, waits for the server, or scrolls by itself.

The screens themselves are in [screens.md](screens.md). Every motion here can be played on the page [Motion](../design/approved.md#motion) of the design; if a demonstration and this text differ, the text counts.

Values come from three products that were measured on 27 December 2026. **DTF** (D-08): its styles and the running site. **Telegram:** the source of its two web versions, `telegram-tt` at `205684bc64` and `tweb` at `d738cc3564`. **Google:** the published rules of Material 3 and the running Flights. DTF's value is taken wherever DTF has the part. It has no table, no panel and almost no motion for leaving; there the others decide. "Mine" is a choice without a source.

## What motion is for

Our users read long tables in the last days of a month. Motion may tell them three things: where a part came from or went, that their click was taken, and what has just changed. What tells none of these stands still.

1. **Nobody waits for motion.** The state changes at the click, the keyboard focus moves at the start, and clicks and keys are taken while something still moves.
2. **The digits of a reported number never run.** Heat, volume, hours, temperatures, readings and money don't count up and don't roll: half-way through they would show a figure that no meter gave. A changed one is there at once and is lit ([`highlight`](#the-motions)). They may arrive with the part they stand in, a panel or a table, because then they are right from the first moment. Only counts of things roll: periods in a group, files, ticked rows.
3. **Leaving is quicker than coming, small quicker than large.** What leaves needs no attention (Google). Nothing that one waits for takes longer than 250 ms.
4. **Only what changes in front of the user moves.** What a page shows first comes as a whole, with one `fade`, and nothing in it moves by itself or one after another (Telegram). What arrived while the window was hidden is simply there. The moment of arrival counts, not that of the change: if one sees an old number after "Back" and the answer brings another, it changes before one's eyes and is lit.
5. **One thing leads.** Of the parts that change at one click, one moves; the others only fade or change their colour. Two exceptions are written out below: [the last obstacle](#the-last-obstacle) and [several periods at once](#closing-several-periods).
6. **A loop runs only while something is at work,** and stops with it.

## The motions

A part uses one of these by name; no page has a time or a curve of its own. "Out" is the curve `cubic-bezier(0.22, 1, 0.36, 1)`: quick at first, then settling. Times are in ms, coming / leaving.

### Parts that come and go

| Name | What one sees | ms | Curve | For | From |
| --- | --- | --- | --- | --- | --- |
| `fade` | appears and disappears in its place | 200 / 150 | ease | content of a page or tab, the darkened page behind a dialog or the search, a single row, the edge while files are dragged | DTF; leaving mine |
| `menu` | grows from 96 % out of the corner beside its button, with a fade | 180 / 150 | Out | menus, selects, the calendar, the messages of the bell | DTF |
| `dialog` | grows from 90 %, leaves towards 96 %, with a fade | 150 / 150 | ease | dialogs, from 640 px on | DTF, the width too; it has none for leaving, so that is mine |
| `sheet` | comes up from the lower edge by its own height | 150 / 150 | ease | dialogs below 640 px, and with them [the day](screens.md#the-day) | DTF; leaving mine |
| `panel` | comes 32 px from the right with a fade, leaves the same way | 250 / 150 | Out / ease | the day beside the table | mine. Telegram's column comes over its whole width in 300 ms; a table beside it has to be readable sooner |
| `unfold` | grows from no height, its content 6 px from above, with a fade; leaves the same way back | 180 / 180 | Out | what is only missing, earlier values, the text of an error under a field, strips | DTF's side column |
| `notice` | comes 16 px from below with a fade, leaves 8 px downwards | 180 / 150 | Out / ease | the short notice at the bottom | mine; Telegram only fades it, in 150 |
| `bar` | comes up from the lower edge, leaves with a fade | 250 / 150 | `cubic-bezier(0.27, 1.01, 0.53, 1.01)` / ease | the bar for ticked rows | DTF's lower bar |

### Parts that change

| Name | What one sees | ms | Curve | For | From |
| --- | --- | --- | --- | --- | --- |
| `tint` | a colour changes | 100 | linear | pointer over it, pressed, chosen, the border of a field, an inactive button that becomes active | DTF |
| `press` | shrinks to 98 % and back | 140 | ease-out | an item of a menu | DTF |
| `turn` | the arrow turns by half | 180 | Out | beside everything that unfolds | DTF's time for the side column |
| `line` | the line below the tabs slides to the chosen one and takes its width | 200 | ease | all tabs | DTF |
| `shift` | the new content comes 24 px from the side one goes to, with a fade; the old is gone at once | 200 | Out | the arrows for the month, the period and the calendar's month | mine, after Google's pattern for neighbours |
| `move` | a part glides from its old place to its new one | 200 | Out | rows after one has gone or come between them | Telegram's list of chats |
| `swap` | the old sign shrinks to a quarter and blurs by 2 px, the new one grows in the same place | 250 | ease-in-out | a sign of state: waits, runs, done, failed | DTF's icons |
| `draw` | the line of a tick is drawn from its beginning | 400 | Out | the tick of something done, together with `swap` | mine |
| `ring` | a ring leaves the sign and fades at twice its size | 400 | ease | once: the last obstacle of a period is gone | DTF's reactions |
| `pop` | the number grows to 140 % and settles | 250 | ease-in | the number of the bell and beside "Файлы", when it rises; they don't use `digit` | DTF's dot |
| `digit` | only the digits that differ change: old one 10 px out, new one 10 px in, downwards if the number rises | 200 | ease-out | counts in tabs, in the strip of uploaded files and in the bar for ticked rows | Telegram; the direction for a falling number is mine |
| `highlight` | the background stands in `accent-subtle` for 800 ms, then fades | 2 000 | linear | a number that changed | Telegram, for the message a link leads to |
| `progress` | the bar grows to its new length | 200 | linear | upload, closing several periods | mine |
| `spin` | a sign turns, once in the time given | 500, loop | linear | a button or a state that waits for the server | DTF |
| `skeleton` | the grey outline goes to half its opacity, then back in the same time | 1 000, loop | linear | a page that loads | DTF |
| `tab` | the sign one tapped goes from 86 % over 118 % to its size | 300 | `cubic-bezier(0.72, -0.22, 0.23, 0.78)` for each half | the bar at the bottom, on a phone | DTF |
| `tab-bar` | that bar goes from 98 % over 103.4 % to its size | 300 | `cubic-bezier(0.48, -0.27, 0.43, 1.15)` for each half | with `tab` | DTF |
| `ripple` | a circle at the finger, 7 % opaque, spreads and fades | 450 | ease-out | with `tab` | DTF |

Only `pop`, `tab` and `tab-bar` swing beyond their size. Everything else arrives and stands: a part that bounces fifty times an evening is a nuisance.

**What `highlight` lights** is the room of each number whose text is another one than before: in the table the cell, in a panel or a dialog the number itself, derived values and totals too, whether a file, another person or the user changed it. Not the date, the mark or a link: on `accent-subtle` black numbers have 13.5 to 1, in the dark theme 5.4, but a red sign has 2.6 and grey text in the dark theme 3.1 ([too little](screens.md#keyboard-and-accessibility)).

The outline of the keyboard's focus appears at once: whoever goes through a page with Tab must not lose it for a moment (mine).

## While one waits

- **A button** that sends something takes no second click. After 300 ms without an answer it also looks inactive and shows `spin` in place of its label, with the same width. Quicker answers show no sign of waiting; there is no minimum time (mine).
- **A page** shows its outline after 300 ms, with `fade`, then `skeleton`. The content takes its place with `fade`. If the answer comes earlier, there is no outline, only the content with `fade`. The outline has the heights of the real rows, so nothing jumps.
- **The same page again.** What the browser still has is there at once, also after "Back" and at the old place of the scroll, while it is fetched again without any sign. Numbers that differ in the answer are lit.
- **Another month, group or period:** no figure ever stands under a name it doesn't belong to. The old content is gone at the click. What the browser knows by then, the month's name or a page it has loaded before, comes with `shift` or `fade`; the rest keeps its room and comes like a new page, the head of a period included. A period's neighbours are fetched when the pointer or the focus reaches their arrow, so that they are mostly there (mine).
- **A figure the server works out for a choice** (the amount to pay, "Добавится 8,82 Гкал") must never stand beside another choice than its own. It leaves with `fade` as soon as the choice changes, its room stays, and the new one comes with `fade`. The button that would act on it is inactive meanwhile (mine). What the browser can add up itself, such as the heat of the ticked rows, changes at the click, without motion.
- **Work that takes seconds** (a file being read, a journal being made) has `spin` beside its word. The word changes with the state, so the sign alone never has to be understood.

## Opening a day

The most frequent step of all, dozens of times for one building. It is a click on a row of [the table of days](screens.md#the-table-of-days).

| At | Happens |
| --- | --- |
| 0 | The row is marked as the open one. The table has its narrow form in one step, its content comes with `fade`; columns never slide. The chart folds without motion. The page is scrolled by exactly what that takes, so that the row stays under the pointer. The panel comes with `panel` |
| 250 | everything stands |

- **The row stays under the pointer** on opening and on closing, to the pixel, as far as the page can scroll. At the very top or end it can't scroll enough: there table and totals take their new place at once and glide the missing distance with `move`. The other way, a page with empty room above it, would look like a fault.
- **The next day,** by arrow, button or click on another row: the panel's content and the marked row change at once, without motion. Somebody who holds the arrow key passes ten days in a second. The table scrolls, without motion, only as far as the row needs to be in view, and never under the fixed head. On the first and the last day the arrow does nothing.
- **Closing:** the panel leaves with `panel` while the table already has its wide form, with `fade`. The chart is back without motion if it was there before.
- **An action in the panel** (cause named, value corrected, one of two values chosen) changes panel and table at the same moment. The changed numbers are lit in both. The part of the panel that is settled leaves with `unfold`, the marks in the row go without motion, and the row keeps its height until the panel is closed.
- **Below 925 px** the day is a dialog over the page and comes as one, on a phone as a `sheet`. The table behind it doesn't change.

"Выбрать" and "Проверить" in the block of obstacles, and a link from an import to a day, [open that day](screens.md#a-period) and scroll the table to it. If the way is longer than 800 px, the page first jumps to 800 px before the goal and scrolls the rest: on a long ride through a page one loses one's place (Telegram). It is the browser's own smooth scrolling, which ends when the user scrolls.

## From the last obstacle to the journal

### The last obstacle

A blocker that is solved, on the page or in the panel: its sign becomes a tick with `swap` and `draw`; after 500 ms, long enough to be seen, its row leaves with `unfold`. If others remain, that is all.

If it was the last one, there follows the only small celebration of the product, because this is the moment the whole evening aims at:

| At | Happens |
| --- | --- |
| 0 | the row's sign becomes a tick, and "Закрыть период" becomes active with `tint`, where it always stood |
| 500 | the row leaves with `unfold`. The title changes to "Всё готово. Можно закрыть." with `fade`; its sign becomes the green tick with `swap`, `draw` and `ring`; the sentence below it comes with `unfold`. What remains in the list, estimated days and empty contract data, stays where it is |
| 900 | everything stands |

0 is the moment the server has said that nothing is in the way any more; the button can be pressed from then on. A viewer sees the same with their own title and without the button. `ring` answers only what the user has just done on this page. If a file or somebody else removes the last obstacle, title and sign change with `fade`, and a page that is free of obstacles from the start shows no motion at all.

### Closing a period

| At | Happens |
| --- | --- |
| the button is pressed | `dialog`, over the page that darkens with `fade` |
| "Закрыть и сделать журнал" | the button is inactive, after 300 ms with `spin`. The dialog stays, because it holds the figures one agrees to |
| the server has closed it: 0 | the dialog leaves. The sign beside "открыт" becomes the one for "закрыт" with `swap`. The block of obstacles gives way to the block of the journal with `fade`; it says that the journal is being made, with `spin`. The buttons for downloading have their room already, but aren't there. `notice`: "Период закрыт, журнал готовится" |
| the journal is ready | the sign becomes a tick with `swap` and `draw`, the buttons come with `fade` into their room. `notice`: "Журнал готов", in the place of the first if that is still there |
| or it has failed | the sign becomes the red one with `swap`, the sentence and "Сделать журнал заново" come with `fade`. A notice that is still there leaves |

If the figures changed meanwhile, the dialog stays, the new ones stand in it and are lit, and the sentence about it comes with `unfold`. If closing fails, the reason comes the same way. Nothing shakes and nothing flashes.

### Closing several periods

What the dialog does while it runs is in [the month](screens.md#the-month); this is how it moves.

1. It has one line for each period and from the start the height of all lines and of one reason of two lines, at most that of the window. If that isn't enough, the list scrolls inside, and it follows the line that is being worked on until the user scrolls it. So the dialog itself never grows or jumps.
2. The lines are worked through from above: "ждёт"; "закрывается" with `spin`; "закрыт", its tick with `swap` and `draw`, or the red sign with its reason. The bar above follows with `progress`, the number beside it changes without motion.
3. The page behind doesn't change as long as the dialog is open. When the user closes it, the rows of the closed periods leave together with `fade`, then the remaining ones close the gaps with `move`, and the numbers in the tabs change with `digit`. What failed stays, without its tick, and `bar` leaves.

Rows that leave one by one under a dialog would be motion nobody can follow, and the row one wants to look at next would run away (mine).

## Files that arrive

- **Dragging:** as soon as files are over the window, the page's edge comes with `fade`. Nothing else moves, because the hand is aiming. It leaves when the files leave the window or are dropped.
- **Dropped on the page of files:** the new rows stand at the top with `fade`, those below make room with `move`. Each has its bar with `progress`; at its end the bar gives way to "читается" with `spin`, then to the result with `swap`. A result with more lines makes its row higher; the rows below follow with `move`.
- **Dropped on the month:** the strip that counts them comes with `unfold`; its numbers change with `digit`. The month and the files are the only pages that take files.
- **A file that waits** raises the number beside "Файлы" with `pop`. The number is always right at once, but pops at most once a second.
- **Many files:** from the 21st on, new rows are there without motion. One doesn't see 100 files come in, one sees the page tremble.

## Everywhere else

| Where | What moves |
| --- | --- |
| Another page | the frame stands still. The chosen item of the left column changes with `tint`, the content comes with `fade`, scrolled to its beginning |
| The month: groups | `line`; the table comes with `fade` |
| The month: arrows | name, summary and table come with `shift`, the numbers in the tabs change without motion; the arrows stay under the pointer. Pressed again within 200 ms, the names follow without motion |
| The month: ticked rows | `bar` with the first tick; it leaves with the last one, also when a search or another group [removes the ticks](screens.md#the-month). The table's end gets room for it, so that it hides no row |
| The month: a row changes its group while one looks | it stays where it is, with its new state, until the group is opened again or the page is loaded. The numbers in the tabs are right at once. A row must not run away from a pointer |
| More rows at the end of a list | they are there with `fade`; the place one reads doesn't move |
| Search and filters | the list changes without motion, at every letter. The field of the top bar is there at once, only the page behind it darkens |
| A period: arrows | head and content with `shift`; the arrows stay under the pointer |
| Correction of a closed period | "Было" and "Стало" stand still. No figure turns into the other |
| The chart | there without motion, and it is never drawn point by point: a line that grows looks like heat that grows. Folding it is `unfold` |
| Adding a building | a saved part: its number becomes a tick with `swap` and `draw`, its form leaves and the next one comes with `unfold`, the focus goes to the first field |
| Replacing a meter | the line of time beside the form changes its bars with `move`; its dates are there at once |
| The first day | the finished steps have their ticks when the user comes back. A tick is drawn only if a step ends while they look, such as a file that has been read |
| Fields | border with `tint`; the text of an error comes with `unfold` after leaving the field or sending, not while typing, and goes as soon as the value is right |
| Checkbox, radio, switch | `tint` |
| Theme | changes everywhere at once, without `tint`: a hundred colours that fade at their own pace look like a fault |
| The bell | a new message raises the number with `pop`. The bell doesn't ring or swing |
| Strips under the top bar | [below](#parts-that-come-by-themselves) |

## Parts that come by themselves

News comes with the answer to a request ([how pages learn of it](screens.md#what-the-product-tells-unasked)), and that can be while the pointer is on its way to a button.

- **A strip** (a new version, the access of support ends, a subscription lapses) pushes the page down. It therefore comes with the next change of page, or after 3 seconds without pointer, key, touch or scrolling, whichever is first, with `unfold`. A strip that follows from the user's own click comes at once.
- **A notice** lies over the page and moves nothing. Its 5 seconds stand still under the pointer and while the focus is in it. The next one takes its place: the text changes with `fade`, and the time begins again. Two never stand one above the other. The notice of something that [is not saved yet](screens.md#what-is-not-saved-yet) stays, and a success meanwhile gets none; the page shows it anyway. Where the bar for ticked rows or the phone's bar is at the lower edge, the notice stands above it.
- **Results of work in the background** change the row they belong to and nothing around it.

## When motions meet

| Case | Rule |
| --- | --- |
| A part is called back while it leaves | `panel`, `bar`, `unfold`, `notice` turn round from where they are. `menu`, `dialog` and `sheet` begin anew; at 150 ms one doesn't see it |
| The next step in the same direction before the first ends (month, day, tab) | the earlier motion ends at once, the new one starts from its final state. Nothing queues |
| Esc or a click outside while a dialog comes | it leaves; the click is not passed on to the page |
| A click on what is leaving | is not taken: from the start of leaving, a part gets no pointer and is out of the order of Tab |
| The window was hidden | what happened meanwhile is shown in its last state, without motion and without notices whose 5 seconds are over |
| The answer to something saved comes after the user has gone on | its notice comes on the page where they are |
| A file or a journal is ready after the user has gone on | no notice, because [nobody asks any more](api.md#following-a-task). The state is there when they come back |
| More than 20 rows would `move` or `fade` in one step | only those in view move |
| A slow computer | steps are left out, times stay: motion is bound to the clock, and no state waits for the end of one. If the browser never reports an end, the part is removed 50 ms after its time |

## What we don't use

| Not used | Why |
| --- | --- |
| Numbers that count up | principle 2 |
| Rows that come one after another | the last one is late by a second, every time |
| A gleam running over the grey outline | DTF only lowers its opacity; a gleam catches the eye when there is nothing to read |
| Shaking a field, flashing red | tells of a fault, not of its place; the text and the focus do that |
| Signs that pulse until one clicks | 50 rows would pulse. A red line and a word are enough |
| Whole pages that slide, parts that follow the scroll | nothing in this product lies beside or behind a page |
| A dialog that grows out of its button | the way is different every time, and the eye follows the way instead of reading the figures |
| Sound and vibration | people work in offices |

## With less motion

If the system asks for less motion, as Windows does when its animations are switched off, colours and fades stay, and what would glide, grow or turn is in its place at once. `highlight` stays. `skeleton` stands still. `spin` goes on, because a sign that stands still looks like work that has stopped. DTF switches everything off; Telegram keeps the fades, and here they still say what has changed.

## How it is built

- **No library.** CSS does all of it, with Vue's `<Transition>` and `<TransitionGroup>`; reka-ui sets `data-state` on its parts. Three things need script: `move` with the row that stays, `digit`, and the jump before a long ride. They stand in one file, use `element.animate` with the name of the motion as its `id`, and read there whether less motion is wanted.
- **One place.** Times and curves are in `tokens.css`, under the names above: `--animate-<name>` and `--animate-<name>-out` for what runs as keyframes, `--transition-<name>` for what runs between two states. A component that needs another value needs another entry in [the table](#the-motions) first. WTrain's `tokens.css` already has `fade`, `dialog`, `sheet`, `skeleton`, `spin`, `tab` and `tab-bar` with these values; its `pop` and `draw` are others and are replaced.
- **Keyframes or transition.** reka-ui removes a menu or a dialog at once unless an animation with keyframes runs on it, and doesn't wait for a transition (`usePresence.ts` in 2.13.0). `panel`, `bar`, `unfold`, `notice`, `tint`, `turn`, `line` and `progress` are transitions, because only those can turn round half-way. All others in CSS are keyframes.
- **What may be animated:** `translate`, `scale`, `rotate`, `opacity`, colours, and `filter` for the small signs of `swap`. `line` and `progress` move and scale their line, they don't change its width. Height only in `unfold`, which is for parts of a page such as a few lines, a form or the chart, never for a table. Never margins or columns: the browser would lay out 34 rows anew for every frame.
- **Menus grow from their button** through `--reka-popper-transform-origin`.
- **Less motion** is one `@media (prefers-reduced-motion: reduce)` in `tokens.css`, which defines the keyframes and transitions anew, and one question in the file with the script. Components don't ask for it.
- **The browser's view transitions** are not used, although DTF has them for the steps in a dialog: while one runs, the page takes no clicks, and that breaks principle 1.

On the design's demonstration, a period of 28 days in the same browser engine, opening a day never held up a frame for more than 17 ms, and on a processor slowed down four times for 50 ms. With the page scrolled by 200, 420 and 900 px, the clicked row stood at the same pixel before and after opening and closing.

How it is tested is in [testing.md](testing.md#motion).
