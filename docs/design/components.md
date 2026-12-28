# New components

Summary: the parts we made because DTF has none, and what each is made from.
Read this when: you need a component DTF doesn't have, or are about to make one.

| Component | Made from |
| --- | --- |
| **Table** | surface `background-content`, lines `border`, text 15/22, heads 13/18 in `text-secondary`. A symbol of the form (Тш, V1, Q) stands above its explanation in 15/22 medium, as on the paper. Its lines run to the edges of the surface, the text keeps 20 px. The line above the totals is `border-over-background`. Zeros in a table of counts are `text-secondary`, heat is medium everywhere. Rows are 34 to 37 px high; in the list of the month 52 px with one line and more with two; the list of files has as many lines as a file has results, and all its cells begin at the top. In a dialog a head is one line |
| **Table of days on a phone** | the same; date and mark share the first column, which stays. Heat comes first. The right edge fades where there is more |
| **Mark of a day** | text 13/18 with an outline sign of 16 px. An estimated day is in italics on `background-secondary`, its mark a pill with a dashed line, also where the list of the month counts such days. A day that needs somebody has a line of 4 px at the left in the negative colour and, in the light theme, stands on `background-warning`; in the dark theme that is a neutral grey, so there is no fill. The open day is on `background-selected`, in the dark theme on `filter-field-background-selected`. A replaced value stands struck through in 13/16 below the new one |
| **State of a thing** (открыт, принят, черновик) | 15/22 in `text-secondary` with an outline sign of 18 px, no surface. One that needs somebody is in `text-primary` with a red sign. In the list of the month it is as small as the marks, 13/18, and on a phone the marks are as large as the states, 15/22 |
| **Attention block** | a strip with Alert's filled round sign at 24 px, the title and a button of 34 px; below it rows without lines. "!" something changed, is missing or in the way, "x" unreadable, "?" somebody has to look; the green tick when nothing is in the way or something is done |
| **Note inside a surface** | `background-secondary`, radius 16, Alert's round sign at 20 px |
| **Panel beside the page** | 400 or 420 px on DTF's surface: the open day, what a payment costs, what a reset leads to, the fields of a profile. While a day is open the table keeps the date, the mark and five values, the panel has all eleven, and the totals are turned by 90°, as on a phone. Two values to choose from stand in boxes with an outline in `border` |
| **Dialog** | Modal at 520 px; the two that hold a table have 760 px. Two buttons side by side in equal widths, on a phone one below the other |
| **Line chart** | line of 2 px in `accent`; estimated days dashed with open dots; texts 13/18. Folded while a day is open or a correction is shown |
| **Line of time** | bars in `accent` and `accent-subtle`, a gap is a dashed outline. On a phone the texts move into the list below, which has the same colours |
| **Tabs with numbers** | DTF's Tabs, the number in 13/18 behind the word |
| **File upload** | a dashed line in `text-secondary`, radius 20, one grey Button. While files are dragged, the page's edge is 4 px of `accent` over `accent-tint` |
| **Date and calendar** | a Field, and round days of 40 px on PopoverMenu's surface; the chosen day is filled with `accent` |
| **Bar for ticked rows, short notice** | PopoverMenu's surface and shadow; the notice has Alert's sign and a button to close or repeat |
| **Strip under the top bar** | `background-warning` over the whole width, one line, one button on `background-content`. Alert's filled red sign where something is wrong, a neutral sign otherwise. In the dark theme what is wrong stands on `negative-subtle`. In a support session the strip and a frame round the page have a line in DTF's rating colour |
| **Sentences on a page** | 15/22, the size DTF gives to details; in settings and in a dialog 17/26 |
| **Page for signing in** | DTF's dialog for signing in as a page: one surface of 400 px in the middle, 56 px below the top bar, on a phone the whole width; corners as a dialog, title 22/30/500 in the middle, labels above the fields as in our dialogs, fields and button of 48 px |
| **Box for the consent** | DTF's Checkbox with its text in 17/26, the link in it as in any text. The error stands below as under a field. The sentence on the policy is a hint, 13/18 |
| **Fields of a profile** | labels as in settings, hints in 13/18 below. The titles of columns in the sample are DTF's text links in 13/18, because a click puts them into a field; its numbers stand at the right and its last column fades where the table goes on |
| **Message** | in the bell menu, on a phone a page: a sign for its kind, title 15/22, details 13/18. A new one has a medium title, a dot of 8 px in `accent` at the right and the word "новое" |
| **Raw line of a file** | 13/18, because it is a quotation; the part at fault is medium with a line of 2 px below it |
| **Numbers of an import** | 15/22 with the signs of the attention blocks in outline, in their order; on the page of an import on a phone one number to a line |
| **Steps, nothing there, progress** | a round outline of 28 px with the number; our own sign above DTF's title and text, and one button; a bar of 6 px in `accent` on `border` |

## On the public pages only

They use DTF's colours, its text face and its buttons, and the parts below. What each says is in [Look of the public pages](../spec/public-site/look.md), its sizes in [Sizes](sizes.md#the-public-pages).

| Component | Made from |
| --- | --- |
| **Head** | the name in 22/28/700, DTF's text links, its round Button. It isn't a bar and doesn't stay: the page is read, not worked in |
| **Menu of the head** | PopoverMenu's surface with rows of 48 px, the button at the end. The sign of three lines becomes a cross. A `<details>`, so it opens without a script |
| **Sheet of paper** | white, square, with a shadow. The journal, its clips, the file, the price list and the examples are all this one part; the journal and its clips also have the lines and the face of the printed form |
| **Switch of two** | a field in `background` with two halves of equal width, the chosen one filled with `accent`, which slides |
| **Ring round a price** | an uneven line in `accent`, as if drawn by hand, round the figure alone |
| **Edge one can move** | a line in `accent` with a round handle, on a phone at its lower end so that no thumb covers the figures; underneath is an `<input type="range">` |
| **Street** | houses in `brand-header`, in the product's blues once their file has come; the missing one is a dashed outline |
| **Facts with a drawing** | drawings of our own in the same blues with black lines; title 26/32/500, a sentence below |
| **Question** | a Surface in `background`, the whole row is the button; the height of the answer moves |
| **Form with explained columns** | the sheet of paper; the head of each column is a button. The chosen column is on `brand-header`, its head on `accent`, also in the dark theme, because the paper stays light. The explanation is a strip on the blue ground that stays at the upper edge |
| **Clip of the form** | two or three rows of the sheet, with the ring round what the check found |
| **Term as a line** | bars in `brand-header` and `accent` with four ticks; on a phone the ticks stand below each other |
| **Row of a page** | what it is about at the left in a third of the width, what it says at the right |
| **Page of a legal text** | the same row; the contents at the left stay while one reads. "Черновик" is a pill in `text-primary`, because nobody may take the draft for the text that counts |
