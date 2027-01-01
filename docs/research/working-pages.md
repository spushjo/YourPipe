# How people work through many buildings, tables of numbers and files

Research of 30 December 2026, for whoever writes the specification and builds from it. It changes no decision: what it says against one is marked **For the owner**.

The approved pages were walked through with the design's own boards in a window of 1100 by 530, which is what the owner sees. "First screen" means what stands there before anybody scrolls. The example is a keeper with 50 buildings. The look is approved, so the findings concern the flow and what is shown.

## What changes for our product

1. **Closing many periods at once is solved; everything after it is not.** Each journal is downloaded and marked as sent on its own page. By our count that is 5 clicks a building, about 250 for 50. This is where the evening goes.
2. **The corrected journal of last month stops closing at once.** November can't be closed until October's corrected journal is marked as sent, so printed, signed and delivered. If all buildings are like the sample, about 38 of 50 wait for that every month.
3. **"Look at every building" is no safeguard.** People who search a spreadsheet for errors find about 60 % of them. The dialog has to put the unusual buildings first and say why they are unusual.
4. **Nothing compares a building with its month before.** That is the check accountants use. A plain limit in per cent would cry wolf, though: it would have fired in 8 of the sample's 13 changes of month at 15 %.
5. **The first screen shows the frame, not the work.** On the page of the month it holds one building, on the page of a period no day at all.
6. **A typed day needs its check while it is typed.** The checks we have stop only half of all single typing slips, and only after saving.
7. **After an upload nobody sees what is still missing.** The page counts files. A keeper thinks in buildings: which of my 50 have none, and whose file ends too early?

Point 2 concerns D-25, so the owner decides it. Three smaller ones are the owner's as well, because they add stored data or a request to the API: [an upload kept as one thing](#importing-many-files), [downloading and marking several journals](#closing-many-things-at-once) and [a note on a period](#coming-back-after-an-interruption).

## Seeing what needs me

