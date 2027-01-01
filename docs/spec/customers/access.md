# Access

Summary: who may see and do what, members and invitations, our support's view and its trace, the record of changes, and handing over a building.
Read this when: you build a request or a page and need to know who may use it, or anything about members, support or the history.
Status: waiting for Q-12, Q-42

## Purpose

**The problem.** Several people work on the same journals, some leave the company, and buildings change hands. If nobody can say who changed a number, nobody can answer for it.

**Whose job.** The administrator's: a new colleague works within minutes, someone who left is out at once, and "who changed this?" has an answer.

**Assumed here:** there are organisations, each with an administrator ([The first day](first-day.md)). [What always holds](../invariants.md) applies, above all I-01.

## Out of scope

| What | Where it comes |
| --- | --- |
| Signing up, the consent and the offer, creating an organisation, adding buildings | [The first day](first-day.md) |
| Closing an organisation, removing an account, how long we keep what about people | [Leaving](leaving.md) |
| Scanning uploads for viruses | [The installation](../operations/installation.md#viruses) |
| Being told when somebody tries many foreign ids, handling a leak | [Running the platform](../operations/running.md#alarms) |
| Passwords, links, sessions, the second factor | [Signing in](signing-in.md#signing-in) |

## Who may do what

D-22. A role holds in one organisation; the same person can have another one elsewhere. No second person has to approve anything. The server must decide, on every request; that a page [hides a button](../pages/working-pages.md#what-every-page-shows) protects nothing.

| Action | Administrator | Journal keeper | Viewer | Support |
| --- | --- | --- | --- | --- |
| See buildings, readings, periods, files, journals, notes, the record of changes; download each file and journal | yes | yes | yes | yes |
| The full download; [several journals at once](../journal/many-buildings.md#printing-handing-over-marking) | yes | yes | yes | no |
| Upload, read again and drop files; type or correct a day, answer a check, choose between two values | yes | yes | no | no |
| Meters and metering points, verification dates, contract data, supplier and form, due day, old journals | yes | yes | no | no |
| Move or split a period, name a cause, enter the supplier's heat, write a note, close | yes | yes | no | no |
| Make a journal, mark it as sent, accepted or returned | yes | yes | no | no |
| Add, change, archive, restore or [hand over](#handing-over-a-building) a building; set its closing day | yes | no | no | no |
| Members and invitations; the organisation's name and time zone; closing it | yes | no | no | no |
| Open and end support's access, see what it looked at; let the platform ask [the register](buildings-and-meters.md#looking-it-up) | yes | no | no | no |
| See the paid number, the date and [who pays](paying.md#who-pays) (D-36) | yes | no | no | no |
| [Ask for the administrator's role](new-administrator.md#members-ask-for-the-role) | has it | yes | without a keeper | no |

- `ACC-01` Everybody may see the members' names and roles; only administrators may see their email addresses, and whom somebody invited (our choice).
- `ACC-02` **Who pays needs no role**, and an administrator must not pay in their place (D-36). [Paying](paying.md#who-pays) says what the payer may do and [what still works after a lapse](subscription.md#what-stops-when-nobody-has-paid). Removing a member, opening access for support and [getting a new administrator](new-administrator.md) must always work (D-38).
- `ACC-03` An action that isn't in the table goes with the one most like it, else to administrators only, and the pull request says so.

`ACC-04` **A platform administrator** works for us and keeps device profiles, journal templates, prices and invoices. That opens no organisation. They find a payer only by the exact email, and see name, company and payments, not the organisations, except on [a letter](new-administrator.md#the-company-writes-to-us). The mark is [set on the server](../operations/installation.md#settings), never by a request.

## Members and invitations

- `ACC-05` An administrator **invites** by email and role. The link must work once and for 7 days. Sending it or inviting the same address again makes a new link and ends the old one; the newest role counts.
- `ACC-06` **The page behind the link** says which organisation, who invites, which role and for which address. Signed in with that address, one joins with one click. Whoever has an account signs in first; whoever has none types name and password there and ticks the box of the [consent](first-day.md#consent-and-offer) (I-17). They accept no offer, because the company has done that (D-53).
- `ACC-07` Someone signed in with another address is told both and can change over. The other account never gets the invitation.
- `ACC-08` **Opening a mailed link must use nothing up**, because mail programs open links by themselves. Only the button does.
- `ACC-09` **A new role and a removal must count from the next request**, in every open window. What was typed and not saved is refused; a file taken before is read. Mails about work that still wait for them aren't sent.
- `ACC-10` **What they did must stay, under their name.** The question before removing says so; and if they pay the subscription, that somebody has to take it over (D-36).
- `ACC-11` **One administrator must always remain.** The last one can neither leave nor lose the role. If the last two remove each other at the same moment, one succeeds and the other is told why not.
  While there is only one, the page advises to name a second (our choice): otherwise a new one takes [14 days or a letter](new-administrator.md).
- `ACC-12` Any member may leave.

## Support access

I-15: without open access a platform administrator sees nothing of an organisation, except its name on [a letter](new-administrator.md#the-company-writes-to-us) and [a file handed over](../meters/models-and-forms.md#an-unknown-meter-model); every use is listed (D-22).

- `ACC-13` **An administrator opens it** for 1 to 7 days, 3 proposed, and writes what it is about. The other administrators are told, and every member sees until when it is open. Opening again sets a new end, at most 7 days from then.
- `ACC-14` It is opened for our support, not a named person; the list must say who used it.
- `ACC-15` **Support may see what a viewer sees and must change nothing.** The full download is refused too: it copies everything (our choice).
- `ACC-16` While somebody looks as support, they must see this one organisation and none of their own, and a strip says so on every page. Otherwise a request could mix two. In every other session of theirs the access opens nothing.
- `ACC-17` **Each page and each file must be listed before it is shown.** If it can't be written down, it isn't shown. The list names the thing in words, "Октябрь 2026, ул. Барбюса, 18", with person and time, and stays as long as the organisation's data.
- `ACC-18` It ends by time, or at once when an administrator ends it: the next request is refused, also in the middle of a visit. Closing the organisation ends it.

Whoever runs the server can reach the database. So no text promises that nobody of us ever can.

## The record of changes

- `ACC-19` **Every change by a person must be recorded, together with the change**: both are stored or neither. What the platform does by itself and people have to know is recorded as "платформа".
- `ACC-20` An entry must have the moment, the person, the thing, the old and the new value, and the reason if one was asked for. It names a thing as it was called then.
- `ACC-21` Nobody may change or erase an entry, neither an administrator nor we. It stays as long as the organisation's data (D-24).
- `ACC-22` Ten buildings closed in one go must be ten entries.

| About | Recorded |
| --- | --- |
| Organisation | created, with the version of the offer; name, time zone, closed; which subscription covers it; a full download; asking the register allowed |
| People | invited, invitation withdrawn, joined, role, removed or left; [role asked for](new-administrator.md#what-is-recorded); support's access opened and ended |
| Building | added, changed, archived, restored, handed over; locked and unlocked by the subscription |
| Meter | added, corrected, replaced, reset, a replacement taken back; a verification entered or found; a metering point renamed, archived, restored |
| Readings | a file uploaded, read again, handed over, dropped; a day typed, taken back, chosen; a check answered |
| Period | closing day, end moved, split, cause, supplier's heat, note, closed and closed anew with its heat; that readings changed after closing |
| Journal | supplier and contract data; made, sent, accepted, returned, a mark taken back; an old journal added or hidden |

**Not recorded:** what members read or download, and when they sign in, because the record is for the journals and not for watching staff (our choice); the address of an invited person, because it is erased later and the record is not; payments, profiles, forms and prices, which keep their own versions.

## Handing over a building

D-29. Another company takes over a building, and its history goes along.

- `ACC-23` **It must move on the first day of its earliest open period.** Every period before that is closed, for all its metering points. For another day somebody first [splits the period](../journal/period-days.md#the-days-a-period-has) there.
- `ACC-24` An administrator of both organisations moves it at once. Otherwise an administrator of the old one offers it to an email address, and an administrator of the new one accepts. The answer to an offer is the same whether or not the address is known. Before accepting, one sees the address, the meters, the first day and who offers, no readings.
- `ACC-25` An offer ends when it is accepted or withdrawn, or when its first day no longer fits because another period was closed.
- `ACC-26` It must be refused, with the reason, if the new organisation has the address or the same number and model already, or no room in its subscription. Then nothing has moved.
- `ACC-27` **From then on the new one must have everything**: readings, files, journals, settings and the building's part of the record.
- `ACC-28` **The old one must go on reading and downloading everything as it was at the move**, because it has to keep readings for 3 years, and changes nothing. What arrives later it doesn't see, not even a reading for one of its own days (our choice), except the corrected journal of the next rule.
- `ACC-29` **What was sent must keep the name it was sent under.** If the supplier returns such a journal, or it needs [correcting](../journal/corrections.md#readings-that-arrive-after-sending), the new organisation does it. The corrected journal has the old one's name too, and the old one can read it. A real reading in place of an estimate is only a line in the new one's journal (D-41).
- `ACC-30` Nothing of the building may be removed (D-24) while one of the two may still read it.

| The building moves on | Old organisation | New organisation |
| --- | --- | --- |
| 24 October 2026 | reads October with 48.00 Gcal | opens November at 194.22 and has the line of +0.09 for October (D-41) |
| 11 October 2026, after a split | hands in 6 to 10 October, 14.51 Gcal | hands in 11 to 23 October, 33.49 Gcal |

**Built last, and after an ADR:** [ADR-0007](../../adr/0007-users-and-organisations.md#consequences) only names a way to give rows another organisation, which would take them from the old one.

## Must never happen

- `ACC-31` An answer, a count or its delay tells that another organisation exists.
- `ACC-32` Somebody of us acts under the name of a member.

## Pages

Where a picture differs, this text counts. Handing over a building has none before its ADR.

| Page | Pictures |
| --- | --- |
| Members | [members](../../design/screens/organisation/org-members.png), [only one administrator](../../design/screens/organisation/org-members-one.png), [inviting](../../design/screens/organisation/invite-dialog.png), [removing](../../design/screens/organisation/remove-member.png), [removing who pays](../../design/screens/organisation/remove-payer.png) |
| Support | [open](../../design/screens/organisation/org-support.png), [opening](../../design/screens/organisation/open-support.png), [what support sees](../../design/screens/frame/support-view.png), [our list](../../design/screens/platform/accesses.png) |
| History, by building and person | [history](../../design/screens/organisation/org-history.png) |

## Good when

| What a person can tell us | Until then, a session checks |
| --- | --- |
| A colleague uploads a file within five minutes of opening the invitation | a journey from the letter to the first file, with a new address and with a known one |
| Asked "who still has access?", the administrator answers from one page | remove a keeper who has a half-typed day open: saving it is refused, and nothing of the organisation comes back |
| An administrator says what our support looked at | open a period and a file as support, end the access in between, compare the list; and look from a second session of the same person |
| "Who changed the 21st?" is answered within a minute | for each row of the table above one change, its entry, and the same change with the entry made to fail |
| The old and the new company each know what is theirs | both rows of the example; then a new reading for November, which the old one must not see |

The table [Who may do what](#who-may-do-what) is tried for every request with each role, and by somebody who has the role only elsewhere: the [isolation suite](../development/testing.md#the-isolation-suite) comes first of all.

## Open questions

- Whether the supplier's inspector may have a login (Q-12). Until then none of their own; invited as a viewer they would see every building.
- Whether the new company may see the names of the old one's people in a building's history. D-29 gives it the whole history; a lawyer should see it (Q-42).
