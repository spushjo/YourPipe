# Accounts

Summary: users, organisations, members, roles, buildings, invitations, sign-in, access for our support, the record of changes, what people are told, the full download, and what happens to personal data.
Read this when: you build in the module `accounts`, you need to know who may do an action, you record a change, or you send somebody a message. Paying and the limit are in [accounts-subscription.md](accounts-subscription.md).

Fields are in [data-model.md](data-model.md#entities-of-accounts). A rule without a source is my own choice; the reason stands beside it.

## Users

- **Signing up** (D-26) asks for name, email and password. The answer is always "we sent you a letter", so nobody learns who has an account. A new address gets a link that confirms it, valid for 24 hours. A known one gets a letter saying that an account exists, with a link to set a new password.
- An unconfirmed user can sign in, ask for the letter again and change the address. Everything else answers `accounts.email_unconfirmed`.
- **Email** is kept in lower case, without spaces around it, at most 254 characters. **Name** has 1 to 100 characters and is what the record of changes shows. **Password** has 10 to 200 characters and is not the email; there are no other demands, because length is what helps. It is stored with Argon2id (19 MiB, 2 passes, 1 thread) and a salt of its own.
- **A new email** counts after the link sent to it is opened (24 hours). The old address is told. The password is needed for it.
- **A forgotten password:** a link valid for 1 hour, once. The answer is the same whether or not the address is known. A new password ends every session of the user, and the user is told by mail.
- **Attempts:** after 10 wrong passwords for one email within 15 minutes, further ones answer `accounts.too_many_attempts` until 15 minutes have passed since the first, also with the right password. The same number of letters is sent at most: 5 in an hour to one address; a further request is answered as usual and sends nothing.

### Sessions

A session is 32 random bytes in the cookie `yp_session` (`HttpOnly`, `Secure`, `SameSite=Lax`, path `/`). The database holds only their SHA-256. It ends after 30 days without use, on signing out, or when the user ends it in their settings, where all are listed with their last use. Changing the password ends all others. A request that changes something must also carry an `Origin` header equal to the site's own address; otherwise the answer is `accounts.origin`.

Memberships are read with every request and never cached. So whoever is removed is out with their next click (C-02).

### Removing an account

A person removes their own account with their password. It is refused with `accounts.last_administrator` while they are the only administrator of an active organisation: they name another one or close it first. Then:

- the email, password, sessions and links are erased, memberships end, a stored card is deleted at the provider and here, and renewal stops. What was paid goes on covering its organisations until the paid date;
- the name stays, but only in the records of organisations they belonged to, so that a number typed by hand still leads to a person (principle 4 of the [product](product.md#the-promise)). It goes with that organisation's data. The organisation answers for its journals, and we keep them on its behalf. **To be checked by the lawyer of D-24.**

The email can be used for a new account afterwards. It is a new user, without the old memberships. A trial is given once per user (D-26), so a person can get a second one this way. That is accepted: the platform keeps no list of erased addresses.

## Organisations

- Any confirmed user creates one: name (1 to 200 characters, printed at the top of the journal) and time zone, proposed from the browser. They become its first administrator. It joins the subscription of its creator; if they have none, their trial starts ([rule](accounts-subscription.md#the-trial)).
- An administrator changes the name and the time zone. Journals that exist keep the old name.
- **Closing it** (D-24) is for an administrator, who types its name and their password. It can't be undone. On that day:
  - whoever is an administrator then can go on signing in, reading and downloading. All other memberships end, and with them every invitation and access for support;
  - its units are released, no subscription covers it any more, and waiting imports are dropped;
  - `remove_after` is the same calendar day three years later. 30 days before, the remaining administrators get a mail. Then everything is deleted ([how](operations.md#removing-a-closed-organisation)).
- An organisation where nothing happens is not closed by itself: D-24 deletes nothing while it is used, and "used" is for its people to say.

## Members

- An administrator **invites** by email and role. The link is valid for 7 days (`accounts.invitation_expired` afterwards) and may be sent again or withdrawn. Whoever opens it signs in, or signs up with the invited address, which the link confirms. With another address signed in, the answer is `accounts.invitation_other_email`. Inviting a member answers `accounts.already_member`.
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
| Members, invitations, organisation name, time zone | yes | sees members | sees members | sees members |
| Open and end access for support; see its use | yes | no | no | no |
| Close the organisation | yes | no | no | no |
| Put the organisation under their own subscription | yes | no | no | no |
| See the paid number, the used number and the paid date | yes | no | no | no |
| Pay, add units, renew for fewer, cancel | payer | payer | payer | no |

A platform administrator, without any organisation, does this: device models, profiles and their samples; journal templates; prices; payments by invoice; notes of refunds. They see users only as far as an invoice needs it: by typing an exact email they get the name and the subscription, not the organisations.

The mark of a platform administrator is set in the database by whoever runs the server ([operations.md](operations.md#the-first-platform-administrator)). No request sets it.

## Buildings

- An administrator adds one with an address (1 to 300 characters) and, if they like, a name. The last day of its periods is asked on the same page and belongs to `periods`; supplier and contract data belong to `journals`. The interface sends these as separate requests, and a building without them is complete: the page says what is missing.
- Two buildings of an organisation may not have the same address: `accounts.address_taken`. Letters' case and repeated spaces don't count.
- Changing the address changes no journal that exists.
- **Archiving** (D-23): it stops counting at once and leaves the overview. Its readings and journals can be read. Nothing in it can be changed, a file for its meters waits with `ingestion.building_archived`, and an open correction stays open. The event `accounts.building_archived.v1` tells the others.
- **Restoring** claims a unit like a new building. Periods are made up to today. After a long pause the keeper usually records new opening readings, so that the pause is a gap ([metering.md](metering.md#replacing-or-resetting-a-meter)).
- A building does not move to another organisation (D-29). The old one archives it, the new one adds it again and types the opening readings. The address may exist in both.

## Access for support

D-22: support sees an organisation only while one of its administrators has opened access.

1. An administrator opens it for 1 to 7 days, 3 proposed, with a note on what it is about. All administrators get a message.
2. The open accesses are listed for platform administrators, with the organisation's name, the note and the end. Any of them may use one. It is not opened for a named person, because the organisation can't know who is on duty. Each use is named.
3. **Entering** creates a membership with the role `viewer` that ends with the access, and ties the platform administrator's session to it. While it is tied, their scope holds this one organisation and none of their own, so that no request can mix two. Leaving unties it.
4. Every request of a tied session writes a row of `support_use` with person, time, method, address and object before it is answered. If the row can't be written, the request fails. `accounts.authenticate` therefore gets the method and the path of the request.
5. An administrator ends the access at any moment, and the next request is refused. Otherwise it ends by time. Closing the organisation ends it.
6. The administrators see the list of uses, newest first, for as long as the organisation's data exists.

Support gets no full download: it is the one request that copies everything at once. This is my choice. While an organisation is lapsed or units are locked, access can still be opened (D-38).

## What another module asks

| Operation | Answers |
| --- | --- |
| `accounts.authenticate` | the scope for a session, method and path |
| `accounts.organisation` | an organisation in scope: name, time zone, closed or not |
| `accounts.buildings` | buildings by ids or all of an organisation: address, name, archived, locked |
| `accounts.check_write` | nothing, or the fault that forbids changes: `accounts.organisation_closed`, `accounts.subscription_lapsed`, `accounts.building_archived`, `accounts.unit_locked`. Takes the organisation, and a building or a metering point |
| `accounts.claim_unit`, `accounts.release_unit` | counts a building or metering point ([ADR-0007](../adr/0007-users-and-organisations.md#decision)) |
| `accounts.names` | names of users by ids, for "who did it"; only of those who are or were members of an organisation in scope, or of support that used an access to it |
| `accounts.notify` | stores a message for the members with given roles, once for each key |
| `accounts.add_export_files` | takes files for a full download |

Every request in the four other modules that changes something calls `accounts.check_write` first. The exceptions are those of D-38 ([list](accounts-subscription.md#what-a-lapsed-subscription-stops)). Background work does not ask: what was accepted while it was allowed is finished.

`accounts` publishes `accounts.building_archived.v1`, `accounts.building_restored.v1`, `accounts.export_requested.v1` and `accounts.day_started.v1`. The last one appears once a day for each organisation that is not closed, at 9:00 in its time zone ([ADR-0008](../adr/0008-work-at-a-set-time.md)). Reminders and new periods hang on it.

## Record of changes

Every change by a person is recorded by the module that makes it, in the same transaction ([fields](data-model.md#record-of-changes)). Any member reads the record. It is kept as long as the organisation's data (D-24), and nobody can change it.

| Module | Actions |
| --- | --- |
| `accounts` | `organisation_created`, `organisation_changed`, `organisation_closed`, `member_invited`, `invitation_withdrawn`, `member_joined`, `role_changed`, `member_removed`, `building_added`, `building_changed`, `building_archived`, `building_restored`, `support_opened`, `support_ended`, `subscription_changed` (which subscription covers it), `unit_locked`, `unit_unlocked`, `export_requested` |
| `metering` | `meter_added`, `meter_changed`, `meter_replaced`, `meter_reset`, `point_archived`, `point_restored`, `day_entered`, `day_chosen`, `check_answered` |
| `ingestion` | `file_uploaded`, `import_retried`, `import_dropped` |
| `periods` | `closing_day_set`, `end_moved`, `period_split`, `split_removed`, `cause_named`, `supplier_heat_entered`, `supplier_heat_removed`, `period_closed`, `correction_found` (by the platform) |
| `journals` | `supplier_changed`, `requisite_changed`, `journal_made`, `journal_sent`, `journal_accepted`, `journal_returned`, `mark_taken_back`, `old_journal_added`, `old_journal_hidden` |

The `action` in the table is the module's name, a full stop and this word: `periods.end_moved`. Reading and downloading by members is not recorded; by support it is. Payments are their own record. What a platform administrator changes in profiles, templates and prices is visible in their versions, each with person and time.

## What people are told

`accounts` stores a message for each person and sends the mail. A message appears in the bell on every page, unread until opened or until its cause is gone. Texts are in [screens.md](screens.md#messages-and-mail).

| Kind | When | To |
| --- | --- | --- |
| `journals_due` | at 9:00, two days before the due day of a building whose ended period has no sent journal; one mail for the organisation, naming all such buildings | keepers, administrators |
| `readings_missing` | the day after a period ended, if it has no reading at all; one mail for the organisation | keepers, administrators |
| `correction_found` | a sent journal has an open correction, at most one mail a day for the organisation | keepers, administrators |
| `journal_returned` | a journal was marked as returned | keepers and administrators, except who marked it |
| `support_opened` | access was opened | administrators |
| `subscription` | see [Reminders](accounts-subscription.md#reminders-and-retries) | the payer; the administrators when it is overdue or lapsed |
| `export_ready` | the full download can be fetched | who asked |
| `organisation_removed_soon` | 30 days before the data is deleted | the administrators who remain |

- "Two days before" for a due day of the 25th is the 23rd. If the due day does not exist in a month, its last day counts. If the period ends later than that, the message goes out the day after the period ended.
- A building without a due day is not in the mail and has no reminder. The page of the building says so.
- Each member can switch off mails about work (`journals_due`, `readings_missing`, `correction_found`, `journal_returned`) for an organisation. The messages on the page stay.
- A message has a key (kind, subject, day), so news delivered twice makes one message.
- Mail that can't be sent is tried again after 1, 5, 15 and 60 minutes, then every 6 hours for 3 days, and is then `failed`. Nothing else waits for a mail.

## The full download

C-21: one ZIP file with everything of an organisation, for any member, also after the subscription lapsed or the organisation was closed.

1. The member asks. `accounts` stores the `export` in the state `received` and publishes `accounts.export_requested.v1`. While one is being made, asking again returns that one.
2. Each of the other four modules hands over its files with `accounts.add_export_files`, at most 20 MB a call, and says which call is its last: `metering` a CSV of all readings with all revisions for each metering point, and its record; `ingestion` the uploaded files, a list of imports and its record; `periods` the statements as JSON and its record; `journals` every journal in both formats, the old journals, contract data and its record. `accounts` adds buildings, members and its own record.
3. When all have finished it is `ready`. The download reads the files one after another from the database, so its size does not matter to memory. It can be fetched for 7 days, then the copy is deleted. If a module fails eight times, the export is `failed` and may be asked for again.

The tables are `export` (`state`, `ready_at?`, `delete_after`) and `export_file` (`export_id`, `module`, `path text`, `bytes`), both of the kind `organisation`. Names and folders inside the ZIP are in [screens.md](screens.md#the-full-download).

## Personal data

| What | Where | Until |
| --- | --- | --- |
| Name, email, password hash of users | `user_account` | the person removes the account; the name as [above](#removing-an-account) |
| Address of an invited person | `invitation` | 30 days after it was accepted, withdrawn or expired |
| Address and content of mails | `mail` | 30 days after sending |
| Session times | `session` | 90 days after the end |
| The responsible person and telephone of a building, printed on the form | `supplier_requisite`, `journal` | with the organisation's data |
| Card | only the provider's token and the last four digits | the payer removes it or their account |

Who signs a journal signs on paper; the platform does not store who. No IP address is stored in the database. What the server's own log keeps is in [operations.md](operations.md#what-is-logged).
