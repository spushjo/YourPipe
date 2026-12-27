# Approved design

Status: Approved
Summary: the pictures of every screen, the parts we made because DTF has none, where to see the motion, and every place where we leave DTF, with the reason.
Read this when: you build or change a page, need a component DTF doesn't have, or a reviewer asks whether a difference is meant.

It is approved once the pull request that brought it is merged.

| | |
| --- | --- |
| Design | https://claude.ai/artifact/2VFaVANL4bJ4MpuswTVqLe, version `1798369151-0016`, 126 boards on 9 pages, and 6 on a tenth that [move](#motion) |
| Look | DTF, https://claude.ai/artifact/LABy8VSAmegmuUT5JXPdon, version `1798264816-71c6` |

What a page contains and says is in [screens.md](../spec/screens.md) and [screens-texts.md](../spec/screens-texts.md). If a picture contradicts them, the text counts. The pictures were rendered from the design's own files in a browser on the author's computer, with the code the design page itself runs.

## What is made up in the pictures

Days, readings, totals and dates of ул. Барбюса, 18 come from the sample files; the closed October, June and the correction are the reference results. Made up are:

- three damaged cells and the heat of 33,90 Gcal on 8 November in the import, because the sample has no refused line;
- all other addresses (their heat is that of other months of the sample), organisations, suppliers, people, mail addresses, file names, the serial numbers other than 19503113;
- the price of a meter, 300 ₽ a month and 3 000 ₽ a year. The price of a building is the example of the specification. Neither is a decision about the price.

The month and the buildings show a company with 50 buildings, the organisation and the subscription one with 9. Each picture is right by itself; together they are not one customer.

## New components

| Component | Made from |
| --- | --- |
| **Table** | surface `background-content`, lines `border`, text 15/22, heads 13/18 in `text-secondary`. A symbol of the form (Тш, V1, Q) stands above its explanation in 15/22 medium, as on the paper. The wide table of days runs to the edges of its surface, small tables keep 20 px. The line above the totals is `border-over-background`. Zeros in a table of counts are `text-secondary`, heat is medium everywhere. Rows are 34 to 37 px high, 52 px in the list of the month, whose rows can have two lines; the list of files has as many lines as a file has results. In a dialog a head is one line |
| **Table of days on a phone** | the same; date and mark share the first column, which stays. Heat comes first. The right edge fades where there is more |
| **Mark of a day** | text 13/18 with an outline sign of 16 px. An estimated day is in italics on `background-secondary`, its mark a pill with a dashed line. A day that needs somebody has a line of 4 px at the left in the negative colour and, in the light theme, stands on `background-warning`; in the dark theme that is a neutral grey, so there is no fill. The open day is on `background-selected`, in the dark theme on `filter-field-background-selected`. A replaced value stands struck through in 13/16 below the new one |
| **State of a thing** (открыт, принят, черновик) | 15/22 in `text-secondary` with an outline sign of 18 px, no surface. One that needs somebody is in `text-primary` with a red sign. In the list of the month it is as small as the marks, 13/18, and on a phone the marks are as large as the states, 15/22 |
| **Attention block** | Alert's filled round sign at 24 px, a title of 18/24 medium, rows divided by `border`, a button of 42 px. "!" something changed, is missing or in the way, "x" unreadable, "?" somebody has to look; the green tick when nothing is in the way or something is done |
| **Note inside a surface** | `background-secondary`, radius 16, Alert's round sign at 20 px |
| **Panel beside the page** | 400 or 420 px on DTF's surface: the open day, what a payment costs, what a reset leads to, the fields of a profile. While a day is open the table keeps the date, the mark and five values; the panel has all eleven |
| **Dialog** | Modal at 520 px; the two that hold a table have 760 px. Two buttons of 48 px side by side, on a phone one below the other |
| **Line chart** | line of 2 px in `accent`; estimated days dashed with open dots; texts 13/18. Folded while a day is open or a correction is shown |
| **Line of time** | bars in `accent` and `accent-subtle`, a gap is a dashed outline. On a phone the texts move into the list below, which has the same colours |
| **Tabs with numbers** | DTF's Tabs, the number in 13/18 behind the word |
| **File upload** | a dashed line in `text-secondary`, radius 20, one minimal Button. While files are dragged, the page's edge is 4 px of `accent` over `accent-tint` |
| **Date and calendar** | a Field, and round days of 40 px on PopoverMenu's surface; the chosen day is filled with `accent` |
| **Bar for ticked rows, short notice** | PopoverMenu's surface and shadow; the notice has Alert's sign and a button to close or repeat |
| **Strip under the top bar** | `background-warning` over the whole width, one line, one button on `background-content`. Alert's filled red sign where something is wrong, a neutral sign otherwise. In the dark theme what is wrong stands on `negative-subtle`. In a support session the strip and a frame round the page have a line in DTF's rating colour |
| **Sentences on a page** | 15/22, the size DTF gives to details; in a dialog 17/26 as in Modal |
| **Page for signing in** | one surface of 400 px in the middle, 56 px below the top bar, on a phone the whole width |
| **More of a list** | DTF's "Показать ещё": `text-primary`, medium, with a chevron |
| **Fields of a profile** | labels in 15/22 medium above the fields, hints in 13/18 below. The titles of columns in the sample are DTF's text links in 13/18, because a click puts them into a field; its numbers stand at the right and its last column fades where the table goes on |
| **Raw line of a file** | 13/18, because it is a quotation; the part at fault is medium with a line of 2 px below it |
| **Numbers of an import** | 15/22 with the signs of the attention blocks, in their order; on a phone one number to a line |
| **Steps, empty page, progress** | a round outline of 28 px with the number; a round sign of 56 px, one sentence, one button; a bar of 6 px in `accent` on `border` |

