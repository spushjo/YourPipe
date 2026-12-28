# The review

Summary: what `design-reviewer` scored, what failed in its last round, and which pictures nobody has scored since they were corrected.
Read this when: you doubt a picture, or review the screens again.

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
| [Closing the organisation](screens/organisation/close-org.png) | one had to type « » | any quotation marks count ([Organisations, members, buildings](../spec/modules/accounts/organisations.md)) |
| [A building on a phone](screens/buildings/building-phone.png) | numbers broken across two lines; what the journal lacks stood at the bottom | each value on its line; what is missing comes before the periods |

Redrawing and corrections also touched the pictures that weren't scored again. They were measured and looked at, all 126. That last look found what no check had: a broken strip, titles for signing in at the left instead of in the middle, and grey buttons on a grey box, among them the choice between two values of [a day](screens/period/period-day.png). They are corrected, and every button and field is now compared with the ground behind it. [While they are closed](screens/month/month-closing.png) got a shorter sentence and an inactive button for closing it when the motion was written.

The boards that move were not scored: the reviewer compares still pictures. Names, times and curves of every motion were read from the running browser and equal the document's.

## The first public page

There is no DTF picture to compare with. The `design-reviewer` got every scene with its row in [Look of the public pages](../spec/public-site/look.md) and two screens of the product, and judged whether the scene says what its row says, looks like the same company, and is legible. A scene passes with 4 of 5 in every column.

The page was put together from two proposals. After three rounds five of the seven scenes had passed in A and three in B; the owner then chose scene by scene. This is [the page that came of it](screens/public-site/page.png):

| Scene | First round | Second round |
| --- | --- | --- |
| 1. File to journal | failed: the estimated days too small to see, the sheet unlike the form | pass |
| 2. A heap of files | failed: six files drawn and seven counted, sheets covering each other's numbers, a button as heavy as the one for the trial | pass |
| 3. The days came later | failed: "расчёт" beside figures that were real by then; nothing said that the edge can be moved | pass |
| 4. All buildings | failed: a sentence that didn't fit the three groups | pass |
| 5. Price | pass | not scored again; since then the switches have sides of equal width, the prices stand in the middle of their columns with the ring round the figure alone, and a sum from a million on is set smaller so that it stays on the slip |
| 6. Trust | pass | pass |
| 7. Questions, the end | pass | pass for the end; the questions are unchanged but for one word |

After the second round four small things were corrected and **not scored again**: a button 3 px past the margin, a touched letter on a sheet, the pole of the flag, and the width of the mark in scene 3.

The reviewer judges stills. The motion was made anew after its last round, because the owner found it clunky; at rest the page is the same, and the motion was checked by playing it in Chrome.

The owner then found words that could not be read, which neither the reviewer nor the check had seen: both had looked at the page at rest and at 1 280 px. The check now photographs what lies behind every word except those on the two tilted journals, from 1 000 to 1 920 px, and measures all 41 links and buttons at rest, under the pointer and pressed. It found 14 faults of contrast on blue, words under the sheet of scene 1 at 1 024 and 1 097 px, and in a narrow window a cut label and a covered digit in scene 3. None is left. The rules are in [Words that can always be read](../spec/public-site/look.md#words-that-can-always-be-read).

What the reviewer still found and left to taste: scenes 3, 4 and the questions are centred while the others stand at the left; the grey ground of scene 2 runs into scene 3; the sheets of the urgent pile are larger than the others; the figures on the first sheet are small, about 9 px.