**Order by harm, count what is affected, hide nothing silently.**
Source: Google Merchant Center, [the "Needs attention" tab](https://support.google.com/merchants/answer/12476548) and [the page of one issue](https://support.google.com/merchants/answer/16431300).
What it says: three cards name the issues with the biggest impact, each with the number of products. Below is the full list with filters and a download. A switch hides issues of low impact. The page of an issue holds the cause, the way to solve it, its impact and examples.
For us: the groups with numbers do this well. What our numbers lack is harm. The first research found that [a missed due day costs the building its meter for the month](metering-rules.md#reading-window-deadline-and-missing-days), yet a late building without a problem stands two tabs further on.
Do: adopt the cause, the way out and the number of days on every row, which we have. That research asks for what isn't handed in yet to come first. So show buildings due within two days above the groups, whichever group they are in. Leave the switch that hides: what a keeper isn't shown, they believe doesn't exist.
Confidence: high for Google; the order is our judgement.

**The text and the picture of the month disagree about last month's correction.**
Source: [Many buildings](../spec/journal/many-buildings.md#the-page-of-the-month); [the approved picture](../design/screens/month/month.png).
What it says: by the text a period stands only in the month whose name it carries, and the page opens on the earliest unfinished month. The picture shows October of ул. Лесная, 12 among the rows of November.
For us: by the text, a keeper who has just uploaded November's files lands in October, and the work is split over two pages. The picture has it in one list.
Do: follow the picture: unfinished periods of earlier months stand first in "Нужно решение", with their month written out.
Confidence: high that they disagree; that one list is better is our judgement.

**The first screen holds one building of five and no day of 28.**
Source: our own measurement on the boards.
What it says:

| Page | First screen at 1100 by 530 | The work begins at |
| --- | --- | --- |
| Month | 1 of 5 buildings; the tab "Готово" is cut off | 366 px |
| Files | 3 of 7 files | 208 px |
| Period, nothing in the way | no day | 651 px, the totals at 1 436 px |
| Period with blockers | the blockers, no day | 670 px |
| Dialog for closing | exactly 6 buildings | with 12 it has to scroll |

All 13 columns of the days fit at 1100 px, although the text promises that only from 1 280 px on.
For us: title, search, the line about files and the tabs take two thirds of the window before the first address. On a period, the chart stands between the blockers and the days they talk about.
Do: in a low window, put title, month and search in one row, and the waiting files into the row of tabs. Start with the chart folded there. Say the period's heat in its head, so that nobody scrolls 1 400 px for it.
Confidence: high for the sizes. That keepers have windows like the owner's is a guess; ask.

**Say whose turn it is.**
Source: Google Search Console, [Page indexing report](https://support.google.com/webmasters/answer/7440203).
What it says: pages are grouped by reason. A column says whether the website or Google has to act, and a reason that is solved falls to the bottom with zero.
For us: our groups mix the two. "Нужно решение" is the keeper's turn. "Ждут показаний" is the keeper's too, if the meter is read by hand, and somebody else's, if the files come from a service company.
Do: keep the groups, and let the row in "Ждут показаний" name the last day read, so that the keeper knows which archive to ask for: "Показания по 19.11". Empty groups stay quiet at the end, as in the picture.
Confidence: high for Google.

**After one decision, the next building.**
Source: Gmail, [shortcuts](https://support.google.com/mail/answer/6594); NN/g, [Complex applications](https://www.nngroup.com/articles/complex-application-design/), 2020.
What it says: Gmail has a key that archives a message and opens the next one. NN/g finds that most users stay with the first way that works and never learn the faster ones, so these have to be shown where the work is.
For us: the arrows on a period lead to the same building's month before and after. From one problem to the next there is only the way back to the list.
Do: when the last blocker of a period is gone or it is closed, offer the next one of the same group by name: "Дальше: ул. Садовая, 4. Ещё 3". A button, not a key.
Confidence: high.

**One key without a modifier breaks an accessibility rule.**
Source: [WCAG 2.2](https://www.w3.org/TR/WCAG22/#character-key-shortcuts), 2.1.4, level A.
What it says: a shortcut of a single character must be possible to switch off or change, or work only while its part has the focus.
For us: `/` opens the search on every page, and nothing switches it off. We promise level AA. In the Russian layout the key gives another character anyway.
Do: keep Ctrl+K and drop `/`.
Confidence: high.

- **Take:** groups with numbers, the cause on the row, the next one by name. **Leave:** hidden low-impact issues, a set of shortcuts to learn, an email for every event.
- **It works when** a keeper opens the page and names the building to begin with in ten seconds, and goes from one solved problem to the next without the list.

## Checking a table of numbers

**A person who looks for errors finds about six in ten.**
Source: Raymond Panko, [spreadsheet inspection experiments](https://panko.com/ssr/InspectionExperiments.html), a table of nine studies.
What it says: 1 025 people found 60 % of the errors on average, between 37 and 67 % by study. Professionals did no better than students. Single slips were found more often than wrong logic, and in one study what was missing least of all.
For us: 11 values on 31 days are 341 numbers for each building. Our own sample is the proof: the wrong means stood on 12 sheets, and we know of nobody who noticed.
Do: let the program find and the person judge. The page names the days to look at. An omission, such as a day without a reading, always gets a sign. Never count "a person has looked" as a check.
Confidence: high for the experiments. They used formulas in spreadsheets; our tables hold readings.

**Compare with the month before, but don't let a percentage raise the alarm.**
Source: NN/g, [Data tables](https://www.nngroup.com/articles/data-tables/), 2022; Numeric, [flux analysis](https://www.numeric.io/blog/should-you-give-a-flux-about-flux-analysis), by a seller of such software; QuickBooks, [final review](https://quickbooks.intuit.com/learn-support/en-us/help-article/close-books/managing-final-reviews-books-close/L49bWsoML_US_en_US); [our sample](../discovery/evidence.md#heat-from-one-period-to-the-next).
What it says: comparing is one of the four jobs of a table, and it works when the values stand side by side. Accountants compare each account with the period before and explain what exceeds a sum **and** a percentage. Both together, because one alone lets something through or asks too often. QuickBooks lets the reviewer compare inside the report.
For us: nothing in our pages does this. In the sample, heat per day changes between −76 and +107 % from one period to the next, by more than 15 % in 8 of 13 cases and by more than 20 % in 6. All of that is season, not error.
Do: show heat per day beside that of the period before and the change, in the head of a period, in the group "Можно закрыть" and in the dialog, sortable by change. Per day, because periods last 6 to 32 days. No warning at first. A better yardstick is how the other buildings changed in the same days, since they had the same weather: with data from several customers, test that before it may warn.
Confidence: high for the figures, one building only. That keepers compare at all is our guess; question 3 of the [five](people-and-alternatives.md#five-questions-for-a-real-keeper) asks it.

- **Take:** marks where to look, values side by side, head and date in view. **Leave:** hiding and moving columns: the keeper knows the order from the paper. **Leave** sorting the days too.
- **It works when** somebody who is given a period with one planted error, such as a stopped flow meter, finds it within a minute. Plant three kinds and count.

## Importing many files

**The result belongs to the upload, not to the page one happens to be on.**
Source: Google Admin, [users from a CSV file](https://support.google.com/a/answer/40057).
What it says: a list of tasks opens and shows the progress. When it is done, a report comes by email, and the log with the errors can be downloaded.
For us: the strip "Принято 12, ждут решения 2" is gone when one leaves the page. The list of files then has 50 rows, one result each, and three of them fit on the first screen.
Do: keep an upload as one thing with one answer (**For the owner:** new stored data), and give it in buildings: "50 файлов. Показания есть у 47 домов из 50. У 12 архив кончается раньше срока. 2 файла ждут решения." Each part leads to its list. No email: the keeper sits in front of it.
Confidence: high.

**A file that ends too early gets a number, not a question.**
Source: [Many buildings](../spec/journal/many-buildings.md#the-page-of-the-month) against the [first](metering-rules.md#reading-window-deadline-and-missing-days) and [second](people-and-alternatives.md#the-last-days-of-the-month) research.
What it says: a period waits for readings only if none of its last five days has one. With one to four days missing at the end it can be closed with estimated days, and the row and the dialog say how many. The text does this on purpose, because of E-01.
For us: both earlier researches ask for a newer export before an estimate. If only the page of a period offers that, whoever closes many at once never sees it. It is no rare case: 10 of the 13 sheets end this way.
Do: name these buildings together right after the upload, while the meters can still be read again, with "Загрузить более новый архив" before "Закрыть с расчётом". In "Можно закрыть" let one filter by "есть расчётные дни".
Confidence: high for the gap.

**What our import does better, and must keep.**
Source: Google Analytics, [data import](https://support.google.com/analytics/answer/10071301); Google Drive, [upload](https://support.google.com/drive/answer/2424368) and [versions](https://support.google.com/drive/answer/2409045); GOV.UK, [error summary](https://design-system.service.gov.uk/components/error-summary/).
What it says: Analytics overwrites older data that has the same keys. Drive takes a file of the same name as a new version, and may delete a version after 30 days or 100 newer ones. GOV.UK wants every error listed on top and linked to its place, in the same words.
For us: we find the meter by the number inside the file and not by its name, ask before a typed value is replaced, open a correction where a sent number changes, and show the refused line with the faulty part underlined. Good lines are taken although others are bad.
Do: carry these five over into the new text as they are. They are fixed rules, not taste.
Confidence: high.

- **Take:** the upload as a task with one result. **Leave:** templates to fill in, a step for matching columns, and starting anew because of one bad line.
- **It works when** a keeper drops 50 files, among them one twice, one of an unknown meter and three that end early, and a minute later names the buildings that still need something.

## Correcting a value

**Typing once and looking at it is not a check.**
Source: Barchard's laboratory, University of Nevada, [Data checking](https://img.faculty.unlv.edu/lab/newsletter/issue3/data-checking/), its own summary of studies from 2011 on; [our test](../discovery/evidence.md#typing-slips-and-the-checks).
What it says: about 1 % of values typed once were wrong. Looking over them again left as many errors, typing them twice removed nearly all.
For us: a typed day has six values, so at that rate about one day in 17 holds an error. We tried 25 789 single slips on the 340 days with heat. The planned checks stop 50 % of them: every lost decimal point, 71 % of swapped digits, 40 % of digits off by one. A wrong heat that slips through is off by at most 0.33 Gcal. Wrong hours pass in 59 % of cases, and hours decide about the correction.
Do: no typing twice, because these days are few. Show beside the field what volume and temperatures give, and the values of the days around it. Run the checks on "Сохранить" and put the question into the form, not on the period afterwards. Say in words what the typed hours mean: "20 ч из 24, 4 ч потеряно". No check on jumps from day to day: [the rule against it](../spec/numbers.md#checks) has a good reason, and seeing the neighbours does the job.
Confidence: high for our test; medium for the 1 %, which comes from data in psychology. Every slip counted alike, although people make some more often.

**Keep the neighbours in sight while one day is edited.**
Source: NN/g, [Data tables](https://www.nngroup.com/articles/data-tables/), 2022.
What it says: in their tests people look at other rows while they edit one, to see what a normal value is. A dialog that covers the table takes that away; a panel at the side doesn't.
For us: the panel is right. But "Выбрать" and "Проверить" open it while the page stands at its top. At 1100 by 530 one then sees the panel beside the blockers, and the table begins 160 px below the window.
Do: whoever opens a day from a blocker is brought to its row, with some days before and after it.
Confidence: high for the source; seen on the [approved picture](../design/screens/period/period-day.png) in the owner's window.

- **Take:** the panel, the old value kept with its origin, a reason for each change. **Leave:** editing in the cells of the table: one slip of the hand would change a reported number.
- **It works when** of ten slips planted by dictation nine are questioned before the day is saved.

## Comparing two versions

**Only what changed, and the sum first.**
Source: Google Sheets, [what changed in a file](https://support.google.com/docs/answer/190843).
What it says: Sheets hides the rows that didn't change and offers to show them. A cell has its own history with who and when. Changes made by formulas don't show in it, and versions can be merged.
For us: the correction page already shows two changed days of 18 and begins with "48,19 → 48,09 Гкал", the reason and the file. The second day has a difference of 0,00 in heat and eight others that aren't zero. That is much for a keeper and right for the supplier.
Do: keep the page. When many buildings have a correction, the list must carry the same sentence, so that small ones can be judged there: "22 и 23.10: расчёт → показания, −0,10 Гкал". Leave merged and deleted versions to Google: a sent journal is kept whole (D-25).
Confidence: high.

- **Take:** hidden unchanged rows, the history of one value. **Leave:** a dot for "changed since your last visit": our messages do that.
- **It works when** the keeper answers "почему на 0,10 меньше?" from the first screen.

## Closing many things at once

**A question that is asked 40 times is not read.**
Source: NN/g, [Confirmation dialogs](https://www.nngroup.com/articles/confirmation-dialog/), reviewed in August 2026; Material Design 2, [Confirmation](https://m2.material.io/design/communication/confirmation-acknowledgement.html); WCAG 2.2, 3.3.4; Xero, [bank reconciliation](https://www.xero.com/au/accounting-software/reconcile-bank-transactions/).
What it says: ask before what can't be undone and never for routine. Be specific, and spend the attention on the unusual case, such as a payment twice as high as usual. WCAG asks that legal and financial data can be undone, checked or confirmed. Xero settles alone only what it is highly confident about, says why, and leaves the rest to a person.
For us: closing can't be undone, so one dialog with the figures is right. But it lists all buildings alike, in the order of the page, under "Посмотрите каждый дом". With 40 rows, a building with four estimated days stands between 39 that have none.
Do: sort the dialog. First what differs, with the reason: estimated days, typed days, a large change of heat per day, empty contract data. Then "Остальные 28: все дни с показаниями" as one line that opens. Keep total and button in view while the list scrolls. Don't close anything without a person, although Xero does: a person signs our paper.
Confidence: high for the principle; which differences count is ours to test.

**Closing 40 periods must not hold the keeper on the page.**
Source: NN/g, [Progress indicators](https://www.nngroup.com/articles/progress-indicators/), 2014; Google Admin, as above.
What it says: from ten seconds on, people need to see how far it is, best as "3 of 50", so that they can decide to do something else meanwhile. Admin goes on by itself and reports at the end.
For us: the browser sends one request after another, and the page says "Готово 12 из 40. Не уходите со страницы". The count is right, the second sentence is the problem. Whoever leaves, or whose laptop falls asleep, has closed some and not others. Nothing breaks, since each period is closed whole or not at all, but the keeper has to find out where it stopped.
Do: keep the count. If it stops, say on return how many are left and offer to go on. Whether the server should take the whole list instead is for step 3: **For the owner**, as it changes the API.
Confidence: high for the source; how long 40 take is not measured.

**After closing, the same way for downloading and marking.**
Source: our count on the approved pages; NN/g, [Data tables](https://www.nngroup.com/articles/data-tables/), on acting on several records.
What it says: ticks are specified for closing only. For each journal a keeper opens the period, downloads the PDF, marks it as sent, confirms, and goes back: 5 clicks, 250 for 50 buildings, and 50 files to print one by one. A corrected journal takes 7, because it is closed again first.
For us: the aim is a median of [4 minutes](../spec/operations/launch.md#whether-it-succeeds) a building. Nothing else in the month is as repetitive.
Do: **For the owner:** in "Не отправлены" let several be ticked: one PDF with all journals in the order of the list, for the printer; a folder with all Excel files, sorted by supplier; and "Отметить отправку" with one date for all. The supplier filter is already there, and one goes to a supplier with all their journals at once. Each journal keeps its own mark, and one that has changed since stays unmarked, with its reason, as in closing.
Confidence: high for the count. That journals are handed over in one pile is a guess; ask.

**The corrected journal makes closing at once the exception.**
Source: [Making and sending](../spec/journal/month.md#closing), the blocker `journals.earlier_unsent`, from D-25; E-01.
What it says: once a sent October has changed, November can't be closed until the corrected October is marked as sent.
For us: 10 of 13 sheets end in estimated days, so real readings will change about three journals in four, or 38 of 50. The evening then has two parts with a signature and a trip to the supplier between them. The second research found that the trade [settles the difference inside the next report](people-and-alternatives.md#the-last-days-of-the-month) instead. This is a second reason for it, from the keeper's side.
Do: **For the owner:** decide D-25 with this number in mind. If it stays, let November be closed when the corrected October is closed, not when it is sent: its closing reading is final by then. Both papers can then go to the supplier together. Also allow closing corrected periods several at once.
Confidence: high for the rule. The 38 assume that every building's archive ends early, as in the sample; an export on the 24th would make most of them vanish.

- **Take:** ticks, one dialog, results row by row, failures that stay. **Leave:** closing by rule, and a word to type in before closing, which NN/g keeps for rare actions.
- **It works when** a keeper with 50 ready periods has closed, printed and marked all of them in ten minutes, and out of three planted oddities has looked into all three.

## Coming back after an interruption

**Half of all work is interrupted, and what helps is a trace.**
Source: Mark, González and Harris, [No task left behind?](https://interruptions.net/literature/Mark-CHI05-p321-mark.pdf), CHI 2005, 24 office workers observed; GOV.UK, [Complete multiple tasks](https://design-system.service.gov.uk/patterns/complete-multiple-tasks/).
What it says: 57 % of the pieces of work were interrupted. 77 % of those were taken up the same day, on average after 25 minutes and with more than two other things in between. The authors ask systems to keep the state and to give cues for finding back. GOV.UK shows the list of tasks at the start of every new session, with as few states as possible, and "can't start yet" for what waits for something else.
For us: the month is such a list, nothing typed is lost, and "Ждут прошлый месяц" is GOV.UK's "can't start yet". But the list doesn't know why a building stands still when the reason lies outside: "Петров пришлёт акт в четверг". Two keepers in one organisation can't see that either.
Do: one line of note on an open period, with name and date, shown on its row. It is never printed. **For the owner:** it is new stored data. Mark the row one came back from. Seven groups are many; whether "Период идёт" is needed as a tab, or as a number in the line below the title, is worth trying in the trial app.
Confidence: high for the study, of 2005 and in one company; the note is our idea.

**A message that vanishes after five seconds must stand somewhere else too.**
Source: Material Design 3, [Snackbar](https://m3.material.io/components/snackbar/guidelines).
What it says: on the web, a notice that goes by itself doesn't reach people who need more time. The same information has to stand near the action as well, or the notice has to stay.
For us: after saving, a notice stays for five seconds. Where the row or the state changes with it, that is enough.
Do: check it for each action. Whatever only the notice says, such as which journal was marked, must also be seen on the page.
Confidence: high.

- **Take:** the list as the start, the state on the row, the way back to the same place. **Leave:** resuming exactly at the last click: after a day the figures may be others.
- **It works when** a keeper who is called away in the middle says within ten seconds what is done and what comes next.

## Empty pages

**An empty group is good news, and the page has to say which.**
Source: NN/g, [Empty states](https://www.nngroup.com/articles/empty-state-interface-design/), 2021.
What it says: an empty place should tell whether something is still loading, failed or really empty, and lead on.
For us: loading, error and empty are drawn apart, and the first day has its steps. "В этой группе пусто" with a way to the next group is right, but says the same for "Ждут показаний" as for "Готово".
Do: one sentence for each group: "Показания есть у всех домов" and "Ещё ни один журнал не отправлен" mean opposite things. And when everything is done, say so for the month, with the date by which it had to be.
Confidence: high.

## Typing without losing it

Added on 30 December 2026 for the area `working-pages`, like the four sections after it.

**A session that ends must not cost what was typed, and the browser's warning is no protection.**
Source: WCAG 2.2, [2.2.5 Re-authenticating](https://www.w3.org/WAI/WCAG22/Understanding/re-authenticating.html), level AAA; MDN, [beforeunload](https://developer.mozilla.org/en-US/docs/Web/API/Window/beforeunload_event); GOV.UK, [error message](https://design-system.service.gov.uk/components/error-message/).
What it says: after signing in again one goes on without loss; one of the examples signs in beside the open page. The question "leave the page?" is not reliably asked, least of all on a phone, where one changes to another app and closes the browser from there. Its text can't be chosen. GOV.UK keeps right and wrong answers in the form after an error.
For us: the old text kept what was typed in the page and not in the browser's storage, for the sake of shared computers, and relied on that question. Both together mean that a closed window loses the form.
Do: keep it so at a desk, but make what is saved in one go small: a day, a meter, a part of a building. Settle it anew if readings are ever typed at the meter, on a phone without a connection.
Confidence: high for the sources. That computers are shared is a guess.

**The old text sent every failed request again by itself, also closing a period.**
Source: our own reading of the documents about the frame and the interface.
What it says: any request without an answer is repeated every five seconds as long as the page is open. The rules against repeats make that harmless for the data.
For us: not for the person. Who saw closing fail, found a wrong day and is correcting it, has the period closed by the page a minute later.
Do: repeat by itself only what saves typed values. After closing, marking or paying, look first what is true, and let the person press again.
Confidence: high that it can happen; how often is unknown.

**Dates copied from the meter's file turn round.**
Source: our sample; GOV.UK, [dates](https://design-system.service.gov.uk/patterns/dates/) and [text input](https://design-system.service.gov.uk/components/text-input/).
What it says: the export writes `11/5/2026` for 5 November. GOV.UK wants a date to be typed, a calendar only beside it, and advises against the browser's own number field, which changes a value by accident and doesn't say what is wrong.
For us: whoever copies that date into a field that takes the day first gets 11 May, without a word.
Do: ask about a date with slashes. Take numbers as text, with comma or point.
Confidence: high for the file; nobody has been seen copying it.

## Keyboard

**A table one works in is one stop of the Tab key, and then the arrows count.**
Source: W3C, [Grid pattern](https://www.w3.org/WAI/ARIA/apg/patterns/grid/); WCAG 2.2, [2.4.11](https://www.w3.org/TR/WCAG22/#focus-not-obscured-minimum), level AA.
What it says: in a plain table every row that can be opened is a stop of its own. In a grid only one is, and arrows, Home and End move inside. The program has to manage the focus itself. What has the focus must not be hidden entirely by something the page lays over it.
For us: 31 days would be 31 stops before the totals. Our table keeps its head in view, which is just the kind of part that covers a row.
Do: one stop, arrows inside, and scroll so far that the head leaves the row free.
Confidence: high.

For typing we found practice and no study: in Excel, Enter goes on to the next cell, and people who type from paper look at the paper. That a form should do the same, instead of sending, is our judgement.

## On a phone and magnified

**Level AA asks for 320 pixels; our pages promised 360.**
Source: WCAG 2.2, [1.4.10 Reflow](https://www.w3.org/TR/WCAG22/#reflow); NN/g, [Mobile tables](https://www.nngroup.com/articles/mobile-tables/), 2017.
What it says: at a width of 320 pixels nothing may be lost and nothing may need scrolling in two directions, data tables excepted. That is also a window of 1 280 pixels at 400 %. NN/g wants the first column and the head to stay in view, and says to show that there is more at the side.
For us: the old text promised level AA and, elsewhere, 360 pixels. Both can't be right.
Do: 320. The approved pictures for 360 stay good.
Confidence: high.

## Movement and messages

**Between 100 and 400 milliseconds, and the more often, the shorter.**
Source: NN/g, [animation duration](https://www.nngroup.com/articles/animation-duration/); Microsoft, [timing in Windows](https://learn.microsoft.com/en-us/windows/apps/design/motion/timing-and-easing); WCAG 2.2, [2.3.3](https://www.w3.org/TR/WCAG22/#animation-from-interactions), level AAA.
What it says: NN/g gives rules of thumb, not measurements: about 100 for a tick, 200 to 300 for a dialog, leaving quicker than coming, and what comes often must be short. Windows uses 83, 167 and 250. Motion one can do without must be possible to switch off.
For us: the owner's limit of 150 and our 250 lie inside this range. Nothing speaks against them, and nothing proves them.
Do: keep them.
Confidence: medium.

**An error that fades after five seconds is missed.**
Source: NN/g, [Indicators, validations, and notifications](https://www.nngroup.com/articles/indicators-validations-notifications/), 2024.
What it says: an error about a field stays until it is corrected, a message that needs an action until somebody closes it. Only what needs nothing may fade. One person waited five minutes for a page, because the error had gone after five seconds.
For us: it agrees with [what we found](#coming-back-after-an-interruption) about messages that vanish.
Do: let no error go by itself.
Confidence: high.

## Browsers and windows

**Six browsers cover 99 % of desks in Russia, and most windows are larger than the owner's.**
Source: StatCounter for November 2026: [browsers](https://gs.statcounter.com/browser-market-share/desktop/russian-federation), [versions of Windows](https://gs.statcounter.com/os-version-market-share/windows/desktop/russian-federation), [screens](https://gs.statcounter.com/screen-resolution-stats/desktop/russian-federation).
What it says: Chrome 46 %, Yandex Browser 32, Edge 7, Opera 7, Firefox 5, Safari 2. Windows 10 has 51 % and 11 has 47, Windows 7 only 1.5. The commonest screen is 1920 by 1080 with 36 %; 1366 by 768 has 7.
For us: Opera was missing in the old list. Offices of managing companies may well have older computers than the average.
Do: support the last two years of these six, and say so to anybody with an older one. Added on 1 January 2027: rely only on what [Baseline](https://developer.mozilla.org/en-US/docs/Glossary/Baseline/Compatibility) calls "widely available", which has worked in Chrome, Edge, Firefox and Safari for at least 2.5 years. MDN says what it doesn't cover: other browsers, screen readers, and every test of ours. Test in Yandex Browser too. Keep the owner's small window as the measure: what fits there fits everywhere.
Confidence: high for the figures, which count visits to websites, low that they fit our users.

**The law on Russian in public information changes nothing here.**
Source: [168-FZ, article 1](https://www.consultant.ru/document/cons_doc_LAW_508347/3d0cac60971a511280cbba229d9b6329c07731f7/), in force since 1 March 2026.
What it says: information for an unlimited number of consumers has to be in Russian; signs and boards are named, a program or a website is not. Some advisers think that websites are meant too.
For us: the pages behind the sign-in are in Russian anyway. For the public pages it belongs on the lawyer's list.
Confidence: medium; we read a summary of the article, not a court's view.

## How we would see in use that it works

The trial app of step 5 can be measured with the sample file, copied to 50 made-up buildings. Plant what a real month has: 3 files that end early, 2 unknown meters, 5 days to check, 38 corrections, 3 odd months.

| Job | Measure | Good when |
| --- | --- | --- |
| The whole month | time from the first file to the last mark | under 50 × 4 minutes, corrections included |
| Seeing | seconds until the right first building is named | 10 |
| Checking | planted oddities found | 3 of 3 |
| Importing | seconds until the buildings without readings are named | 60 |
| Correcting | planted slips questioned before saving | 9 of 10 |
| Sending | clicks for each journal beyond the first | under 1 |
| Coming back | seconds until "what is done, what is next" is answered | 10 |

The limits are our own proposals, apart from the four minutes. In the real product, count how often a sent journal is corrected because of a typed value, and how many rows of the dialog are opened before closing. If nobody ever opens one, it has become a click.

## Assumed so far without a source

- A dialog that lists every building makes somebody look at every building.
- Problems first is the right order. Lateness is worse than any problem.
- The work ends with closing. Printing, signing and marking come after it, for each building.
- A keeper sees 13 columns and 31 days on a screen of 1 280 px and more. The owner's window shows neither days nor totals at first.
- A typed value is right if it passes the checks.
- What a keeper does on a phone: look, upload, mark as sent. Nobody has been watched.

## Looked for and not found

- Anybody who watched people do metering journals. All guidance here is general or from accounting.
- Google's pages behind a sign-in. Everything about them comes from help pages, which describe what is meant to happen and not how well it works.
- QuickBooks' or Xero's own rule for what counts as unusual. QuickBooks lists checks such as missing receipts with a [threshold one sets](https://quickbooks.intuit.com/learn-support/en-us/help-article/close-books/review-books-close-transactions/L7M7trAQH_US_en_US); we read it only through a summary, like its page on the final review and Xero's.
- Barchard's papers themselves; the publisher refused us. We read the laboratory's own summary.
- Research on how many rows a person really reads in a list to confirm.
- Whether head and date stay in view and the panel scrolls: the boards are pictures and don't do it. The text asks for both. The trial app has to show it.

## Questions only people can answer

**The owner**
1. May November be closed when October's corrected journal is closed but not yet sent, or does the difference go into the next journal (D-25)?
2. May several journals be downloaded as one PDF and marked as sent with one date?
3. May a period have a note that everybody in the organisation sees, and may we keep each upload with its result?

**The first customer**
1. Do you print and hand over journals one by one or all of a supplier together? Who signs, and how many at a time?
2. How large is your screen, and what else is open beside it?
3. Who else works on the journals, and how do you tell each other what is still missing?
4. Does anybody write down readings at the meter, on what, and is there a connection?
5. Do several people use one computer?