## Where we leave DTF

| What | Why |
| --- | --- |
| Our own name and icons | DTF's may not be used (D-09) |
| Attention in the negative colour, not in orange | the only orange has about 1.9 to 1 on white. A sign and a word always stand with it |
| Green signs in `positive-strongest`, the negative button in `negative-strongest` | contrast |
| Text that DTF sets in `text-tertiary`, placeholders, outlines of checkboxes and radios: `text-secondary` | contrast |
| An error under a field: text in `text-primary`, only the sign is red | contrast |
| Dark theme: primary buttons and numbers in badges on `accent-strongest`; warning signs in the light theme's negative, `#f0303d`; links on a tinted surface in `text-primary`, underlined | contrast |
| Links in tables are at least 24 px high | target size |
| Numbers in badges instead of a dot | a dot says by its colour alone that something waits, and not how much |

The arrangement of the pages is decided in [screens.md](../spec/screens.md), not by DTF:

| What | Why |
| --- | --- |
| No right column, the page uses the whole width; only the account keeps 640 px | the table has 13 columns |
| Organisation and search in the middle of the top bar; back and search at its sides on a phone | the same places with our content |
| On a phone the totals come before the days, the chart last | there one checks the state, one doesn't compare days |

Every text has at least 4.5 to 1 and every sign 3 to 1, inactive buttons aside; every target is at least 24 px in both directions. Measured by a script on all boards, in both themes.

## Motion

