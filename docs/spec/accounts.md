# Accounts

Summary: users, organisations, members, roles, buildings, invitations, sign-in, access for our support, the record of changes, what people are told, the full download, and what happens to personal data.
Read this when: you build in the module `accounts`, you need to know who may do an action, you record a change, or you send somebody a message. Paying and the limit are in [accounts-subscription.md](accounts-subscription.md).

Fields are in [data-model.md](data-model.md#entities-of-accounts). A rule without a source is my own choice; the reason stands beside it.

## Users

- **Signing up** (D-26) asks for name, email and [consent](#consent-and-offer). The answer is always "we sent you a letter", so nobody learns who has an account. A new address gets a link, valid for 24 hours, that opens a page to choose a password; only then does the account exist, and the person is signed in. A known address gets a letter saying that an account exists, with a link to set a new password. So there are no unconfirmed accounts, and nobody can put their own password on somebody else's address.
- A later sign-up for the same address makes the earlier link invalid. Any link that somebody opened from the mailbox proves the address; no second proof is asked.
- **Email** is kept in lower case, without spaces around it, at most 254 characters. **Name** has 1 to 100 characters and is what the record of changes shows. **Password** has 10 to 200 characters and is not the email; there are no other demands, because length is what helps. It is stored with Argon2id (19 MiB, 2 passes, 1 thread) and a salt of its own.
- **A new email** counts after the link sent to it is opened (24 hours); until then the old one does. The password is needed for it, and the old address is told. If the new address has an account already, the answer is the same, and that address gets a notice without a link.
- **A forgotten password:** a link valid for 1 hour, once. The answer is the same whether or not the address is known. A new password ends every session of the user, and the user is told by mail. Changing it while signed in takes the old one.
- **Attempts:** after 10 wrong passwords for one email within 15 minutes, further ones answer `accounts.too_many_attempts` until 15 minutes have passed since the first, also with the right password. The count is kept in `sign_in_failure` for the typed address, whether or not it has an account, and is increased in one statement, so that attempts at the same moment all count. A right password deletes the row. A password that is asked for while signed in counts the same way. A new password set through the link ends this at once. A wrong email and a wrong password both answer `accounts.credentials`.
- **Letters** that a stranger can cause (signing up, forgotten password, new address): 5 in an hour to one address. A further request is answered as usual and sends nothing. They are counted in `mail`. Other mail has no such limit.
- **A link** is `<site>/link#<token>`, for every purpose. The token is 32 random bytes in base64url; the database holds only its SHA-256. It stands after the `#`, because a browser sends this part to nobody, so it is in no log.
- A link that is used, too old or replaced answers `accounts.link_expired`, whatever it was for.

### Consent and offer

Law 152-FZ asks for a consent to the processing of personal data that stands apart from every other text (since 1 September 2025, article 9); a sale over the internet needs a public offer. What the texts say is for the owner's lawyer; what the platform does with them is my own choice:

- **When.** Whoever gives us their name and email for the first time ticks a box of its own, which is empty at first: on the page for signing up, and on the page of an invitation if the address has no account. Without it the button stays inactive, and the server answers `platform.invalid` with the field `consent_version`. The box links to the text of the [consent](public-site.md#pages) and, in a sentence of its own, to the policy.
- **What is stored:** which text, its version and the moment, in `accepted_document`. A [version](#versions-of-the-legal-texts) is a date; the interface sends the one it showed. Until the account exists it waits in `user_link` and disappears with it.
- **The offer** is accepted by paying: beside the button stands "Оплачивая, вы принимаете оферту" with the link. The payment keeps the version (`offer_version`), and `accepted_document` gets a row the first time. A renewal by the timer keeps the version of the payment before it.
- **A new version** of a text asks nobody by itself. The offer that counts is the one of the last payment. If the lawyer says that everybody has to consent anew, that is a feature.
- **Withdrawing the consent** is removing the account, or a letter to us; the policy says so.

### Versions of the legal texts

- Each text is a file `frontend/src/site/legal/<consent, offer or policy>/<date>.md`, and its version is that date. `make gen` writes the list of them, with the mark `draft`, into the module `accounts`. So the pages and the program always know the same versions.
- **The latest date holds,** from the release that brings it. `make verify` refuses a date after today: a text that is to hold later is merged on its day.
- `GET /accounts/site` names the versions of consent and offer that hold. The interface takes them from there when it draws a box or the button to pay.
- The server accepts only these. If a text changed while the page was open, the answer is `accounts.text_changed`: the interface asks for `site` again past its cache, empties the box, and the person agrees to the new text or doesn't.

### Before the site is open

The public pages have to be up before anybody may be let in: the bank looks at them, and the lawyer's texts may still be drafts. So the setting `SIGN_UP` is either `open` or the addresses that may sign up already, ours and the bank's. For any other address signing up answers `accounts.not_open`, and the page says so above the form. Invitations and signing in work as always. In production the program doesn't start with `SIGN_UP=open` while one of the three texts that hold is a draft. This is for the time before the launch only; afterwards anyone may sign up (D-26).

### Sessions

A session is 32 random bytes in the cookie `yp_session` (`HttpOnly`, `Secure`, `SameSite=Lax`, path `/`). The database holds only their SHA-256. It ends after 30 days without use, on signing out, or when the user ends it in their settings, where all are listed with their last use. Both cookies below have `Max-Age` of 30 days and are set again with the first request of a day, so closing the browser signs nobody out. Changing the password ends all others. A request that changes something must also carry an `Origin` header equal to the site's own address; otherwise the answer is `accounts.origin`. The one exception is the notification of a payment provider, which proves itself by its signature. Beside it the browser gets a cookie `yp_in=1` that scripts may read and that proves nothing: with it the proxy leads from the [public first page](public-site.md#who-is-signed-in-already) into the product. It is set and deleted together with the session, and deleted with every answer `platform.sign_in`.

Memberships are read with every request and never cached. So whoever is removed is out with their next click (C-02).

### Removing an account

A person removes their own account with their password. It is refused with `accounts.last_administrator` while they are the only administrator of an active organisation: they name another one or close it first. Then:

- the email, password, sessions and links are erased, memberships end, a stored card is deleted at the provider and here, and renewal stops. What was paid goes on covering its organisations until the paid date, and then the usual 14 days run for them;
- the name stays, but only in the records of organisations they belonged to, so that a number typed by hand still leads to a person (principle 4 of the [product](product.md#the-promise)). It goes with the data of the last such organisation; if there was none, it goes at once. The organisation answers for its journals, and we keep them on its behalf. **To be checked by the lawyer of D-24.**

The email can be used for a new account afterwards. It is a new user, without the old memberships. A trial is given once per user (D-26), so a person can get a second one this way. That is accepted: the platform keeps no list of erased addresses.

## Organisations

- Any user creates one: name (1 to 200 characters, printed at the top of the journal) and time zone, proposed from the browser. They become its first administrator. It joins the subscription of its creator; if they have none, their trial starts ([rule](accounts-subscription.md#the-trial)). If their subscription has [lapsed](accounts-subscription.md#what-a-lapsed-subscription-stops), which after a trial is 14 days after its last day, the answer is `accounts.subscription_lapsed`.
- An administrator changes the name and the time zone. Journals that exist keep the old name.
- **Closing it** (D-24) is for an administrator, who types its name and their password. Quotation marks of any shape count as the same there (my own choice: «» are on no ordinary keyboard, and most names have them). It can't be undone. On that day:
  - whoever is an administrator then can go on signing in, reading and downloading. All other memberships end, and with them every invitation and access for support;
  - its units are released and no subscription covers it any more. The event `accounts.organisation_closed.v1` makes `ingestion` drop its waiting imports;
  - `remove_after` is the same calendar day three years later (28 February for 29 February). 30 days before, the remaining administrators get a mail. Then everything is deleted ([how](operations.md#removing-a-closed-organisation)).
- An organisation where nothing happens is not closed by itself: D-24 deletes nothing while it is used, and "used" is for its people to say.

## Members

- An administrator **invites** by email and role. The link is a row of `user_link` that names organisation and invitation; it is valid for 7 days and once; used, withdrawn or too old it answers `accounts.link_expired`. Sending it again makes a new link with 7 new days, and the old one dies. A second invitation to the same address replaces the first, with its role.
- Whoever opens the link and is signed in with the invited address joins with one click. Without an account they choose name and password on that page, with the [consent](#consent-and-offer); with one, they sign in first. Signed in with another address, the answer is `accounts.invitation_other_email`. Inviting a member answers `accounts.already_member`.
- An administrator changes a member's **role** or **removes** them. Any member may leave. The last administrator can neither leave nor lose the role: `accounts.last_administrator`.
- What a removed person did remains, under their name.
- If they pay for the organisation, it stays covered until an administrator [puts it under another subscription](accounts-subscription.md#which-organisations-a-subscription-covers).

## Roles

D-22. The three roles of an organisation, and support while access is open. "Payer" is whoever pays for the subscription and needs no role (D-36).

| Action | Administrator | Journal keeper | Viewer | Support |
| --- | --- | --- | --- | --- |
| See buildings, readings, periods, journals, imports, the record of changes; download any file and journal | yes | yes | yes | yes, except the full download |
| Ask for the [full download](#the-full-download) | yes | yes | yes | no |
| Add, change, archive, restore a building; set the last day of its periods | yes | no | no | no |
| Contract data, device settings, supplier, due day | yes | yes | no | no |
| Add, replace, reset a meter; archive a metering point | yes | yes | no | no |
| Upload files, retry and drop imports | yes | yes | no | no |
| Enter or correct a day, answer a check, choose between two values | yes | yes | no | no |
| Move the end of a period, split it, name a cause, enter the supplier's heat | yes | yes | no | no |
| Close a period, make a journal again, mark it as sent, accepted or returned | yes | yes | no | no |
| Upload and hide old journals | yes | yes | no | no |
| Members, invitations, organisation name, time zone | yes | sees names and roles | sees names and roles | sees names and roles |
| Open and end access for support; see its use | yes | no | no | no |
| Close the organisation | yes | no | no | no |
| Put the organisation under their own subscription | yes | no | no | no |
| See that the subscription is overdue or lapsed, and the day on which it lapses | yes | yes | yes | yes |
| See the paid number and date, and how many units this organisation uses | yes | no | no | no |
| Pay, add units, renew for fewer, cancel | payer | payer | payer | no |

A platform administrator, without any organisation, does this: device models, profiles and their samples; journal templates; prices; payments by invoice; notes of refunds. They see users only as far as an invoice needs it: by typing an exact email they get the name and the subscription, not the organisations.

The mark of a platform administrator is set in the database by whoever runs the server ([operations.md](operations.md#the-first-platform-administrator)). No request sets it.

## Buildings

- An administrator adds one with an address (1 to 300 characters) and, if they like, a name. The last day of its periods is asked on the same page and belongs to `periods`; supplier and contract data belong to `journals`. The interface sends these as separate requests, and a building without them is complete: the page says what is missing.
- Two buildings of an organisation may not have the same address, archived ones included: `accounts.address_taken`. Whoever wants that one back restores it. Letters' case and repeated spaces don't count.
- Changing the address changes no journal that exists.
- **Archiving** (D-23): the building and its metering points stop counting at once, and it leaves the overview. Its readings and journals can be read. Nothing in it can be changed, a file for its meters waits with `accounts.building_archived`, and an open correction stays open. The event `accounts.building_archived.v1` tells the others.
- **Restoring** claims a unit for the building and for each point that was released with it; if they don't all fit, the answer is `accounts.unit_limit` and nothing is restored. Periods are made up to today. After a long pause the keeper usually records new opening readings, so that the pause is a gap ([metering.md](metering.md#replacing-or-resetting-a-meter)).
- A building does not move to another organisation (D-29). The old one archives it, the new one adds it again and types the opening readings. The address may exist in both.

## Access for support

D-22: support sees an organisation only while one of its administrators has opened access.

1. An administrator opens it for 1 to 7 days, 3 proposed, with a note on what it is about. All administrators get a message.
2. The open accesses are listed for platform administrators, with the organisation's name, the note and the end. Any of them may use one. It is not opened for a named person, because the organisation can't know who is on duty. Each use is named.
3. **Entering** creates a membership with the role `viewer` that ends with the access, and ties the platform administrator's session to it. While it is tied, their scope holds this one organisation and none of their own, so that no request can mix two. Leaving unties it. A membership of this kind counts only in a session that is tied to its access: `accounts.authenticate` passes it over in every other one, so no request can escape the record of the next point.
4. Every request of a tied session writes a row of `support_use` with person, time, method, address and object before it is answered. If the row can't be written, the request fails. `accounts.authenticate` therefore gets the method and the path of the request.
5. An administrator ends the access at any moment, and the next request is refused. Otherwise it ends by time. Closing the organisation ends it.
6. The administrators see the list of uses, newest first, for as long as the organisation's data exists.

Support gets no full download: it is the one request that copies everything at once. This is my choice. While an organisation is lapsed or units are locked, access can still be opened (D-38).

## What another module asks

Fields, answers and faults of each operation are in [contracts.md](contracts.md#operations-of-accounts), and so are its events.

**`accounts.check_write`** says whether something may be changed: nothing, or the first of these that holds: `accounts.organisation_closed`, `accounts.building_archived`, `accounts.unit_locked`, `accounts.subscription_lapsed`. It takes the organisation and, where the request is about one, the building **and** the metering point.

**`accounts.names`** gives names only of those who are or were members of an organisation in scope, or of support that used an access to it.

Every request in the four other modules that changes something calls `accounts.check_write` first. The exceptions are those of D-38 ([list](accounts-subscription.md#what-a-lapsed-subscription-stops)). Background work doesn't stop because a subscription lapsed meanwhile: what was accepted while it was allowed is finished. `ingestion` alone asks before it takes a file, because the unit of the meter may be locked while the organisation as a whole may work.

**`accounts.day_started.v1`** appears once a day for each organisation, at 9:00 in its time zone, and says whether it is closed ([ADR-0008](../adr/0008-work-at-a-set-time.md)). Reminders and new periods hang on it. For a closed organisation only `accounts` acts on it.

## Record of changes

Every change by a person is recorded by the module that makes it, in the same transaction ([fields](data-model.md#record-of-changes)). Any member reads the record. It is kept as long as the organisation's data (D-24), and nobody can change it.

| Module | Actions |
| --- | --- |
| `accounts` | `organisation_created`, `organisation_changed`, `organisation_closed`, `member_invited`, `invitation_withdrawn`, `member_joined`, `role_changed`, `member_removed`, `building_added`, `building_changed`, `building_archived`, `building_restored`, `support_opened`, `support_ended`, `subscription_changed` (which subscription covers it), `unit_locked`, `unit_unlocked`, `export_requested` |
| `metering` | `meter_added`, `meter_changed`, `meter_replaced`, `meter_reset`, `point_renamed`, `point_archived`, `point_restored`, `day_entered`, `day_taken_back`, `day_chosen`, `check_answered` |
| `ingestion` | `file_uploaded`, `import_retried` (also with another order of the date), `import_dropped` |
| `periods` | `closing_day_set`, `replacement_taken_back`, `opening_day_changed`, `end_moved`, `end_moved_back`, `period_split`, `split_removed`, `cause_named`, `supplier_heat_entered`, `supplier_heat_removed`, `period_closed`, `correction_found` (by the platform) |
| `journals` | `supplier_changed` (added, renamed, archived, another template), `building_supplier_set` (supplier and due day), `requisite_changed`, `journal_made`, `journal_sent`, `journal_accepted`, `journal_returned`, `mark_taken_back`, `old_journal_added`, `old_journal_hidden` |

The `action` in the table is the module's name, a full stop and this word: `periods.end_moved`. `member_invited` keeps the role and no address, because an [address is erased](#personal-data) and a record is not. Reading and downloading by members is not recorded; by support it is. Payments are their own record. What a platform administrator changes in profiles, templates and prices is visible in their versions, each with person and time.

## What people are told

`accounts` stores a message for each person and sends the mail. A message appears in the bell on every page until its cause is gone; the module that sent it says so with `accounts.clear_notice`. Texts are in [screens-messages.md](screens-messages.md#messages-and-mail).

| Kind | When | To |
| --- | --- | --- |
| `journals_due` | in the morning two days before the day the supplier wants the journal ([below](#the-reminder-before-the-due-day)); one mail for the organisation, naming all such buildings | keepers, administrators |
| `readings_missing` | in the morning after a period ended, if it has no reading at all; one mail for the organisation | keepers, administrators |
| `correction_found` | the message at once; one mail the next morning, naming all buildings where a sent journal has got a correction since the last such mail and still has it | keepers, administrators |
| `journal_returned` | a journal was marked as returned | keepers and administrators, except who marked it |
| `support_opened` | access was opened | administrators |
| `subscription` | see [Reminders](accounts-subscription.md#reminders-and-retries) | the payer; the administrators when it is overdue, lapsed, given up or taken over |
| `export_ready` | the full download can be fetched | who asked |
| `organisation_removed_soon` | 30 days before the data is deleted | the administrators who remain |

"In the morning" is the event `accounts.day_started.v1`, 9:00 in the organisation's time zone. Messages about a subscription go out at 10:00 in the subscription's.

- Each member can switch off mails about work (`journals_due`, `readings_missing`, `correction_found`, `journal_returned`) for an organisation. The messages on the page stay.
- **What a message is about** (`subject_id`) and its `day`, which together with the kind make it unique, so that news delivered twice makes one message:

| Kind | Subject | Day | Gone when |
| --- | --- | --- | --- |
| `journals_due` | period | its due date | its newest journal is sent or accepted; building or point is archived |
| `readings_missing` | period | its last day | a reading arrived, it was closed, or building or point is archived |
| `correction_found` | period | the day it was found | it was closed again, or the change was undone |
| `journal_returned` | period | the day it was recorded | a new journal is made, or it is marked otherwise |
| `support_opened` | access | its first day | the access ended |
| `subscription` | subscription, for the payer; organisation, for administrators | the day of the news | the next news of the same subject, or it is paid: for the payer with the payment, for administrators by the news `covered` |
| `export_ready` | export | the day it was ready | the file is deleted |
| `organisation_removed_soon` | organisation | `remove_after` | never |

- **A newer message takes the place of an older one** with the same kind and subject: the older is cleared in the same step. So a period whose due date moved is in the bell once.
- **In the bell,** messages of the same kind, organisation and day are one line with their number, such as "Показания изменились после закрытия: 3 дома". `journals_due` and `readings_missing` are grouped by the day on which they were stored.
- A message is for whoever was a member when it was stored. Whoever joins later sees the month, not old messages.
- The payer's messages about their subscription belong to no organisation and lie in `payer_notification`; the bell shows both.
- The mails about work are stored with their organisation (`organisation_id`). When a membership ends, those that wait for this person and organisation are deleted in the same step, so nobody gets a mail about an organisation they have left. Mail that can't be sent is tried again after 1, 5, 15 and 60 minutes, then every 6 hours for 3 days, and is then `failed`. Nothing else waits for a mail.

### The reminder before the due day

`journals` decides it each morning, because it knows due days and sent journals:

1. The **due date** of a period is the first due day of a building on or after the period's last day. The period to 23 October with the due day 25 is due on 25 October, with the due day 5 on 5 November. If a month has no such day, its last day counts.
2. The **reminder date** is two days before the due date, but not before the period's last day, because until then nothing can be closed (D-32).
3. Every period whose reminder date is today or earlier, whose newest journal is not `sent` or `accepted`, and that has not been in such a mail yet, goes into the mail of today. So each period is named once, also after an outage.

A building without a due day has no reminder; its page says so.

## The full download

C-21: one ZIP file with everything of an organisation, for any member, also after the subscription lapsed or the organisation was closed. Email addresses of members are in it only if an administrator asked for them; open invitations are not in it.

1. The member asks. `accounts` stores the `export` in the state `received` and publishes `accounts.export_requested.v1`. An export belongs to the one who asked: nobody else sees or fetches it, because it may hold addresses. While theirs is being made, asking again returns it.
2. Each of the other four modules hands over its files with `accounts.add_export_files`, at most 20 MB a call, and says which call is its last: `metering` a CSV of all readings with all revisions for each metering point, and its record; `ingestion` the uploaded files, a list of imports and its record; `periods` the statements as JSON, the closing days and its record; `journals` every journal in both formats, the old journals, suppliers with due days, contract data and its record. `accounts` adds buildings, members and its own record.
3. When all have finished it is `ready`. The download reads the files one after another from the database, so its size does not matter to memory. It can be fetched for 7 days, then the copy is deleted. If a module fails eight times, the export is `failed` and may be asked for again.

The tables are `export` (`with_addresses boolean`, `state` (`received`, `ready`, `failed`), `handed_over text[]`: the modules that have finished, `ready_at?`, `delete_after`; `created_by` is who asked) and `export_file` (`export_id`, `module`, `path text`, `bytes`), both of the kind `organisation`. They are deleted by the consumer `accounts.daily`, which listens to `accounts.day_started.v1` like every work inside one organisation. Names and folders inside the ZIP are in [screens-messages.md](screens-messages.md#the-full-download).

## Personal data

| What | Where | Until |
| --- | --- | --- |
| Name, email, password hash of users | `user_account` | the person removes the account; the name as [above](#removing-an-account) |
| Address of an invited person | `invitation` | 30 days after it was accepted, withdrawn or expired |
| Address and content of mails | `mail` | 30 days after sending or the last attempt |
| Session times | `session` | 90 days after the end |
| What a person agreed to, and when | `accepted_document`, `user_link` | 3 years after the account was removed, to prove the consent; to be checked by the lawyer |
| Failed sign-ins: a keyed hash of the address | `sign_in_failure` | one day |
| Messages | `notification`, `payer_notification` | 90 days after they are gone |
| The responsible person and telephone of a building, printed on the form | `supplier_requisite`, `journal` | with the organisation's data |
| Card | only the provider's token and the last four digits | the payer removes it or their account |

Who signs a journal signs on paper; the platform does not store who. No IP address is stored in the database. What the server's own log keeps is in [operations.md](operations.md#what-is-logged).

## Errors

`accounts.user`, `accounts.session`, `accounts.organisation`, `accounts.member`, `accounts.invitation`, `accounts.building`, `accounts.support_access`, `accounts.notification`, `accounts.export`, `accounts.payment`, `accounts.payer` (not found); `accounts.credentials`, `accounts.origin` (forbidden); `accounts.link_expired`, `accounts.last_administrator`, `accounts.already_member`, `accounts.invitation_other_email`, `accounts.address_taken`, `accounts.export_not_ready`, `accounts.text_changed`, `accounts.not_open`, `accounts.organisation_closed`, `accounts.building_archived` (conflict); `accounts.too_many_attempts`, `accounts.too_many_members` (limit); `accounts.password`, `accounts.name_differs`, `accounts.time_zone`, `accounts.support_days` (invalid). Those of paying are in [accounts-subscription.md](accounts-subscription.md#errors).
