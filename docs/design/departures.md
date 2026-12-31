# Where we leave DTF

Summary: every place where the look, the arrangement or the motion differs from DTF on purpose, with the reason.
Read this when: you are about to differ from DTF, or a reviewer asks whether a difference is meant.

What is not listed here is DTF's own, taken from its files and compared with it ([DTF's parts, taken apart](parts.md)).

| What | Why |
| --- | --- |
| Our own name and icons | DTF's may not be used (D-09) |
| Attention in the negative colour, not in orange | the only orange has about 1.9 to 1 on white. A sign and a word always stand with it |
| Green signs, also the tick of the chosen entry in a menu, in `positive-strongest`; the negative button in `negative-strongest` | contrast |
| Text that DTF sets in `text-tertiary`, placeholders, signs inside a field, outlines of checkboxes and radios: `text-secondary` | contrast |
| An error under a field: text in `text-primary`, only the sign is red | contrast |
| Dark theme: primary buttons, ticked checkboxes, chosen radios and numbers in badges on `accent-strongest`; the sign of the open bell in `accent`; warning signs in the light theme's negative, `#f0303d`; links on a tinted surface in `text-primary`, underlined | contrast |
| The chosen sign of the bar at the bottom of a phone in `accent`, not in DTF's brighter blue | contrast: the brighter one has 2.7 to 1 |
| Text links and the titles of groups in the left column are at least 24 px high | target size |
| The search button and its field, the link of a person's card and the cross of a notice have a name for a screen reader | DTF gives them none |
| An entry with a second line and no picture, for an organisation and the user's role in it, begins at the left edge | DTF has a second line only beside a picture |
| The account menu has no title above the person | the name below it says the same |
| A round button that can't be used fades to half | DTF draws none; its other buttons do it this way |
| Numbers in badges instead of a dot | a dot says by its colour alone that something waits, and not how much |

The arrangement of the pages is decided under "Pages" in the [specification](../spec/README.md#what-the-product-must-do), not by DTF:

| What | Why |
| --- | --- |
| In a window lower than 760 px the bar, the strips and the entries of the left column are 8 to 12 px lower, and names and figures under a title stand in one line | in the owner's 1100 by 530 the frame took up to two thirds, and no day of a period was in sight. Texts, targets and what a page says stay |
| No right column, the page and the top bar use the whole width; only the account and `/start` keep 640 px | the table has 13 columns; these two have a form at most |
| The organisation's menu in the middle of the top bar, beside the arrow back | DTF has nothing that belongs to several organisations |
| The bell menu has no "⋯" | a message goes when its cause is gone, there is nothing to set |
| Search has no row "Показать все результаты" | it leads straight to a building; there is no page of results |
| On a phone the top bar has one row, not two | the second holds the sections of DTF's feed |
| A strip with a title and nothing below it has its lower corners too | in DTF something always follows it |
| On the page of a period the days come before the chart, which starts folded | the days are what the blockers above speak of, and in a window of 530 px the chart hid them |
| The search opens with Ctrl+K, not with "/" | a shortcut of one character [breaks rule 2.1.4](../research/working-pages.md#seeing-what-needs-me) |
| On a phone the totals come before the days, the chart last | there one checks the state, one doesn't compare days |

Every text has at least 4.5 to 1 and every sign 3 to 1, inactive buttons aside; every target is at least 24 px in both directions. Measured by a script on all boards, in both themes.

## Motion

| What | Why |
| --- | --- |
| Everything that comes with a motion also leaves with one: dialogs, sheets, the search and its results, a notice, the tick of a box, the cross in a field, the text of an error | DTF lets them vanish, and one doesn't see where one is again (the owner, 28 December 2026) |
| Every colour under the pointer, pressed or chosen, changes with `tint` | in DTF only its fields do that, everything else jumps (the owner, the same day) |
| The panel, `move`, `digit`, `highlight`, `notice` | DTF has no table, no panel and no figure that changes in front of the reader; they follow Telegram and Google |
| Colours change in 150 ms, not in 100, and an entry of a menu is pressed for 150, not 140 | a shorter motion isn't recognised; with less motion DTF's times stay |
| With less motion fades and colours stay; DTF switches everything off | they still say what has changed |
| The bouncing sign and bar only on a phone, as in DTF; the ring only for a period that can be closed | a tool for work, not a feed |

## The public pages

They look like the product, because whoever signs up comes from one into the other. What differs:

| What | Why |
| --- | --- |
| Headlines of 58 px on the first window and 36 px over a part, larger than any of DTF's | one sentence has to be read before anything else on the page |
| `brand-header` behind the whole first window and behind the end, not only the bar | it is the light blue of the product's bar, and it lifts the window of the product from the page |
| Corners of 32 px on the window of the product and on the end | the surfaces inside have 24, and the space between them is 8 to 12 |
| Buttons for the trial are 48 px high, those inside the pictures 34 as in the product | one action has to be heavier than all others |
| The sheet of the journal is white in the dark theme too | it shows what is printed |
