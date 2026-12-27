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

The examples are the sample building with its one meter, an Эльф-03, whose periods end on the 23rd (D-17). The first two assume that its October journal was made on the platform, with the same estimates the old one has.

### A month, from the export to the sent journal

The period is 24 October to 23 November 2026.

1. On 23 November the journal keeper opens the overview of the month. It lists the periods that need them, problems first. This building still waits for readings.
2. They drop the meter's file into the window, with the files of other buildings if they like. The platform finds the meter by its serial number. Nobody chooses a model.
3. The file has 34 days, 20 October to 22 November. The platform takes them; that `10/20/2026` is followed by `10/21/2026` proves the order of day and month. It shows the days with something to look at. The fall in volume from 247.0 to 75.6 m³ within two days in November is a real change of mode and raises no alarm.
4. Four days of the file, 20 to 23 October, belong to the journal already sent. Two are the same as there, the 22nd and 23rd are not. They come first: the [next journey](#readings-that-arrive-after-sending).
5. 23 November has no readings. It repeats the 22nd, 3.41 Gcal, and is marked as an estimate (D-16).
6. The keeper looks through the month, sees which fields of the form are empty, and closes the period, which is possible from its last day on (D-32). The figures are now frozen.
7. They download the PDF and the Excel file, have the paper signed, deliver it, and mark the journal as sent (D-20). Later they mark it as accepted, or as returned with the reason.

### Readings that arrive after sending

The October journal went out with estimates for 22 and 23 October: 5.69 Gcal and 588.3 m³.

1. The November file brings the real days: 5.59 Gcal and 539.5 m³.
2. The platform prepares a corrected October journal, with the two days as measured, and shows old and new side by side. The journal that was sent stays as it was.
3. The keeper checks the corrected journal, closes it, has it signed, delivers it and marks it as sent (D-25). Until then the November period can't be closed. Had October been closed and not yet sent, the corrected journal would take its place.
4. November opens with October's corrected closing reading: 194.31 Gcal, not 194.41.
5. Had later journals been sent already, each would get a corrected version too, because its opening and closing readings change. Whatever else changes a printed number of a sent journal goes the same way: a day corrected by hand, another cause of lost hours, a journal the supplier returned.

### An organisation, from sign-up to its first journal

1. Someone comes from a search engine to one of our [public pages](public-site.md), sees prices and conditions, signs up with their email address, agrees to the processing of their data, and starts a trial: 30 days, one building, no card (D-26).
2. They create the organisation and invite colleagues, each with a role.
3. As its administrator, they add the building: address, heat supplier, contract number, the day its periods end, and the day the supplier wants the journal. What they don't have at hand can wait; the journal warns about it and is not stopped (D-20).
4. They add the meter with its serial number and its model, chosen from the list or, if it is not there, typed, and type the opening readings with their date, from the last journal made by hand (D-30) or, without one, from the meter's display. The first period starts the day after (D-35). What the old journal totals as tonnes are cubic metres (E-06): that figure goes on as volume, and the tonnes start at 0 (D-19). Old journals can be uploaded and are kept as files.
5. They upload the first export and go on as in any other month.
6. Before the trial ends the platform reminds them. One of them chooses buildings or meters, how many, and a month or a year, and pays by card (D-27, D-28). From then on only this person can change the subscription (D-36).

### A new meter model

1. A keeper uploads a file that no profile can read. The import waits and says so. Nothing of the file is lost.
2. The keeper asks us. A platform administrator gets a sample file from them, or is given access to the organisation for some days (D-22).
3. The administrator describes the file in a device profile: which column is which quantity in which unit, how dates and decimals are written, what the status codes mean. They try it on the sample and see the days as the platform would read them, before anyone relies on it. The sample is used for the trial and stored with no organisation.
4. They publish the profile. If the keeper had typed the model's name, the administrator says which model of the list it is. The keeper starts the waiting import again, and its readings are there. No developer was needed.

### A month in which the meter stood still

June 2026 follows 63 days without any journal, and the running totals began again. The old sheet covers 26 May to 22 June.

1. The keeper records that the meter was reset, with a reason, and types the new opening readings of 25 May. The old period ends with its last journal and the new one starts on 26 May (D-35). The days between stay visible as a gap; the platform doesn't fill it. They move the end from the 23rd to the 22nd and say why (D-17).
2. On eight days the meter lost more than an hour each, 184.48 hours together. The platform shows them with their temperatures, 18 to 20 °C in both pipes on the first seven, and asks for the cause (D-18). Until it is named, the period can't be closed.
3. "The heat was off": the period's heat is 23.30 Gcal. "The meter failed": the formula on the form adds 8.82 Gcal, in its own box and in the period's total, and not in the closing reading (D-33). The hours and the choice are on record either way.
4. The mean supply temperature is 72.71 °C, over the 21 days on which the meter worked, and not the 51.96 of the old sheet (D-34).
5. Had readings been missing, or the meter failed, for more than 15 days, the keeper would enter the heat the supplier calculated for the whole period and name its document. The missing days would stay empty; if their readings came later, a corrected journal would count what was measured (D-16).

## Capabilities of the first version

| No. | Who can do what | One sees that it works when |
| --- | --- | --- |
| C-01 | Anyone signs up, starts a trial, and gets back in after forgetting the password | a stranger has an organisation and one building without our help |
| C-02 | An administrator invites members, gives roles, and removes someone | who was removed is out at once, and their work remains |
| C-03 | An administrator adds and archives buildings, with contract data, the last day of the period, and the day the supplier wants the journal | an archived building no longer counts, and its journals can be read |
| C-04 | A keeper adds a meter with opening readings, and records that it was replaced or reset | each journal names one device, days between them show as a gap, and the building still counts one meter |
| C-05 | A keeper uploads one or many meter files, CSV, XLS or XLSX | each file finds its meter, and the same file twice changes nothing |
| C-06 | A keeper sees why an import waits, and settles it | no file ends without a result or a reason |
| C-07 | A keeper sees the readings of a month and what is suspicious in them | a broken row is named, and November's change of mode is not |
| C-08 | A keeper enters or corrects a day by hand, with a reason | the old value stays visible, the journal marks the day, and a file that says otherwise brings a question, not a change |
| C-09 | A keeper moves the end of a period or splits it, with a reason | every day belongs to one period or to a visible gap |
| C-10 | The platform estimates missing days and marks them | 22 and 23 October 2026 are recognisable on the paper, and no idle day is ever repeated |
| C-11 | A keeper names the cause of lost hours | 26 May to 22 June 2026 gives 23.30 or 32.12 Gcal, by the cause |
| C-12 | A keeper enters the heat the supplier calculated when 15 days are exceeded | the period's total is this heat, and the journal names the document |
| C-13 | A keeper closes a period and gets the journal as PDF and Excel | the sample's form comes out, and the first journal for 6 to 23 October 2026 has a mean supply temperature of 75.91 °C over its 16 days with readings, not 42.70 |
| C-14 | A keeper marks a journal as sent, accepted or returned | the overview shows which journals are still open |
| C-15 | The platform prepares a corrected journal whenever a sent number changes; a keeper checks and sends it | October's difference is settled before November is closed |
| C-16 | Any member follows a number to where it came from | from a cell to the file's line, the person or the rule |
| C-17 | A keeper sees all buildings of a month, problems first, and filters them | with 300 buildings, those that need a decision come first, then those that wait for readings, then the finished ones, each group with its number |
| C-18 | A keeper stores old journals with a building | the file comes back byte for byte |
| C-19 | Members are told by email and on the page what needs them | two days before the supplier wants the journal, the keepers have an email naming each building without one |
| C-20 | Whoever pays does so by card, adds units, renews for fewer, and cancels | access follows the payment without our help, and nobody else can charge the card |
| C-21 | Any member downloads what they may read; an administrator closes the organisation and keeps access to its data for 3 years | one download holds every reading, uploaded file, journal and record of changes of the organisation, also after the subscription lapsed |
| C-22 | An administrator opens and ends access for our support | each page and file that support opened is listed with name and time, and nothing opens after the end |
| C-23 | A platform administrator makes a device profile and tries it on a file | a second model is read without a release |
| C-24 | A platform administrator makes a journal template and tries it on a made-up period that comes with the platform | a second form is printed without a release, and nobody's data was opened for it |
| C-25 | A platform administrator sets prices, enters payments by invoice, and notes refunds | a customer without a card is served for the paid time |
| C-26 | Anyone finds us with a search engine, sees what the product does, what it costs and who sells it, and signs up ([public site](public-site.md)) | a stranger who asked about point 61 has read the answer, seen the prices and started a trial |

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
| Reading a file on the public page without an account | yes: it is the next step for the first page ([why not now](public-site.md#later)) |
| Other payment providers than T-Bank | yes: they share one payment part (D-27) |

So the general parts built now are meter models with table-like files, forms, organisations and payment. Everything else is built for heat.

## Measures of success

| Measure | Today | Aim | How the product measures it |
| --- | --- | --- | --- |
| Estimated days that are not marked | 19 days in 13 sheets, 7.0 % of the heat | none | each closed day has a source; a check compares it with the printed mark |
| Estimated days still not settled when the next journal is sent | 17 of 17; the last sheet has no next one yet | none whose readings had arrived by then | estimated days of sent journals, against the corrected journals sent |
| Working time per building and month | 4 minutes on average, up to 10, by the owner's estimate | median not above 4, corrected journal included | time from a person's first to last page or action on a period; breaks over 5 minutes don't count, and time that belongs to no single period, such as an upload of many files, is shared among those closed on that day |
| Sheets with a wrong average | 12 of 13 | none | the reference figures, in every release |
| Share of sent journals that the supplier returns | not known (Q-08) | after a year, at most half of the first full quarter | journals marked as returned, with the reason |

Working time is the hard one. By hand, four minutes buy one journal with errors; here they have to cover two correct ones. If that fails, people go back to Excel.
