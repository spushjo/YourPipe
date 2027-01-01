# New components

Summary: the parts we made because DTF has none, and what each is made from.
Read this when: you need a component DTF doesn't have, or are about to make one.

This page is about their look. What the difficult ones do is in [How the difficult components behave](behaviour.md).

| Component | Made from |
| --- | --- |
| **Table** | surface `background-content`, lines `border`, text 15/22, heads 13/18 in `text-secondary`. A symbol of the form (Тш, V1, Q) stands above its explanation in 15/22 medium, as on the paper, and where a unit follows it, on the same line in 13/18. Its lines run to the edges of the surface, the text keeps 20 px. The line above the totals is `border-over-background`. Zeros in a table of counts are `text-secondary`, heat is medium everywhere. Rows are 34 to 37 px high; in the list of the month 62 px, because every row has two lines, and more with a note; the list of files has as many lines as a file has results, and all its cells begin at the top. In a dialog a head is one line |
| **Table of days** | the columns are as wide as their content, not equal, so that at 1 100 px neither a word of the head nor a sum of the foot breaks. The foot has a line for the sum, one for the month before ("Октябрь, перерасчёт, 22 и 23.10") and one for both together. That line has the four sums and the heat, no means, and opens its panel like a day. Its head stays below the top bar while one scrolls. Between 925 and 1 200 px the cells have 3 px at the sides |
| **Table of days on a phone** | the same; date and mark share the first column, which stays. Heat comes first. The right edge fades where there is more |
| **Mark of a day** | text 13/18 with an outline sign of 16 px. An estimated day is in italics on `background-secondary`, its mark a pill with a dashed line, also where the list of the month counts such days. A day that needs somebody has a line of 4 px at the left in the negative colour and, in the light theme, stands on `background-warning`; in the dark theme that is a neutral grey, so there is no fill. The open day is on `background-selected`, in the dark theme on `filter-field-background-selected`. A replaced value stands struck through in 13/16 below the new one |
| **Facts under a title** | on the head of a period, 12 px below its dates: a `dl` in one row, names 13/18 in `text-secondary`, values 15/22 in `text-primary`, 32 px apart. The first, the heat, is 20/26 medium and stands on the same line as the others. What it is compared with is `text-secondary`, never a colour: the season moves it. On a phone the first has a line of its own, the others stand two by two |
| **State of a thing** (открыт, принят, черновик) | 15/22 in `text-secondary` with an outline sign of 18 px, no surface. One that needs somebody is in `text-primary` with a red sign. In the list of the month it is as small as the marks, 13/18, and on a phone the marks are as large as the states, 15/22 |
| **Attention block** | a strip with Alert's filled round sign at 24 px, the title and a button of 34 px; below it rows without lines. "!" something changed, is missing or in the way, "x" unreadable, "?" somebody has to look; the green tick when nothing is in the way or something is done. When only estimated days are left, the sign is the dashed ring of "расчёт" in `text-primary`: it happens nearly every month and is no alarm |
| **Ways to go on** | in an attention block, one row for each: its mark, one sentence with what follows from it, and a text link at the right. The way of the main button has no link of its own. Questions that keep a period open stand in the same rows: the title counts them, the first has the one filled button, the others links, and "Закрыть период" waits in the title, inactive. While a day is open, all are links. While a day is open, and on a phone, the mark stands above its sentence |
| **Note inside a surface** | `background-secondary`, radius 16, Alert's round sign at 20 px |
| **Panel beside the page** | 400 or 420 px on DTF's surface: the open day, what a payment costs, what a reset leads to, the fields of a profile. While a day is open the table keeps the date, the mark and five values, the panel has all eleven, and the totals are turned by 90°, as on a phone. Two values to choose from stand in boxes with an outline in `border` |
| **Typing a day** | in the panel, one row for each value: the day before at the left and the day after at the right in `text-secondary`, the field between them, the symbol and its unit in front. Below stands what volume and temperatures give as heat. What a check asks comes above the fields, and the two buttons are then "Исправить" and "Значения верные", with a note on why |
| **What changed** | a table of its own on a corrected period: reason, "было", "стало", "разница", the sum first and medium. Below it the same in full, three rows for each day; a value that stayed is `text-secondary` and its difference is empty |
| **Reasons to choose from** | for a returned journal: a Select with the reasons suppliers are known to give, and below it a field for their own words, which may stay empty |
| **Dialog** | Modal at 520 px; the two that hold a table have 760 px. Two buttons side by side in equal widths, on a phone one below the other |
| **Line chart** | line of 2 px in `accent`; estimated days dashed with open dots; texts 13/18. It stands below the days and starts folded, as a strip with the word and the arrow |
| **Line of time** | bars in `accent` and `accent-subtle`, a gap is a dashed outline. On a phone the texts move into the list below, which has the same colours |
| **Groups beside their rows** | on the month: the entries of the left column in 15/22 with their number at the right, 226 px wide, a line between them and the rows, and the chosen one on the same ground as in the left column. They stay in sight while one scrolls. What counts apart, "Без периода", stands below a line. On a phone one Select field names the chosen group with its number, beside it "ещё 7 групп", and its list has all of them with their numbers. **Not** for two or three groups: there tabs are enough |
| **Tabs with numbers** | DTF's Tabs, the number in 13/18 behind the word |
| **File upload** | a dashed line in `text-secondary`, radius 20, one grey Button. While files are dragged, the page's edge is 4 px of `accent` over `accent-tint` |
| **Date and calendar** | a Field, and round days of 40 px on PopoverMenu's surface; the chosen day is filled with `accent` |
| **Bar for ticked rows, short notice** | PopoverMenu's surface and shadow; the notice has Alert's sign and a button to close or repeat |
| **Strip under the top bar** | `background-warning` over the whole width, one line, one button on `background-content`. Alert's filled red sign where something is wrong, a neutral sign otherwise. In the dark theme what is wrong stands on `negative-subtle`. In a support session the strip and a frame round the page have a line in DTF's rating colour |
| **Sentences on a page** | 15/22, the size DTF gives to details; in settings and in a dialog 17/26 |
| **Page for signing in** | DTF's dialog for signing in as a page: one surface of 400 px in the middle, 56 px below the top bar, on a phone the whole width; corners as a dialog, title 22/30/500 in the middle, labels above the fields as in our dialogs, a field of 50 px, DTF's largest, and a button of 48 |
| **Box for the consent** | DTF's Checkbox with its text in 17/26, the link in it as in any text. The error stands below as under a field. The sentence on the policy is a hint, 13/18 |
| **Fields of a profile** | labels as in settings, hints in 13/18 below. The titles of columns in the sample are DTF's text links in 13/18, because a click puts them into a field; its numbers stand at the right and its last column fades where the table goes on |
| **Message** | in the bell menu, on a phone a page: a sign for its kind, title 15/22, details 13/18. A new one has a medium title, a dot of 8 px in `accent` at the right and the word "новое" |
| **Raw line of a file** | 13/18, because it is a quotation; the part at fault is medium with a line of 2 px below it |
| **Numbers of an import** | 15/22 with the signs of the attention blocks in outline, in their order; on the page of an import on a phone one number to a line |
| **Steps, nothing there, progress** | a round outline of 28 px with the number; our own sign above DTF's title and text, and one button; a bar of 6 px in `accent` on `border` |

