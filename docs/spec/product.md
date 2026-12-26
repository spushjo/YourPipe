# The product

Summary: what the platform is for, who uses it, the principles that settle a dispute, five journeys with the real files, the capabilities of the first version, what it leaves out, and how its success is measured.
Read this when: you start on any part of the platform, two good answers compete, or you want to know whether something belongs to the first version.

## The problem

In October 2026 one person makes the heat journal for a building in Vladivostok. They export the archive of the heat meter, paste it into a copy of last month's Excel sheet, type the opening readings from the old sheet, print the form, and have it signed for the heat supplier. That takes about 4 minutes on average and up to 10, by the owner's estimate. The supplier bills by this paper, and the residents pay the bill.

The archive ends on 21 October, the period on the 23rd. So the last two rows are copies of the 20th and 21st, and nothing on the paper says so. The meter's own values, exported later, are 0.10 Gcal and 48.8 m³ lower. Nobody settles that: the next sheet starts from the copied total.

This is the rule, not a slip. In 13 sheets, 19 days are such copies, with 7.0 % of all the heat reported ([evidence](../discovery/evidence.md#what-is-wrong-in-the-journal), E-01 and E-02). Averages count empty rows as zero (E-03), two sheets open in the wrong month (E-04), and 184 hours in which the meter stood still are not mentioned (E-05).

So residents can pay for heat that nobody measured. The managing company signs a paper it can't defend. The supplier can't see which numbers to question.

## Who uses it

| Who | Wants to be finished with | Fears |
| --- | --- | --- |
| **Journal keeper**, who makes the journals, in a larger company for many buildings | every journal of the month, before the supplier's date | a mistake found by others, a file that doesn't load on the last day |
| **Who signs** for the managing company; needs no login | one signature on a paper they can explain | answering for a number nobody can trace |
| **Administrator** of an organisation | staff, buildings and payment in order, without thinking of them each month | someone who left still has access; a late payment stops the journals |
| **Platform administrator**, who works for us | a new meter model or form set up without a developer | a profile that reads wrong numbers for everybody at once |
| **Heat supplier**, who only receives the journal and has no login | a form they know, complete and in time | a made-up number, or a journal that changes after the bill |

An organisation can also have **viewers**, who read and download (D-22). One user can belong to several organisations, with another role in each.

## The promise

**From the meter's file to the finished journal in minutes, and every number on it can be explained.**

When two good answers compete, these decide, the first before the second:

1. **An estimate is always recognisable, even if the journal looks worse.** It costs questions from a supplier who never knew that days were filled in.
2. **What was sent never changes.** A mistake gets a corrected journal beside the old one. It costs a second paper for most months.
3. **Where a number depends on something the platform can't know, it asks a person and doesn't guess.** It costs a period that waits until somebody answers.
4. **Every number leads back to its file and line, to the person who typed it, or to the rule that made it.** It costs a reason typed for each change by hand.
5. **A new meter model, form or price is a setting, not a program.** It costs more building now, and an unusual format still needs a developer.

## Journeys

The examples are the sample building with its one meter, an Эльф-03, whose periods end on the 23rd (D-17).

### A month, from the export to the sent journal

The period is 24 October to 23 November 2026.

1. On 23 November the journal keeper opens the overview of the month. It lists the periods that need them, problems first. This building still waits for readings.
2. They drop the meter's file into the window, with the files of other buildings if they like. The platform finds the meter by its serial number. Nobody chooses a model.
3. The file has 34 days, 20 October to 22 November. The platform takes them, and shows the days with something to look at. The fall in volume from 247.0 to 75.6 m³ within two days in November is a real change of mode and raises no alarm.
4. Two days of the file, 22 and 23 October, belong to the journal already sent. That comes first: the [next journey](#readings-that-arrive-after-sending).
5. 23 November has no readings. It repeats the 22nd, 3.41 Gcal, and is marked as an estimate (D-16).
6. The keeper looks through the month, sees which fields of the form are empty, and closes the period. The figures are now frozen.
7. They download the PDF and the Excel file, have the paper signed, deliver it, and mark the journal as sent (D-20). Later they mark it as accepted, or as returned with the reason.

### Readings that arrive after sending

The October journal went out with estimates for 22 and 23 October: 5.69 Gcal and 588.3 m³.

1. The November file brings the real days: 5.59 Gcal and 539.5 m³.
2. The platform prepares a corrected October journal, with the two days as measured, and shows old and new side by side. The journal that was sent stays as it was.
3. The keeper checks the corrected journal, closes it, has it signed, delivers it and marks it as sent (D-25). Until then the November period can't be closed.
4. November opens with October's corrected closing reading: 194.31 Gcal, not 194.41.
5. Had later journals been sent already, each would get a corrected version too, because its opening and closing readings change.

### An organisation, from sign-up to its first journal

1. Someone signs up with their email address and starts a trial: 30 days, one building, no card (D-26).
2. They create the organisation and invite colleagues, each with a role.
3. As its administrator, they add the building: address, heat supplier, contract number, and the day its periods end. What they don't have at hand can wait; the journal warns about it and is not stopped (D-20).
4. They add the meter with model and serial number, and type the opening readings from the last journal made by hand, naming it. A meter without an earlier journal opens with the running totals on its display. Old journals can be uploaded and are kept as files (D-30).
5. They upload the first export and go on as in any other month.
6. Before the trial ends the platform reminds them. They choose buildings or meters, how many, and a month or a year, and pay by card (D-27, D-28).

### A new meter model

1. A keeper uploads a file that no profile can read. The import waits and says so. Nothing of the file is lost.
2. The keeper asks us. A platform administrator gets a sample file from them, or is given access to the organisation for some days (D-22).
3. The administrator describes the file in a device profile: which column is which quantity in which unit, how dates and decimals are written, what the status codes mean. They try it on the sample and see the days as the platform would read them, before anyone relies on it.
4. They publish the profile. The keeper starts the waiting import again, and its readings are there. No developer was needed.

### A month in which the meter stood still

June 2026 starts on 26 May, after 63 days without any journal, and with running totals that began again.

1. The keeper records that the meter was reset, with date and reason, and types the new opening readings. The uncovered days stay visible as a gap; the platform doesn't fill it.
2. On eight days the meter lost more than an hour each, 184.48 hours together. The platform shows them with their temperatures, 18 to 20 °C in both pipes on the first seven, and asks for the cause (D-18).
3. "The heat was off": the heat stays 23.30 Gcal. "The meter failed": the formula on the form adds 8.82 Gcal. The hours and the choice are on record either way.
4. Had readings been missing, or the meter failed, for more than 15 days, the keeper would enter the heat the supplier calculated and name its document (D-16).

## Capabilities of the first version

| No. | Who can do what | One sees that it works when |
| --- | --- | --- |
| C-01 | Anyone signs up, starts a trial, and gets back in after forgetting the password | a stranger has an organisation and one building without our help |
| C-02 | An administrator invites members, gives roles, and removes someone | who was removed is out at once, and their work remains |
| C-03 | An administrator adds and archives buildings, with contract data and the last day of the period | an archived building no longer counts, and its journals can be read |
| C-04 | A keeper adds a meter with opening readings, and records that it was replaced or reset | totals go on correctly across the change |
| C-05 | A keeper uploads one or many meter files, CSV, XLS or XLSX | each file finds its meter, and the same file twice changes nothing |
| C-06 | A keeper sees why an import waits, and settles it | no file ends without a result or a reason |
| C-07 | A keeper sees the readings of a month and what is suspicious in them | a broken row is named, and November's change of mode is not |
| C-08 | A keeper enters or corrects a day by hand, with a reason | the old value stays visible, and the journal marks the day |
| C-09 | A keeper moves the end of a period or splits it, with a reason | every day belongs to one period or to a visible gap |
| C-10 | The platform estimates missing days and marks them | 22 and 23 October 2026 are recognisable on the paper |
| C-11 | A keeper names the cause of lost hours | June 2026 gives 23.30 or 32.12 Gcal, by the cause |
| C-12 | A keeper enters the heat the supplier calculated when 15 days are exceeded | the journal shows this heat and the document it came from |
| C-13 | A keeper closes a period and gets the journal as PDF and Excel | the sample's form comes out, with right averages |
| C-14 | A keeper marks a journal as sent, accepted or returned | the overview shows which journals are still open |
| C-15 | The platform prepares corrected journals; a keeper checks and sends them | October's difference is settled before November is closed |
| C-16 | Any member follows a number to where it came from | from a cell to the file's line, the person or the rule |
| C-17 | A keeper sees all buildings of a month, problems first, and filters them | with 300 buildings, the ones that need work are on the first page |
| C-18 | A keeper stores old journals with a building | the file comes back byte for byte |
| C-19 | Members are told by email and on the page what needs them | nobody learns from the supplier that a journal is missing |
| C-20 | An administrator pays by card, adds units, and cancels | access follows the payment without our help |
| C-21 | Any member downloads what they may read; an administrator closes the organisation | everything can be taken out, also after the subscription lapsed |
| C-22 | An administrator opens and ends access for our support | the list shows who looked at what, and when |
| C-23 | A platform administrator makes a device profile and tries it on a file | a second model is read without a release |
| C-24 | A platform administrator makes a journal template and tries it on a closed period | a second form is printed without a release |
| C-25 | A platform administrator sets prices, enters payments by invoice, and notes refunds | a customer without a card is served for the paid time |

## What it leaves out

| Left out | Prepared, so that it can be added without rebuilding? |
| --- | --- |
| Fetching readings from meters over a network | yes: what is fetched will go the way of an uploaded file (D-11) |
| Water and electricity | yes: the platform can store and total them; estimates, checks and forms for them are missing (D-13) |
| Hourly archives | partly: only files with one row per day are read |
| Forms of other suppliers | yes: a form is a template, and only the sample's is delivered (D-12) |
| Sending to the supplier, electronic signatures | yes: people do both outside and record it (D-20) |
| A login for the supplier | no: an organisation could invite them as a viewer, but they would see all its buildings |
| Calculating heat from weather and contract load | no: a person enters the supplier's figure (D-16) |
| Reading numbers out of old journals, or correcting them | on purpose: their errors would come along (D-30) |
| Moving a building with its history to another organisation | on purpose (D-29) |
| Dividing the heat among residents, or their bills | on purpose: the product ends with the accepted journal |
| Other payment providers than T-Bank | yes: they share one payment part (D-27) |

So the general parts built now are meter models with table-like files, forms, organisations and payment. Everything else is built for heat.

## Measures of success

| Measure | Today | Aim | How the product measures it |
| --- | --- | --- | --- |
| Estimated days that are not marked | 19 days in 13 sheets, 7.0 % of the heat | none | each closed day has a source; a check compares it with the printed mark |
| Estimates settled before the next journal | 0 of 10 sheets | all for which readings arrived | closed periods with an estimate, against their corrected journals |
| Working time per building and month | 4 minutes on average, up to 10, by the owner's estimate | not above 4, corrected journal included | time between a person's actions on one period; breaks over 5 minutes don't count |
| Sheets with a wrong average | 12 of 13 | none | the reference figures, in every release |
| Journals returned by the supplier | not known (Q-08) | falls from quarter to quarter | journals marked as returned, with the reason |

Working time is the hard one. By hand, four minutes buy one journal with errors; here they have to cover two correct ones. If that fails, people go back to Excel.
