# Leaving

Summary: money back for the rest of a year, one file with everything, closing an organisation, removing an account, and what we keep about people and for how long.
Read this when: you build one of these, store something in any module that an organisation must be able to take along, or store something about a person.
Status: waiting for Q-42, Q-43

## Purpose

**The problem.** Whoever stops still has to show their readings for years, and whoever changes jobs may ask for their data to be erased. The two pull in opposite directions.

**Whose job.** The administrator's: the company stops, or goes to another program, and still has to show its readings for [3 years](access.md#handing-over-a-building). A person's: they change jobs and want their data gone. It is done when they have everything, are charged nothing more, and never had to ask us twice.

It belongs to [Paying](paying.md).

**Leaving is never made hard** (our choice): nothing here is hidden, and no page tries to talk anybody out of it.

| Somebody wants to | They need |
| --- | --- |
| stop paying | [no renewal](paying.md#renewal), or money back; reading stays, without an end |
| have everything themselves | the full download, at any time |
| end it for the company | closing the organisation |
| end it for themselves | [leaving the organisation](access.md#members-and-invitations), or removing the account |

## Out of scope

| What | Where it comes |
| --- | --- |
| A building that goes to another company | [Access](access.md#handing-over-a-building) |
| Restoring and backups | [Backups and recovery](../operations/recovery.md#backups) |

## Money back

D-28. **Whoever leaves during a paid year gets the days not used**: for each payment the units × price × days left ÷ days of the term, rounded to the kopeck. A year bought ahead that hasn't begun is returned whole. A paid month isn't returned.

<!-- BEGIN GENERATED: returned -->
| Ten buildings, paid for all of 2027 | Days left | Given back |
| --- | --- | --- |
| they leave after 100 days, the last one 10.04.2027 | 265 | 11 108.22 ₽ |
| an eleventh was added on 15.06.2027; the last day is 31.08.2027 | 122 | 5 113.97 ₽ of the first payment, 511.40 ₽ of the second |
<!-- END GENERATED -->

- `LEAVE-01` **The payer names their last day, today or later, and must see the sum** before asking. A platform administrator returns it to where it came from, and notes sum, day and reason. The sum counts from the day that was named, however long we take (our choice).
- `LEAVE-02` That day becomes the paid date, terms bought ahead end, nothing renews, and [the usual days](subscription.md#until-when-everything-works) follow. Until we have noted it, everything stays as it was, except that no card is charged, and the payer may withdraw the request. A renewal whose day has passed by then isn't made up for; they pay by hand (our choice).
- `LEAVE-03` It must never be more than was paid. If the bank refuses, nothing is noted.
- `LEAVE-04` The receipt for the return is the bank's; which papers a transfer needs is Q-43. The page says "как написано в оферте" and promises no more, until the lawyer has worded it (Q-42).

## The full download

One ZIP with everything of an organisation. Any member may ask, at any time, also after a lapse; after closing whoever [still has access](#closing-an-organisation). Support may not.

`LEAVE-05` **It must be enough without us**: opened in Excel in three years, it gives October's 48.00 Gcal again, with the days that were estimated.

| In it | Content |
| --- | --- |
| "Прочтите.txt" | what lies where, the units, the moment it was made |
| Buildings, points, meters | archived ones too; opening readings and where they were read; verifications |
| Readings | every version of every day, with source, file and line or person, reason, and which one counts |
| Periods | the figures of every closed one, each version; causes, the supplier's heat and its document, notes; closing days and changes |
| Journals | every one in both formats, with its marks; old journals as they came |
| Files | every uploaded file as it came, with what became of it; acts of failure |
| Suppliers and contract data | every value there ever was |
| Members and the record of changes | names, roles, from when to when; every entry; what support looked at |

- `LEAVE-06` **Email addresses may be in it only if an administrator asked for them.** Open invitations never.
- `LEAVE-07` It must belong to whoever asked: nobody else sees or fetches it, and neither do they once they have left. For 7 days, then it is deleted; one can ask again. One at a time for each person.
- `LEAVE-08` One may leave the page; a mail says when it is ready. If a part fails, there must be no file: **half a download never looks like a whole one**.
- `LEAVE-09` Lists are CSV that a Russian Excel opens: semicolon, decimal comma, days as `22.10.2026`. A text that begins like a formula [can't run](../operations/installation.md#files-from-outside).
- `LEAVE-10` A building that was [handed over](access.md#handing-over-a-building) is in the old company's download as it was that day.
- `LEAVE-11` Asking for it must be recorded.

`LEAVE-12` **Whoever stores something new for an organisation puts it in here**, in the same pull request. A test compares the tables that belong to an organisation with what the ZIP holds.

## Closing an organisation

D-24. An administrator types its name and their password. Quotation marks of any shape count as the same (our choice: «» are on no ordinary keyboard). It can't be undone.

- `LEAVE-13` **First the page must say what is left undone**, for each building [as before archiving](buildings-and-meters.md#archiving-and-bringing-back), and offers the full download.
- `LEAVE-14` **Whoever is an administrator that day may sign in, read and download for 3 years.** All others must lose access at once. Invitations, support's access, a [request for the role](new-administrator.md) and an offered building end, and so do all mails about work. Nobody can be let in any more. A strip on every page says when it was closed and until when it can be read.
- `LEAVE-15` Files that wait are dropped, no new period begins, and its buildings count in no subscription. If that covers nothing else, [it doesn't renew](subscription.md#who-covers-an-organisation).
- `LEAVE-16` **The data must be kept until the same day three years later**: closed on 15 March 2027, until 15 March 2030; on 29 February, until the 28th.

`LEAVE-17` **Nothing removes an organisation by itself** (D-24). The platform lists those whose day has come, and a person of ours confirms each by name. This is built before 2030 (D-56); only the day is stored now. 30 days before, those who can still read get a mail. Data that [another organisation may read](access.md#handing-over-a-building) stays (I-13).

An organisation in which nothing happens is not closed by us.

## Removing an account

A person does it themselves, with their password. It withdraws the consent and can't be undone.

- `LEAVE-18` **It must be refused while they are the only administrator** of an organisation that isn't closed; the page names each, and the two ways on: another administrator, or closing it.
- `LEAVE-19` **If they pay**, the page must say first until when their organisations are covered, that nothing renews, and what they would get back. Afterwards nobody can claim it on the site.
- `LEAVE-20` If they are the last who can read a closed organisation, the page says that nobody can from then on.
- `LEAVE-21` **Email, password, sessions, links and the card must be erased at once**, the card [at the bank too](paying.md#renewal), and memberships end. What was paid goes on until the paid date.
- `LEAVE-22` **The name must stay in the records of their organisations**, so that a typed number still leads to a person (I-07). The company needs it, and [we keep it on its instruction](../../research/accounts-and-law.md#the-company-is-the-operator-we-act-for-it) (D-53). It goes with the last such organisation; if there was none, at once.
- `LEAVE-23` The address is free for a new account, which has nothing of the old one. That also brings a second trial. We accept it: otherwise we would have to keep a list of erased addresses (our choice).

## What we keep about people

| What | Until |
| --- | --- |
| Name, email, password | the account is removed; the name [as above](#removing-an-account) |
| Which consent, when | 3 years after the account was removed, to prove it (Q-42) |
| Payments with the [payer's details](paying.md#who-pays) | the end of [the fifth year after the year of payment](../../research/accounts-and-law.md#payments-are-kept-until-the-end-of-the-fifth-year): one of 15 January 2027 until 31 December 2032 |
| Card | the bank's name for it and four digits, until it is removed |
| Address of somebody invited | 30 days after the invitation ended |
| Mails with their address; messages | 30 days after the last attempt; 90 days after they are gone |
| Ended sessions with time, browser and system | 90 days |
| Wrong passwords, by a keyed hash of the address | one day |
| Responsible person and telephone of a building | the organisation's data goes |
| Backups | [30 days at most](../operations/recovery.md#backups) |
| Log of the program; the proxy's, with the caller's address | [30 days; 14 days](../operations/installation.md#what-is-logged) |

- `LEAVE-24` **No IP address may be stored in the database.** Who signs a journal signs on paper; we don't store who.
- `LEAVE-25` **Erasing must leave a proof** ([why](../../research/accounts-and-law.md#deleting-has-to-be-proven)): the id, which kinds of data, why and on which day, never a name or an address. It is kept for 3 years and lies [outside the database as well](../operations/recovery.md#when-the-server-is-lost), because **whoever restores an older state erases again what it names**. A command prints a month of it as an act to sign. Whether an id is enough is Q-42.
- `LEAVE-26` A new kind of personal data must get a row here first.

### Letters about personal data

They come to the address on the site, also from people without an account, such as the responsible person on a form. [The law's days](../../research/accounts-and-law.md#deleting-has-to-be-proven):

| Somebody asks | We | Within |
| --- | --- | --- |
| what we hold about them | send what a command prints for their email | 10 working days; 5 more if we tell them why |
| to correct it | correct it, or show where they can | 7 working days |
| to stop, or to erase it | have them [remove the account](#removing-an-account); if they can't, do the same for them, with its proof | 10 working days |
| about something a company has entered | pass it on to that company and say so | at once (our choice) |

We answer only to the address we have stored: otherwise anybody could ask about anybody (our choice). Whoever has lost it proves in another way who they are; a person of ours decides.

## Must never happen

- `LEAVE-27` A download holds a row of another organisation, or an address nobody asked for.
- `LEAVE-28` A closed organisation, or an erased person, is back after a backup was restored.
- `LEAVE-29` Somebody removes their account and is charged afterwards.

## Pages

Where a picture differs, this text counts.

| Page | Pictures | Must be visible |
| --- | --- | --- |
| Organisation, general | [general](../../design/screens/organisation/org-general.png) | |
| Closing | [dialog](../../design/screens/organisation/close-org.png) | what is left undone |
| Account | [account](../../design/screens/account/account.png), removing it: [the only administrator](../../design/screens/account/account-remove-alone.png), [who pays](../../design/screens/account/account-remove.png) | what follows for payer and administrator |
| Money back; ours beside it | [the sum](../../design/screens/subscription/money-back.png), [asked for](../../design/screens/subscription/subscription-returning.png), [ours](../../design/screens/platform/return-dialog.png) | the sum before asking, and until when everything works |

## Good when

| What a person can tell us | Until then, a session checks |
| --- | --- |
| A bookkeeper finds October in the ZIP without help | unpack it, add up October's days that count: 48.00 Gcal as in `october.json`; the journal's files are the stored ones byte for byte |
| Whoever leaves knows beforehand what they get | both rows of `returned`; then three days pass before we note it, and the sum is the same |
| A company closes and is asked for October a year later | close it with two administrators and a keeper: one downloads after a lapse and after a year, the keeper is out at the next click |
| Whoever removes their account is gone | search every table and the bank's stand-in for name, address and card: the name is only in the records, the address only in details of payments that named it; restore yesterday's backup and search again |

## Build order

1. The full download, `form_october.json` and `october.json` in hand. 2. Closing. 3. Removing an account, with the proof of erasure. 4. Money back (`returned` in `money.json`).

## Open questions

- Whether a sum may come back for a month that was bought ahead and hasn't begun. By D-28 it doesn't.
- How long erased data may stay in backups (Q-42).