## When a new one is needed

First try the parts and the components above, alone and together: they work, people know them, and each new one has to be learned, built and tested. A new one is right when a page can't answer its question without it. Then it looks as if it had always been there:

- **Made of what exists.** Surfaces, lines, corners, shadows, colours, sizes of text and icons are those of the parts. It adds no value of its own; if it needs one, that is a difference with a line in [Where we leave DTF](departures.md).
- **Quiet.** Plain surfaces on the grey ground, text in black and grey, in the dark theme the same turned round. Blue for what one can do and for what is chosen, red only for what needs somebody, green for what is done. One filled blue button in a view. No decoration, no picture that says nothing.
- **Readable without colour.** A sign and a word beside every colour that means something (`PAGE-33`). Figures at the right, with their unit, as on the paper.
- **Complete.** At rest, under the pointer, pressed, with the keyboard, inactive, waiting, wrong, empty, as far as it can be so; in both themes, at 320 px, and with the longest address and the largest number.
- **Calm.** It moves with [a motion that has a name](motion.md#the-motions), and leaves with one.
- **Written down.** Its row stands in the table above, it lies on the board of all parts, and if somebody could build it wrongly from its picture, it has a part in [How the difficult components behave](behaviour.md).

## On the public pages only

A public page is made of the parts above. The bar, the page of the month, the panel of a day, tables, marks, the drop field, a raw line of a file, charts, radios, fields, islands and buttons are the product's own. What they may say is in [Public site](../spec/pages/public-site.md), its sizes in [Sizes](sizes.md#the-public-pages). Added are:

| Component | Made from |
| --- | --- |
| **Bar of the site** | the product's bar in `brand-header`, 60 high. In place of search and avatar it has DTF's transparent Buttons, "Войти" and the primary button, all of 34 px. It stays while one scrolls. Below 925 px the links lie in a PopoverMenu behind a round Button; on the site that is a `<details>` that opens without a script |
| **Window of the product** | the ground of the product with corners of 32 and `shadow-floating`, in it the left column and the page of the month. The six rows, the header and the panel are the product's, with nothing smaller |
| **Steps one can choose** | the product's left column with the round numbers of the steps. The chosen one is a surface with its sentence below, the number filled with `accent`; the surface beside it shows this step |
| **Small sheet** | the printed journal, whole and scaled to its field, on `brand-header`. It is a button that opens the dialog |
| **Cut-out of the sheet** | paper with corners of 16 and a shadow over the lower corner of the small sheet: three days and the total, 15/22, with the lines and marks of the printed form |
| **Journal to read** | DTF's Modal as large as the window allows, with the header of an island; the sheet is as wide as the dialog, at least 768 px |
| **Group that opens** | a row of 72 px with the sign of the state, a name and a number of 28/34; the buildings below it are uncovered. One at a time |
| **Fact** | an icon of 28 px in `accent` above a title and a sentence; four in one surface with lines between them |
| **Number with a slider** | the product's field, under it a line of 4 px with a round handle of 24 in `accent` |
| **Question** | a row of a surface, 64 high, with the chevron; the whole row is the button |
| **First window of a page** | `brand-header` behind the path, the headline and one paragraph; on a legal text the product's outlined mark for "Черновик" |
| **Contents of a page** | links of 38 px at the left, the one that is read on `background-content`; below 1 000 px a row of 56 px with a chevron that opens |
| **Term of a subscription** | a line with round points in `accent`, above it the paid houses on `brand-header` and the added one in a dashed line; on a phone it stands upright |
| **Explanation of a column** | a surface with corners of 24 and `shadow-floating` that stays below the head; the chosen column of the printed form is blue |
| **Clip of the form** | four to six cells of the printed form, the wrong one framed in the colour of an error |
| **Switch of the theme** | two words on `button-minimal-hover`, the chosen one on `background-content` with a line round it |