What moves, how fast and in which order is decided in [screens-motion.md](../spec/screens-motion.md). On the page [Motion](https://claude.ai/artifact/2VFaVANL4bJ4MpuswTVqLe#page-motion) of the design it can be played on the approved screens. Press the small triangle above a board, and the board reacts to clicks; then "Play" inside it runs the whole scene, "5× slower" shows how it is made, and most of what one would click there can be clicked. Nothing starts by itself. There are no pictures of these boards here, because a still picture shows nothing of them.

| Board | Plays |
| --- | --- |
| [Opening a day](https://claude.ai/artifact/2VFaVANL4bJ4MpuswTVqLe#artboard-MotionDay) | the row stays under the pointer, the panel comes, a value taken from the file is lit in both places, four days further by key, closing |
| [The last obstacle, closing, the journal](https://claude.ai/artifact/2VFaVANL4bJ4MpuswTVqLe#artboard-MotionClose) | the tick and the ring, the dialog, the journal being made and ready, the notice |
| [Months, groups, closing several](https://claude.ai/artifact/2VFaVANL4bJ4MpuswTVqLe#artboard-MotionMonth) | the arrows, the line of the tabs, the bar for ticked rows, six periods closed one after another, the rows that leave |
| [Dropping files](https://claude.ai/artifact/2VFaVANL4bJ4MpuswTVqLe#artboard-MotionFiles) | the edge, three new files from upload to result, the number beside "Файлы". A file of your own can be dragged over it; it goes nowhere |
| [Every movement by its name](https://claude.ai/artifact/2VFaVANL4bJ4MpuswTVqLe#artboard-MotionParts) | each entry of the table in the document by itself |
| [On a phone](https://claude.ai/artifact/2VFaVANL4bJ4MpuswTVqLe#artboard-MotionPhone) | the bar at the bottom, a dialog from the lower edge |

Made up for them: a check on 14 October as the last obstacle, three file names, the pauses of the server (0.9 s for closing, 2.4 s for the journal). The arrows of the month change only its name, and after "Взять из файла" the sentence about the correction keeps its old figure.

Where the motion leaves DTF:

| What | Why |
| --- | --- |
| Dialogs, sheets and faded parts also have a motion for leaving | DTF lets them vanish, and one doesn't see where one is again |
| The panel, `move`, `digit`, `highlight`, `notice` | DTF has no table, no panel and no figure that changes in front of the reader; they follow Telegram and Google |
| With less motion fades and colours stay; DTF switches everything off | they still say what has changed |
| The bouncing sign and bar only on a phone, as in DTF; the ring only for a period that can be closed | a tool for work, not a feed |

## The review

The studio's `design-reviewer` compared pictures with DTF's own at the same width: at most three rounds, and in each only what had failed or changed.

| Pairs | First | Second | Third |
| --- | --- | --- | --- |
| Period and import, 4 | 0 pass | 2 of 4 | 1 of 2 |
| All other screens and that import on a phone, 118 | 59 of 116 | 31 of 59, two of them new | 19 of 28 |

Nine pictures failed the third time as well. What was wrong is corrected, but **nobody has scored the corrected pictures:**

| Picture | What failed | Now |
| --- | --- | --- |
| [Files](screens/files.png), [phone](screens/files-phone.png), [dark](screens/files-dark.png) | a file with refused lines had nothing to press; on the phone all its data stood in one line | the name is a link, "Посмотреть" leads to the lines; house, days and date stand apart |
| [Profile of a meter](screens/device-profile.png), [dark](screens/device-profile-dark.png), [tried](screens/device-profile-tried.png) | three columns of the sample were missing without a sign; the first day was a sentence | the table scrolls and says so; the first day is a table |
| [Checking a payment](screens/pay-checking.png) | grey bars that looked like missing text | the form the result will have |
| [Closing the organisation](screens/close-org.png) | one had to type « » | any quotation marks count ([accounts.md](../spec/accounts.md)) |
| [A building on a phone](screens/building-phone.png) | numbers broken across two lines; what the journal lacks stood at the bottom | each value on its line; what is missing comes before the periods |

Corrections after a round also touched shared parts of pictures that had passed. Those were measured again and looked at, not scored again. [While they are closed](screens/month-closing.png) got a shorter sentence and an inactive button for closing it when the motion was written.

The boards that move were not scored: the reviewer compares still pictures. Names, times and curves of every motion were read from the running browser and equal the document's.

## The pictures

"Part" is a dialog or a panel without its page.

### A period

| Screen or state | Pictures |
| --- | --- |
| Period, October 2026 | [computer](screens/period.png), [phone](screens/period-phone.png), [computer, dark](screens/period-dark.png), [phone, dark](screens/period-phone-dark.png) |
| Period, June 2026, not ready | [computer](screens/period-blocked.png), [phone](screens/period-blocked-phone.png), [computer, dark](screens/period-blocked-dark.png) |
| Period with a day open | [computer](screens/period-day.png), [computer, dark](screens/period-day-dark.png) |
| Closing a period | [computer](screens/period-close.png), [computer, dark](screens/period-close-dark.png) |
| A day without readings | [part](screens/day-estimate.png) |
| A day a check asks about | [part](screens/day-check.png) |
| Typing a day | [part](screens/day-entry.png) |
| Readings changed after closing | [computer](screens/period-correction.png), [computer, dark](screens/period-correction-dark.png) |
| Closed, corrected journal ready | [computer](screens/period-closed.png), [phone](screens/period-closed-phone.png) |
| Marking as sent | [phone](screens/journal-sent-phone.png) |
| States of a journal | [part](screens/journal-states.png) |
| Naming a cause | [part](screens/cause-dialog.png) |
| Dialog: marking as sent | [part](screens/sent-dialog.png) |
| Marking as returned | [part](screens/returned-dialog.png) |
| Moving the end | [part](screens/move-end.png) |
| Splitting a period | [part](screens/split-dialog.png) |
| Heat from the supplier | [part](screens/supplier-heat.png) |
| The menu of a period | [part](screens/period-more.png) |

### The month

| Screen or state | Pictures |
| --- | --- |
| Month, decisions first | [computer](screens/month.png), [phone](screens/month-phone.png), [computer, dark](screens/month-dark.png), [phone, dark](screens/month-phone-dark.png) |
| Waiting for readings | [computer](screens/month-wait.png) |
| Periods ticked for closing | [computer](screens/month-ticked.png), [computer, dark](screens/month-ticked-dark.png) |
| What will be closed | [computer](screens/month-close-dialog.png) |
| While they are closed | [part](screens/month-closing.png) |
| Files dragged over the page | [computer](screens/month-drop.png) |
| After an upload | [computer](screens/month-uploaded.png) |
| Nothing in this group | [computer](screens/month-empty.png) |
| Before the first period | [computer](screens/month-before.png) |
| The first day | [computer](screens/month-first.png), [phone](screens/month-first-phone.png) |
| Loading | [computer](screens/month-loading.png) |
| Error | [computer](screens/month-error.png) |

### Files

| Screen or state | Pictures |
| --- | --- |
| Import, accepted | [computer](screens/import.png), [phone](screens/import-phone.png), [computer, dark](screens/import-dark.png) |
| Files | [computer](screens/files.png), [phone](screens/files-phone.png), [computer, dark](screens/files-dark.png) |
| No files yet | [computer](screens/files-empty.png) |
| Unknown meter | [computer](screens/import-meter.png), [computer, dark](screens/import-meter-dark.png) |
| Day or month first | [computer](screens/import-dates.png) |
| While it is read | [computer](screens/import-reading.png) |

### Buildings and meters

| Screen or state | Pictures |
| --- | --- |
| Buildings | [computer](screens/buildings.png), [computer, dark](screens/buildings-dark.png) |
| A building | [computer](screens/building.png), [phone](screens/building-phone.png), [computer, dark](screens/building-dark.png) |
| No building yet | [computer](screens/buildings-empty.png) |
| Adding a building | [computer](screens/building-add.png) |
| Replacing or resetting a meter | [computer](screens/meter-reset.png) |
| Another closing day | [part](screens/closing-day.png) |
| Taking a replacement back | [part](screens/undo-replace.png) |
| Archiving | [part](screens/archive-dialog.png) |

### Organisation

| Screen or state | Pictures |
| --- | --- |
| General | [computer](screens/org-general.png) |
| Members | [computer](screens/org-members.png), [phone](screens/org-members-phone.png), [computer, dark](screens/org-members-dark.png) |
| Suppliers | [computer](screens/org-suppliers.png) |
| Support, access open | [computer](screens/org-support.png), [phone](screens/org-support-phone.png) |
| Support, no access | [computer](screens/org-support-none.png) |
| Record of changes | [computer](screens/org-history.png), [computer, dark](screens/org-history-dark.png) |
| Inviting | [part](screens/invite-dialog.png) |
| Removing a member | [part](screens/remove-member.png) |
| Opening an access | [part](screens/open-support.png) |
| Closing the organisation | [part](screens/close-org.png) |

### Subscription

| Screen or state | Pictures |
| --- | --- |
| Subscription | [computer](screens/subscription.png), [computer, dark](screens/subscription-dark.png) |
| Paying | [computer](screens/pay.png), [phone](screens/pay-phone.png), [computer, dark](screens/pay-dark.png) |
| Checking the payment | [computer](screens/pay-checking.png) |
| Paid | [computer](screens/pay-done.png) |
| A payment still open | [computer](screens/pay-open.png) |
| Adding buildings | [part](screens/add-units.png) |
| Fewer at the renewal | [part](screens/fewer-units.png) |

### Signing in and account

| Screen or state | Pictures |
| --- | --- |
| Signing in | [computer](screens/sign-in.png), [phone](screens/sign-in-phone.png), [computer, dark](screens/sign-in-dark.png) |
| Signing up | [part](screens/sign-up.png) |
| After signing up | [part](screens/letter-sent.png) |
| Forgotten password | [part](screens/forgot.png) |
| New password | [part](screens/new-password.png) |
| Accepting an invitation | [part](screens/invitation.png) |
| Account | [computer](screens/account.png), [computer, dark](screens/account-dark.png) |

### Platform administration

| Screen or state | Pictures |
| --- | --- |
| Device models | [computer](screens/devices.png) |
| A device profile, one field missing | [computer](screens/device-profile.png), [computer, dark](screens/device-profile-dark.png) |
| A device profile, tried | [computer](screens/device-profile-tried.png) |
| Forms | [computer](screens/forms.png) |
| A form with a mistake | [computer](screens/form-edit.png) |
| A form, tried | [computer](screens/form-tried.png) |
| Payments | [computer](screens/payments.png) |
| A payment by invoice | [part](screens/invoice-dialog.png) |
| Accesses | [computer](screens/accesses.png) |

### Frame, messages, states

| Screen or state | Pictures |
| --- | --- |
| Messages | [computer](screens/messages.png), [phone](screens/messages-phone.png), [computer, dark](screens/messages-dark.png) |
| Menu of organisations | [computer](screens/org-menu.png) |
| Account menu | [computer](screens/account-menu.png) |
| Search | [computer](screens/search-results.png) |
| Menu | [phone](screens/menu-phone.png) |
| Strips under the top bar | [computer](screens/strips.png), [computer, dark](screens/strips-dark.png) |
| Short notices | [part](screens/notices.png) |
| Choosing a date | [part](screens/calendar.png) |
| Leaving with unsaved changes | [part](screens/leave-dialog.png) |
| Not found, or no access | [computer](screens/not-found.png) |
| Part of the system is down | [computer](screens/unavailable.png) |
| Seen by support | [computer](screens/support-view.png) |
| Seen by a viewer | [computer](screens/viewer-view.png) |

