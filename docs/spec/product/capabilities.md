# Capabilities

Summary: what the first version can do, what it leaves out, and how its success is measured.
Read this when: you want to know whether something belongs to the first version, or cut it into features.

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
| C-26 | Anyone finds us with a search engine, sees what the product does, what it costs and who sells it, and signs up ([public site](../public-site/pages.md)) | a stranger who asked about point 61 has read the answer, seen the prices and started a trial |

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
| Reading a file on the public page without an account | yes: it is the next step for the first page ([why not now](../public-site/pages.md#later)) |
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
