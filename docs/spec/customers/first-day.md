# The first day

Summary: from sign-up to the first journal: the account, the consent and the offer, the organisation, the first building with its opening readings, and the forty-nine after it.
Read this when: you build or judge anything between "Попробовать бесплатно" and the first uploaded file, or the way a building or a meter is added.
Status: waiting for Q-03, Q-06, Q-08, Q-42

## Purpose

**The problem.** An opening day that is one day off makes residents pay for a day twice or never. And whoever has one evening to try the product gives up if it asks for what they don't have at hand.

**Whose job.** Somebody in a managing company who still makes the journal in Excel and has one evening to try this. It is done when their own meter's file has become a journal they would hand in, and it goes on where the old one stopped.

What holds for a building afterwards is in [Buildings and meters](buildings-and-meters.md), the month itself in [A month](../journal/month.md).

**One rule runs through all of it: ask only for what the next figure needs.** Everything else can wait, and the page says what is missing.

## Out of scope

| What | Where it comes |
| --- | --- |
| Passwords, letters and their limits, inviting | [Access](access.md) |
| A model or a form we don't have | [Meter models and journal forms](../meters/models-and-forms.md), [Supplier and contract data](buildings-and-meters.md#supplier-and-contract-data) |
| When the trial ends, paying, removing an account, how long personal data is kept | [Paying](paying.md), [Leaving](leaving.md) |
| The pages that lead here | [Public site](../pages/public-site.md) |

## From sign-up to the first journal

