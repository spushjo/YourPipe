# Organisations, members, buildings

Summary: organisations and how one is closed, members and invitations, the table of who may do what, buildings, and access for our support.
Read this when: you need to know who may do an action, or change organisations, members, roles, buildings or the access of support.

A rule without a source is my own choice. The reason stands beside it.

## Organisations

- Any user creates one: name (1 to 200 characters, printed at the top of the journal) and time zone, proposed from the browser. They become its first administrator. It joins the subscription of its creator; if they have none, their trial starts ([rule](subscription.md#the-trial)). If their subscription has [lapsed](subscription.md#what-a-lapsed-subscription-stops), which after a trial is 14 days after its last day, the answer is `accounts.subscription_lapsed`.
- An administrator changes the name and the time zone. Journals that exist keep the old name.
- **Closing it** (D-24) is for an administrator, who types its name and their password. Quotation marks of any shape count as the same there (my own choice: «» are on no ordinary keyboard, and most names have them). It can't be undone. On that day:
  - whoever is an administrator then can go on signing in, reading and downloading. All other memberships end, and with them every invitation and access for support;
  - its units are released and no subscription covers it any more. The event `accounts.organisation_closed.v1` makes `ingestion` drop its waiting imports;
  - `remove_after` is the same calendar day three years later (28 February for 29 February). 30 days before, the remaining administrators get a mail. Then everything is deleted ([how](../../operations/data-and-backups.md#removing-a-closed-organisation)).
- An organisation where nothing happens is not closed by itself: D-24 deletes nothing while it is used, and "used" is for its people to say.

## Members

- An administrator **invites** by email and role. The link is a row of `user_link` that names organisation and invitation; it is valid for 7 days and once; used, withdrawn or too old it answers `accounts.link_expired`. Sending it again makes a new link with 7 new days, and the old one dies. A second invitation to the same address replaces the first, with its role.
- Whoever opens the link and is signed in with the invited address joins with one click. Without an account they choose name and password on that page, with the [consent](users.md#consent-and-offer); with one, they sign in first. Signed in with another address, the answer is `accounts.invitation_other_email`. Inviting a member answers `accounts.already_member`.
- An administrator changes a member's **role** or **removes** them. Any member may leave. The last administrator can neither leave nor lose the role: `accounts.last_administrator`.
- What a removed person did remains, under their name.
- If they pay for the organisation, it stays covered until an administrator [puts it under another subscription](subscription.md#which-organisations-a-subscription-covers).

## Roles

D-22. The three roles of an organisation, and support while access is open. "Payer" is whoever pays for the subscription and needs no role (D-36).

| Action | Administrator | Journal keeper | Viewer | Support |
| --- | --- | --- | --- | --- |
| See buildings, readings, periods, journals, imports, the record of changes; download any file and journal | yes | yes | yes | yes, except the full download |
| Ask for the [full download](full-download.md#how-it-is-made) | yes | yes | yes | no |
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

The mark of a platform administrator is set in the database by whoever runs the server ([The first platform administrator](../../operations/releasing.md#the-first-platform-administrator)). No request sets it.

## Buildings

- An administrator adds one with an address (1 to 300 characters) and, if they like, a name. The last day of its periods is asked on the same page and belongs to `periods`; supplier and contract data belong to `journals`. The interface sends these as separate requests, and a building without them is complete: the page says what is missing.
- Two buildings of an organisation may not have the same address, archived ones included: `accounts.address_taken`. Whoever wants that one back restores it. Letters' case and repeated spaces don't count.
- Changing the address changes no journal that exists.
- **Archiving** (D-23): the building and its metering points stop counting at once, and it leaves the overview. Its readings and journals can be read. Nothing in it can be changed, a file for its meters waits with `accounts.building_archived`, and an open correction stays open. The event `accounts.building_archived.v1` tells the others.
- **Restoring** claims a unit for the building and for each point that was released with it; if they don't all fit, the answer is `accounts.unit_limit` and nothing is restored. Periods are made up to today. After a long pause the keeper usually records new opening readings, so that the pause is a gap ([Replacing or resetting a meter](../metering/meters.md#replacing-or-resetting-a-meter)).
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
