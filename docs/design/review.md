# The review

Summary: how the screens were checked: the parts and boards by script, the earlier pictures by `design-reviewer`, and what nobody has checked.
Read this when: you doubt a picture, or review the screens again.

## What the pages lack

On 1 January 2027 the owner decided: **the pages are rebuilt after the specification, with the components we have.** They work; a new one is made only [when it is needed](components.md#when-a-new-one-is-needed). `/screens` does it and keeps this list until it is empty.

[The month and a period](#the-month-and-a-period-rebuilt) are done. The rest of this list is what one look found, not a full comparison. The pictures of 30 December 2026 on the other pages are older than most of the rules.

| Wrong | Because |
| --- | --- |
| [The notice](screens/frame/notices.png) "Нет соединения" has "Повторить" | it is sent again by itself (`PAGE-18`) |
| [What support sees](screens/frame/support-view.png) has "Подписка" in its menu | only administrators see it ([who may do what](../spec/customers/access.md#who-may-do-what)) |
| Neither the account nor the organisation has the switch for mails about work | `MSG-04` |
| [The first public page](screens/public-site/README.md) shows the month as it was before, with other groups and numbers | it is to show the product |

Not drawn:

| Where | States |
| --- | --- |
| [Dropping files](behaviour.md#dropping-files) | refused at once, because empty or too large |
| [States of a page](../spec/system/frontend.md#the-states-of-a-page) | loading, failed, and figures that may be old, for every page but the month and a period |
| The owner's window, 1100 by 530 | every page but the month and a period |
| A new organisation, `/organisations/new` | its own page; only `/start` is drawn |

## The month and a period, rebuilt

On 1 January 2027 both pages were thought through again from their rules. The owner approved the proposal, and it was carried to all their states: 21 boards are new, about 100 changed, among them those that show one of the two pages behind a dialog.

**The month** answers: which building do I begin with, and how much is left?

| What moved | Because |
| --- | --- |
| The seven groups and "Без периода" stand beside the rows, always in sight. Before, "Ещё 3" hid three of them at 1 100 px | `PAGE-04`, `MANY-04`, `MANY-09` |
| Only the first row has a filled button; the others have a link | one filled button in a view |
| The date stands below the next step; rows follow the date, then the address; "46 журналов" is a link | `MANY-08` |

Not taken: tabs (they hide groups), all groups below each other (the fourth begins after 40 rows), columns as on a board (no room for heat and marks), the groups in the product's menu (it would change from page to page), seven large numbers above the rows (two rows less in the first screen).

**A period** answers: is it finished, what is missing, can the figures be right? It kept its order.

| What moved | Because |
| --- | --- |
| Symbol and unit share a line in the head of the days, which stays in sight | one reads 31 rows of 11 values |
| The title counts the questions; they stand in the order of [the specification](../spec/journal/month.md#what-keeps-a-period-open), the first with the filled button, or none while a day is open | the next step is one |
| "Закрыть период" is there from the start, inactive until nothing is in the way | one sees what the questions lead to |
| The line of the estimate says from which day on the archive has the reading | one knows when to come back |

Not taken: the questions beside the days (only 5 of 11 values would fit), tabs for days, totals and journal, and folding the days without a question, because both hide what is to be compared.

**The first row of work ends higher** at 1 100 by 530: at 270 px instead of 324 on the month, at 267 instead of 322 with rows ticked, at 435 instead of 467 on a period that can be closed, and at 481 instead of 531 on one with questions.

**Checked by script:** all boards of both pages at 1 280 px, in the owner's window and at 320 px: parts, overflow, contrast, targets, names and times; every kind of element under the pointer and pressed; what stays in sight while scrolling; the groups and the questions of a period by mouse and by key. That found that the groups on a phone didn't open by key; they do now. **Looked at:** the main states, the new ones, four phones and the dark theme. **Played in Chrome** on the owner's computer: groups, and opening a day from its question.

**Not checked:** the times under "Good when" with a real keeper, Safari and Firefox, a screen reader. No reviewer has scored the pictures, because the owner wants none.

## All screens made of DTF's own parts

On 28 December 2026 the owner saw that some components had drifted from DTF. All 139 boards of the product and of the first public page were built again from parts taken out of DTF's files, and every picture here was rendered again. [DTF's parts, taken apart](parts.md#how-we-know-that-they-are-the-same) says how the parts and the boards are compared.

- **Used by hand,** by a script that presses, types and drags: the boards that move, 52 checks, and the first public page, 306 checks at 1 280, 1 097, 768 and 390 px, with and without motion. The last run found nothing. The page and one board that moves were also played in Chrome on the owner's computer.
- **What leaves and what the pointer touches.** The owner missed motions for leaving and transitions under the pointer. Two scripts now look for both on every board ([how](parts.md#how-we-know-that-they-are-the-same)). The first run found nearly every colour under the pointer changing at once, as in DTF, and content that was replaced, a table, a page, a sentence, gone in one frame. All of it is corrected.
- **Every text against its earlier version,** by a script on all 139 boards, 23 000 texts: its words, place, size, weight and colour. It found what the eye had passed over: the roles were gone from the organisation's menu, the chosen row from the search, and the button of the search, the cross of a notice and two links had no name for a screen reader. All of it is back, and the check of the boards now refuses a control without a name.
- **Looked at** beside the picture it replaces: about half of the boards, of every kind.
- **No reviewer has scored the rebuilt pictures,** because the owner wants none. The scores below are those of the pictures before.

What one can see of it, all of it now as in DTF; no text and no figure has changed:

| Where | Before | Now |
| --- | --- | --- |
| Name of the organisation in the top bar | 17/26/500 | 15/22/400 |
| Title that stands alone above a page: files, the organisation, houses while there are none | a surface of 74 with 20/26/500 | a strip of 56 with 17/26/500 |
| "Показать ещё" | black, medium | a blue link |
| Numbers behind the names of tabs | medium | regular |
| Search | began where the arrow back stands | begins behind it |
| Menu of a period, menu of organisations | a line before the last entry | none |
| Account menu | "как в системе" at the right | below "Оформление" |
| Notice of two lines | sign and link in its middle | at its first line |
| Phone, a strip with buttons | the buttons below the title | one short button beside it, several at the end of the surface |

## The month, redrawn from its specification

On 30 December 2026 the period, a day, what a file has done and a correction were drawn again after [the month](../spec/journal/month.md#pages): 45 boards new or rebuilt, 36 more with new figures or with the new page behind a dialog, and the boards that move. **No reviewer has scored them,** because the owner wants none.

- **Figures come from the reference results by script,** none is typed. [What is made up](README.md#what-is-made-up-in-the-pictures) is listed.
- **All 177 boards that stand still against the parts,** 1 280 and 360 px wide, the changed ones also at 1 100: only the lines that the check expects.
- **Under the pointer and pressed,** every kind of element on all 183 boards: nothing changes or vanishes without a motion.
- **The first screen** at 1 100 by 530 px shows address, days, state, heat and the next thing to do, on all states of the period. Measured by script.
- **Played in a window of Chromium,** and by script with less motion: opening a day, taking the value from the file, closing, the line for October, unfolding the chart. That showed that Escape no longer closed a day after its button had gone; it does now.
- **Looked at,** each at its own size: all boards of these four pages, light, dark and on a phone.

**Not checked:** the times under "Good when" with a real keeper, Google Chrome (it isn't installed on this computer), Safari and Firefox, a screen reader, and typing a day by keyboard alone, which only the built page can show.

**The pictures** of these boards were taken at four times their size and scaled down, because Windows on this computer draws letters without smoothing now. The other pictures are the earlier ones. Letters may look slightly lighter.

## The rounds of the reviewer

The studio's `design-reviewer` compared pictures with DTF's own at the same width. The first version had three rounds, in each only what had failed or changed. It didn't notice the drift in sizes, because it judges pictures by eye. So all boards were measured and redrawn, and then it scored a selection twice more.

| Pairs | First | Second | Third |
| --- | --- | --- | --- |
| Period and import, 4 | 0 pass | 2 of 4 | 1 of 2 |
| All other screens and that import on a phone, 118 | 59 of 116 | 31 of 59, two of them new | 19 of 28 |
| Redrawn to DTF's sizes, 22 of the 126 | 20 of 22 | 8 of 11, two of them new | |

These failed in their last round. What was wrong is corrected, but **nobody has scored the corrected pictures**, except the list of files, which has passed since:

| Picture | What failed | Now |
| --- | --- | --- |
| [Files](screens/files/files.png), [phone](screens/files/files-phone.png), [dark](screens/files/files-dark.png) | a file with refused lines had nothing to press; on the phone all its data stood in one line | the name is a link, "Посмотреть" leads to the lines; house, days and date stand apart |
| [Profile of a meter](screens/platform/device-profile.png), [dark](screens/platform/device-profile-dark.png), [tried](screens/platform/device-profile-tried.png) | three columns of the sample were missing without a sign; the first day was a sentence. After the redrawing: two inactive buttons without a reason | the table scrolls and says so; the first day is a table; the reason stands beside the buttons |
| [Messages](screens/frame/messages.png), [dark](screens/frame/messages-dark.png) | the open bell looked closed | it is lit and turned as in DTF |
| [Adding a building](screens/buildings/building-add.png) | the example of an error had a letter that looks like a digit | "около 30 070" |
| [Checking a payment](screens/subscription/pay-checking.png) | grey bars that looked like missing text | the form the result will have |
| [Closing the organisation](screens/organisation/close-org.png) | one had to type « » | any quotation marks count ([Closing an organisation](../spec/customers/leaving.md#closing-an-organisation)) |
| [A building on a phone](screens/buildings/building-phone.png) | numbers broken across two lines; what the journal lacks stood at the bottom | each value on its line; what is missing comes before the periods |

Redrawing and corrections also touched the pictures that weren't scored again. They were measured and looked at, all 126. That last look found what no check had: a broken strip, titles for signing in at the left instead of in the middle, and grey buttons on a grey box, among them the choice between two values of [a day](screens/period/period-day.png). They are corrected, and every button and field is now compared with the ground behind it. [While they are closed](screens/month/month-closing.png) got a shorter sentence and an inactive button for closing it when the motion was written.

The boards that move were not scored: the reviewer compares still pictures. Names, times and curves of every motion were read from the running browser and equal the document's.

## The first public page

The owner refused the first look of the public pages (28 December 2026), so its scores are gone with its pictures. The page that took its place is made of the dashboard's parts. DTF has no such page to compare it with: the `design-reviewer` got each part of the page, what it has to say, and the picture of the product it borrows from. A part passes with 4 of 5 in every column.

| Part | First | Second | Third | What failed |
| --- | --- | --- | --- | --- |
| First window | pass | pass | | |
| [Its states](screens/public-site/README.md) | failed | failed | pass | the panel covered the values it questions; then grey labels smaller than the product's |
| Step 1 and the three cards | failed | pass | | 120 blank squares; house and letter that contradicted the window above |
| Steps 2 to 4 | failed | failed | pass | the journal was cut off, then too small to read; the corrected journal came without "Закрыть заново"; other signs for the states than the product's |
| Trust and price | failed | failed | pass | a line on the trial beside the sum of the subscription; labels of the fields |
| Questions, end, foot | pass | | | |

**Not scored again** after the third round, but measured and looked at: in step 2 a value typed by hand leaves the line of the file as it was; in step 3 the sentence no longer speaks of downloading; in step 4 the state of the journal stands above the chart, so that it is in sight in a low window; the slider is as wide as the field above it; a value refused in the panel of the day has the product's sentence below its field.

Measured by script at 1 280 px in both themes and at 1 097 px: every text, at rest and with the pointer on each of 44 controls, has at least 4.5 to 1 against what lies behind it, from 24 px on 3 to 1. Played in Chrome in a window of 1 097 by 490 px: every button of the window, of the four steps, of the cards, the price and the questions, with values typed into its fields.

What the reviewer left to taste: the panel of the day has a chart where the product shows the other values; the price has a slider that the paying page lacks; the rounded cut-out lies on a square sheet; the form's empty fields are empty here too.

**Not checked:** Safari and Firefox, a screen reader, and the limits for the weight and speed of a page, which only the built page can show.

## The other public pages

Drawn on 30 December 2026, after the owner had approved the direction, from the same parts. No reviewer has scored them, because the owner wants none. Checked by script on all 24 boards of the public pages: every part against the same part alone, contrast of at least 4.5 to 1 at rest, targets, names, and motions of at least 150 ms. Only the left column in the window of scene 1 differs from its part, on purpose: it has less padding there.

- **Used by hand,** by a script at 1 920, 1 280, 1 097, 1 000, 768, 360 and 320 px, with and without motion, 333 checks: no page is wider than its window, the contents lead to their part and mark it, a column explains itself by mouse and by keyboard, and the calculator gives the right sum. Played in Chrome on the owner's computer: prices, the guide, the article, and the first page on a phone.
- **The first page on a phone and a tablet had faults** that nobody had seen, because it had been drawn at 1 280 px only: an address that ran into the heat, a link cut off, the name in the middle of the head, no button in it, and the enlarged corner of the journal cut off. They are corrected.

## The working screens that changed with the public pages

Signing up with the consent (3 pictures), an invitation, paying with the offer (3), adding buildings and `/start` without an organisation (3) belong to the dashboard and keep their look. The same reviewer scored them: 11 of 11, and 9 of 9 of those that had changed afterwards. In the offer's terms houses bought for the next term seemed to work at once; they work from its first day.