| The person | What is true afterwards |
| --- | --- |
| types name and email, ticks the consent, opens the letter, chooses a password | there is an account and nothing else |
| types the company's name | there is an organisation, they are its administrator, the offer is accepted for it, the trial begins (D-26) |
| drops the meter's archive | it waits: "Эльф-03 № 19503113, показания по 21.10.2026. Такого прибора ещё нет" |
| types the address | the building ends its periods on the 23rd and hands in by the 26th, unless they say otherwise (D-17, a default until the contract answers Q-03) |
| copies the date and four readings from the last Excel sheet; number and model are there already, from the file | the first period is 6 to 23 October 2026, the file has been read by itself, two days are missing |
| goes on as in [any month](../journal/month.md#the-journey) | 48.00 Gcal, opened at 146.22 and closed at 194.22 |

`START-01` **The file may come first or last.** Coming first it saves typing the number and the model, and it answers the question everybody has: can this read my meter? If it can't, they learn it before they have typed anything, and [hand the file to us](../meters/models-and-forms.md#an-unknown-meter-model).

## Signing up

- `START-02` **Name, email, and the box of the [consent](#consent-and-offer).** The answer is always "Мы отправили письмо", because [nobody learns who has an account](signing-in.md#signing-in). An unknown address gets a link, a known one a letter that says so, with a way to a new password.
- `START-03` **The account may exist only once the link was opened and a password chosen.** The link holds for 24 hours, and a newer one ends it. So nobody can put a password on somebody else's address. Then one is signed in.
- `START-04` The page after sending names the address, says to look among the spam, and lets one correct a slip or send it again.
- `START-05` Name 1 to 100 characters: it is what the [record of changes](access.md#the-record-of-changes) shows. Email at most 254.
- `START-06` Whoever has no organisation lands on [the first steps](#the-first-steps), a platform administrator on the device profiles. There stands also that a colleague who works here already can invite them. Otherwise one company has two organisations; we can't tell them ourselves, because that would tell a stranger who our customers are.

`START-07` **Before the launch** the public pages are up, but only named addresses may sign up, ours and the bank's (`SIGN_UP`). Others are told so above the form. Invitations and signing in work as always. In production the program doesn't start with `SIGN_UP=open` while one of the three legal texts is a draft.

## Consent and offer

[The research](../../research/accounts-and-law.md#consent-or-contract) has the law; the lawyer's word is still missing (Q-42).

| | Consent | Offer |
| --- | --- | --- |
| Who | each person, for their own name and email | whoever creates an organisation, for the company (D-53); each payment again |
| How | a box of its own, empty at first, apart from every other text | one sentence with a link beside the button: "Создавая организацию, вы принимаете оферту от имени компании." |
| Where | signing up, and an [invitation](access.md#members-and-invitations) to an address without an account | creating an organisation; paying |
| Stored for good | version, moment, person | version, moment, person, organisation |

- `START-08` **Without it nothing may be made** (I-17), and the page says beside the box what is missing.
- `START-09` Beside the consent stands a link to the policy, which says what we store. All three texts open in a new window, or what was typed would be lost.
- `START-10` **What is stored must be the version the person saw.** A version is the day from which a text holds, and the newest holds. If it changed while the page was open, nothing is made: the page shows the new text and empties the box.
- `START-11` The pages and the program must have the versions from the same files, `frontend/src/site/legal/<consent, offer or policy>/<date>.md`. A date in the future is refused by `make verify`; such a text is merged on its day.
- `START-12` A new version asks nobody by itself (our choice). Whoever withdraws the consent [removes the account](leaving.md#removing-an-account).

## The organisation

- `START-13` **Name**, 1 to 200 characters, as it is to stand on the journal. **Time zone**, proposed from the browser and shown with the time it is there now: it decides [from when a period can be closed](../numbers.md#what-a-day-is), and when the mail comes.
- `START-14` Any user may create one, also a second. The first starts [the trial](subscription.md#the-trial), if they never had one: one building, no card, until a journal of a second month is made, at the latest 75 days (D-26). Any further one joins the creator's subscription.
- `START-15` An administrator may change both. Journals that exist must keep the old name.
- `START-16` Nothing about the company may be asked here. INN and address come before the first payment (D-52).

## The first building

Only an administrator adds a building; its meter a keeper can add as well. Whoever has a file for a building that isn't there and may not add it is told who can.

`START-17` **Needed for a journal:** the address, the meter's number and model, the opening day and the opening readings. The rest is offered with a value or can wait: closing day and due day, [supplier and contract data](buildings-and-meters.md#supplier-and-contract-data), [verification dates](buildings-and-meters.md#verification), [old journals](buildings-and-meters.md#old-journals). Each part is saved by itself, so an interrupted evening loses at most one.

### The opening day

It is the last day of the last journal that was handed in. The first period starts the day after (D-35). **This is the one field on which money depends:**

<!-- BEGIN GENERATED: old-journal -->
| If the opening day is typed | Then | Of what residents pay for |
| --- | --- | --- |
| 04.10.2026 for 05.10.2026 | 05.10.2026 is in the old journal and in ours | 2.35 Gcal twice |
| 06.10.2026 for 05.10.2026 | 06.10.2026 is in no journal | 3.07 Gcal never |
| right, but an opening reading is wrong | both totals on the paper are off by the same | nothing, if the days come from a file |
<!-- END GENERATED -->

For a meter [read by hand](../meters/kinds-of-metering.md#a-meter-read-by-hand) a wrong opening reading costs its whole error, because the first month is counted from it.

So the page answers the date at once, before anything is saved: "Первый журнал: 06.10–23.10.2026, 18 дней. 5 октября остаётся в старом журнале." It doesn't trust the sheet: three of the sample's 13 have [a date a month off](../../discovery/evidence.md#what-is-wrong-in-the-journal) (E-04). A day after today is refused.

`START-18` **The first period ends on the first closing day that leaves it at least 4 days** (our choice). Old journals sometimes end a day early; then the next closing day is tomorrow, and nobody hands in a journal for one day. Three days and a month are at most 34, the rows of the form. Whoever wants the short one [splits](../journal/period-days.md#the-days-a-period-has).

<!-- BEGIN GENERATED: first-periods -->
| The old journal ends on | Closing day | First period | Days |
| --- | --- | --- | --- |
| 05.10.2026, `10.26` | 23 | 06.10.2026 to 23.10.2026 | 18 |
| 23.10.2026, `10.26 2` | 23 | 24.10.2026 to 23.11.2026 | 31 |
| 22.06.2026, `06.26` | 23 | 23.06.2026 to 23.07.2026 | 31; one day if the first closing day counted |
| 20.10.2026 | 23 | 21.10.2026 to 23.11.2026 | 34 |
| 19.10.2026 | 23 | 20.10.2026 to 23.10.2026 | 4 |
| 28.01.2026 | the last | 29.01.2026 to 28.02.2026 | 31 |
| 31.12.2026 | the last | 01.01.2027 to 31.01.2027 | 31 |
<!-- END GENERATED -->

An opening day further back makes all periods since then; the page says how many.

### The opening readings

What the meter had counted by the end of the opening day: heat, both volumes, hours worked. A person types them (D-30). What else is asked, or left out, follows from [what the point measures](../meters/kinds-of-metering.md#what-the-meter-measures): tonnes where the meter records them, no return volume where there is none, [heat twice](../meters/kinds-of-metering.md#a-meter-read-by-hand) where a display doesn't count in Gcal.

- `START-19` **From the last journal that was handed in, also if the display says something else.** Journals come back for [totals that don't fit](../../discovery/evidence.md#what-a-keeper-told-us), and a supplier in Minsk [demands in writing](../../research/people-and-alternatives.md#moving-in-from-excel) that a report opens as the last one closed.
- `START-20` **The hint names the cell**, for the form of the sample: heat P10, supply F10, return G10, hours S10, in the row "на конец". F10 and G10 stand under "тонны" and are cubic metres (E-06): they are typed as volume, and the tonnes begin at 0 (D-19, a default until a supplier objects, Q-06).
- `START-21` **The cell holds more than it shows.** S10 of the sheet `10.26` shows 3170 and holds 3170.46. Either must be taken as typed, with up to 3 decimals, and carried on unrounded. Because three are possible here, a comma is always the decimal sign, unlike [in a day](../pages/working-pages.md#figures-and-dates):

<!-- BEGIN GENERATED: typed-totals -->
`146,22` is 146,22; `40,851` is 40,851; `30 087,491` is 30087,491; `30087.5` is 30087,5; `3 170` is 3170; `30.087` asks; `около 30 070` asks.
<!-- END GENERATED -->

- `START-22` **Without an old journal, from the display**, on the morning after the opening day. The hours in between shift both totals and no day's heat.
- `START-23` **Where they were read** must be asked, 1 to 200 characters, such as "журнал за сентябрь", because it [stands on the first journal](../journal/printed-journal.md#the-second-sheet).
- `START-24` In a closed system the page must ask once more if the two volumes lie more than 10 % apart (our choice). In the sample's sheets it is never more than 1 %; a digit left out makes 90 %.
- `START-25` If the meter's file has running totals, the page should show the meter's own beside the typed one. The typed one counts.

`START-26` **What the old journal guessed stays there** (D-30). If the sample moved in one month later, after the sheet `10.26 2`, the opening reading would be 194.41, with 5.69 Gcal copied for two days on which the meter counted 5.59. These 0.10 Gcal are never settled, and the page doesn't offer it. Whoever can choose starts after a journal whose last days were read.

All of this can be [corrected later](buildings-and-meters.md#correcting-what-was-typed).

### The archive it needs

As soon as the first period is known, the page says from which day on: "Нужен архив с 06.10.2026". An archive that begins later leaves a hole that [nothing can estimate](../numbers.md#days-without-readings), because no full day lies before it. Then the page names the missing days and until when the meter still has them, if the profile knows how many days it keeps (128 for the Эльф). Afterwards only typing is left.

## Adding many buildings

They come after the trial, on one long afternoon, and typing is all it is made of. Each reading typed there is one a person has to answer for, so nothing is read out of old sheets (D-30). What we can do is never ask twice:

- `START-27` **All archives may be dropped at once.** Those whose meter isn't there yet wait, and stand as a list: number, model, days. One adds a building from each line, and the next is offered as soon as one is saved. Nothing in the list gets lost, whoever goes on tomorrow.
- `START-28` **From the building added last** come closing day, due day, supplier, contract number, responsible person, telephone, and where the readings were read. It must never be an address, a number, a reading or the opening day, on which [money depends](#the-opening-day). What was taken over is shown as such and can be changed (our choice).
- `START-29` Each building added must say at once what its file has done, so that a wrong opening day is seen at the first building and not at the fiftieth.
- `START-30` **When the subscription has no room, the page must say so before one types**, with the way to pay, and to whom to turn if somebody else pays (D-36). Files go on waiting.

## The first steps

Until the first period is closed, a list stands where the month will be: organisation, building, meter with its opening readings, archive, first journal. A step is ticked when the thing is there, in whatever order it came, and the next one has the only button. The list can be hidden, and a viewer never sees it. Beside it: inviting a colleague, and how long it is free, in the words of D-26: "Бесплатно до второго журнала, но не дольше 75 дней".

No other empty page shows an empty table: it says what will stand there and leads to the step that is missing.

## Must never happen

- `START-31` A day of the first period is estimated from nothing, or a day before it counts because the file has it.
- `START-32` An account without a consent, or an organisation without an accepted offer.
- `START-33` A second building, organisation or meter because the button was pressed twice ([a repeat](../invariants.md#a-repeat)).

## Pages

Where a picture differs, this text counts.

| Page | Pictures |
| --- | --- |
| Signing up | [form](../../design/screens/account/sign-up.png), [mistakes](../../design/screens/account/sign-up-error.png), [letter sent](../../design/screens/account/letter-sent.png), [before the launch](../../design/screens/account/sign-up-closed.png) |
| First steps | [without an organisation](../../design/screens/month/start.png), [phone](../../design/screens/month/start-phone.png), [with one](../../design/screens/month/month-first.png), [a file waits](../../design/screens/month/month-first-file.png), [phone](../../design/screens/month/month-first-phone.png) |
| Adding a building | [from a file](../../design/screens/buildings/building-add.png), [phone](../../design/screens/buildings/building-add-phone.png), [a reading that asks](../../design/screens/buildings/building-add-ask.png), [no building yet](../../design/screens/buildings/buildings-empty.png) |
| The other forty-nine | [waiting files](../../design/screens/buildings/meters-waiting.png), [the next one](../../design/screens/buildings/building-add-next.png), [no room](../../design/screens/buildings/meters-no-room.png) |
| A file whose meter isn't there | [unknown meter](../../design/screens/files/import-meter.png) |

## Good when

| What a person can tell us | Until then, a session checks |
| --- | --- |
| A stranger has a journal of their own building within half an hour, without writing to us | the way above from an empty browser with `history.csv` and the readings of the sheet `10.26`: the journal is `form_october.json` |
| They say before saving which day belongs to which journal | each row of `first_periods` in `first_day.json` stands on the page before it is saved |
| The supplier lays the last Excel sheet beside the first journal and has no question | rows 9 of `form_october.json` and 10 of the sheet `10.26`, column by column; the second sheet names where the readings are from |
| The second building takes two minutes, and so does the fiftieth | five archives dropped at once: adding a building needs its address, the opening day, four readings and nothing else typed |
| Nobody has to begin anew | the letter opened twice; the connection cut between the building and the meter; the offer changed while the form is open |

## Build order

| Part | One sees | Must match |
| --- | --- | --- |
| 1. The account | sign-up, letter, password, the closed door before the launch | |
| 2. Organisation and first building | the sample typed in by hand, in place of what [A month](../journal/month.md#the-journey) put there | `first_day.json`, then `october.json` |
| 3. File first | the archive goes in before the meter exists | the same |
| 4. The other forty-nine | a folder of archives, one building after the other | |

What follows for buildings that exist is in [Buildings and meters](buildings-and-meters.md#build-order).

## Open questions

- Whether fifty buildings by hand are bearable. Others [take a table from Excel](../../research/people-and-alternatives.md#moving-in-from-excel). We don't offer it, because it isn't decided; the times above are ours.
- What suppliers say when a new program's paper lies before them for the first time. Nobody has been asked (Q-06, Q-08).
