# Access

Summary: who may see and do what, letting a colleague in and out, signing in, our support's view and its trace, the record of changes, and a building that changes hands.
Read this when: you build a request or a page and need to know who may use it, or anything about members, passwords, sessions, support or the history.

**Whose job.** The administrator's: a new colleague works within minutes, someone who left is out at once, and "who changed this?" has an answer. And everyone's: getting in on the evening of the 25th.

**Assumed here:** there are organisations, each with an administrator ([The first day](first-day.md)). [What always holds](invariants.md) applies, above all I-01. "Our choice" marks a rule that has no other source.

## Who may do what

D-22. A role holds in one organisation; the same person can have another one elsewhere. No second person has to approve anything. The server decides, on every request; that a page [hides a button](working-pages.md#what-every-page-shows) protects nothing.

| Action | Administrator | Journal keeper | Viewer | Support |
| --- | --- | --- | --- | --- |
| See buildings, readings, periods, files, journals, notes, the record of changes; download each file and journal | yes | yes | yes | yes |
| The full download; [several journals at once](many-buildings.md#printing-handing-over-marking) | yes | yes | yes | no |
| Upload, read again and drop files; type or correct a day, answer a check, choose between two values | yes | yes | no | no |
| Meters and metering points, verification dates, contract data, supplier and form, due day, old journals | yes | yes | no | no |
| Move or split a period, name a cause, enter the supplier's heat, write a note, close | yes | yes | no | no |
| Make a journal, mark it as sent, accepted or returned | yes | yes | no | no |
| Add, change, archive, restore or [hand over](#a-building-that-changes-hands) a building; set its closing day | yes | no | no | no |
| Members and invitations; the organisation's name and time zone; closing it | yes | no | no | no |
| Open and end support's access, see what it looked at; let the platform ask [the register](buildings-and-meters.md#looking-it-up) | yes | no | no | no |
| See the paid number, the date and [who pays](paying-and-leaving.md#who-pays) (D-36) | yes | no | no | no |
| [Ask for the administrator's role](no-administrator.md#members-ask-for-the-role) | has it | yes | without a keeper | no |

- Everybody sees the members' names and roles; only administrators see their email addresses, and whom somebody invited (our choice).
- **Who pays needs no role**, and an administrator may not pay in their place (D-36). [Paying](paying-and-leaving.md#who-pays) says what the payer may do and [what still works after a lapse](paying-and-leaving.md#what-stops-when-nobody-has-paid). Removing a member, opening access for support and [getting a new administrator](no-administrator.md) always work (D-38).
- An action that isn't in the table goes with the one most like it, else to administrators only, and the pull request says so.

**A platform administrator** works for us and keeps device profiles, journal templates, prices and invoices. That opens no organisation. They find a payer only by the exact email, and see name, company and payments, not the organisations, except on [a letter](no-administrator.md#the-company-writes-to-us). The mark is [set on the server](installation.md#settings), never by a request.

## Letting a colleague in and out

1. An administrator **invites** by email and role. The link works once and for 7 days. Sending it or inviting the same address again makes a new link and ends the old one; the newest role counts.
2. **The page behind the link** says which organisation, who invites, which role and for which address. Signed in with that address, one joins with one click. Whoever has an account signs in first; whoever has none types name and password there and ticks the box of the [consent](first-day.md#what-one-agrees-to) (I-17). They accept no offer, because the company has done that (D-53).
3. Someone signed in with another address is told both and can change over. The other account never gets the invitation.
4. **Opening a mailed link uses nothing up**, because mail programs open links by themselves. Only the button does.
5. **A new role and a removal count from the next request**, in every open window. What was typed and not saved is refused; a file taken before is read. Mails about work that still wait for them aren't sent.
6. **What they did stays, under their name.** The question before removing says so; and if they pay the subscription, that somebody has to take it over (D-36).
7. **One administrator always remains.** The last one can neither leave nor lose the role. If the last two remove each other at the same moment, one succeeds and the other is told why not.
   While there is only one, the page advises to name a second (our choice): otherwise a new one takes [14 days or a letter](no-administrator.md).
8. Any member may leave.

## Signing in

With email and password on our own site. **No sign-in by a foreign service is ever added**, no "Sign in with Google": [the law forbids it](../research/accounts-and-law.md#signing-in) and fines it.

The figures meet OWASP's first level; [the research](../research/accounts-and-law.md#the-figures-for-signing-in) says where another standard asks for more.

| | Rule |
| --- | --- |
| Password | 10 to 200 characters of any kind, taken exactly as typed, with pasting allowed. Refused: the 3 000 most common ones of that length, and those that consist of the email, the person's name or the product's name. It never expires. Stored only as Argon2id with 19 MiB, 2 passes and 1 thread, or stronger |
| Forgotten password | a link by mail, once, 1 hour. The new password ends all sessions and earlier links, and a mail says so. Then one signs in with it |
| Changing the password | asks for the old one; ends all other sessions; a mail says so |
| Changing the email | asks for the password. The new address counts once its link was opened, within 24 hours; until then the old one does, and it is told at once |
| Session | ends after 30 days without use, and 90 days after signing in. Our choice: a keeper comes once a month and shouldn't have to sign in each time |
| Letters a stranger can cause | 5 an hour to one address. Further requests are answered as always and send nothing |

**Nobody learns who has an account.** Signing in, signing up, a forgotten password and a new address answer the same, and take the same time, whether the address is known or not.

**Wrong passwords.** After 10 for one address within 15 minutes, further ones are refused until these 15 minutes are over, the right one too, and the page names the time. That alone would let a stranger shut a keeper out on the last evening. So:

- a browser in which this account has signed in before is known by [a cookie of its own](../research/accounts-and-law.md#the-figures-for-signing-in) and has its own ten attempts. Attempts from elsewhere never shut it out. The cookie proves nothing else and survives signing out;
- a new password by mail lets one in at once, and makes that browser a known one;
- the count goes by address, not by caller, also for one without an account. Attempts at the same moment all count, and so do those where somebody signed in is asked for the password.

**Sessions**

- The browser holds a random value of 256 bits in the cookie `__Host-yp_session`, which scripts can't read; the database holds only its hash. The same goes for links sent by mail, whose secret stands after the `#`, so that it is in no log.
- With the session comes and goes [`yp_in`](public-site.md#who-is-signed-in-already), a cookie that proves nothing.
- A request that changes something is refused if another site sent it. The one exception is the bank's message, which proves itself by its signature.
- Everybody sees where they are signed in, by browser, system and last use, and can end each or all others.
- Signing out ends the session on the server and leaves nothing of the organisation in the browser.

**After signing in** one lands on the address one wanted; else on the month of the organisation used last in this browser. A wanted address counts only if it is a page of ours, or a link to us could lead people to another site.

**Platform administrators need a second factor**, a code from an app: one wrong profile changes everybody's figures. Until it is set up, the mark opens nothing. A code works once. Their session ends 24 hours after signing in. A new password by mail doesn't replace the code; a lost one is reset on the server.

## Support looks into an organisation

I-15: without open access a platform administrator sees nothing of an organisation, except its name on [a letter](no-administrator.md#the-company-writes-to-us) and [a file handed over](new-meter.md#a-model-nobody-has-set-up-yet); every use is listed (D-22).

1. **An administrator opens it** for 1 to 7 days, 3 proposed, and writes what it is about. The other administrators are told, and every member sees until when it is open. Opening again sets a new end, at most 7 days from then.
2. It is opened for our support, not a named person; the list says who used it.
3. **Support sees what a viewer sees and changes nothing.** The full download is refused too: it copies everything (our choice).
4. While somebody looks as support, they see this one organisation and none of their own, and a strip says so on every page. Otherwise a request could mix two. In every other session of theirs the access opens nothing.
5. **Each page and each file is listed before it is shown.** If it can't be written down, it isn't shown. The list names the thing in words, "Октябрь 2026, ул. Барбюса, 18", with person and time, and stays as long as the organisation's data.
6. It ends by time, or at once when an administrator ends it: the next request is refused, also in the middle of a visit. Closing the organisation ends it.

Whoever runs the server can reach the database. So no text promises that nobody of us ever can.

## The record of changes

1. **Every change by a person is recorded, together with the change**: both are stored or neither. What the platform does by itself and people have to know is recorded as "платформа".
2. An entry has the moment, the person, the thing, the old and the new value, and the reason if one was asked for. It names a thing as it was called then.
3. Nobody can change or erase an entry, neither an administrator nor we. It stays as long as the organisation's data (D-24).
4. Ten buildings closed in one go are ten entries.

| About | Recorded |
| --- | --- |
| Organisation | created, with the version of the offer; name, time zone, closed; which subscription covers it; a full download; asking the register allowed |
| People | invited, invitation withdrawn, joined, role, removed or left; [role asked for](no-administrator.md#what-is-recorded); support's access opened and ended |
| Building | added, changed, archived, restored, handed over; locked and unlocked by the subscription |
| Meter | added, corrected, replaced, reset, a replacement taken back; a verification entered or found; a metering point renamed, archived, restored |
| Readings | a file uploaded, read again, handed over, dropped; a day typed, taken back, chosen; a check answered |
| Period | closing day, end moved, split, cause, supplier's heat, note, closed and closed anew with its heat; that readings changed after closing |
| Journal | supplier and contract data; made, sent, accepted, returned, a mark taken back; an old journal added or hidden |

**Not recorded:** what members read or download, and when they sign in, because the record is for the journals and not for watching staff (our choice); the address of an invited person, because it is erased later and the record is not; payments, profiles, forms and prices, which keep their own versions.

## A building that changes hands

D-29. Another company takes over a building, and its history goes along.

1. **It moves on the first day of its earliest open period.** Every period before that is closed, for all its metering points. For another day somebody first [splits the period](hard-months.md#which-days-a-period-has) there.
2. An administrator of both organisations moves it at once. Otherwise an administrator of the old one offers it to an email address, and an administrator of the new one accepts. The answer to an offer is the same whether or not the address is known. Before accepting, one sees the address, the meters, the first day and who offers, no readings.
3. An offer ends when it is accepted or withdrawn, or when its first day no longer fits because another period was closed.
4. It is refused, with the reason, if the new organisation has the address or the same number and model already, or no room in its subscription. Then nothing has moved.
5. **From then on the new one has everything**: readings, files, journals, settings and the building's part of the record.
6. **The old one goes on reading and downloading everything as it was at the move**, because it has to keep readings for 3 years, and changes nothing. What arrives later it doesn't see, not even a reading for one of its own days (our choice), except as in point 7.
7. **What was sent keeps the name it was sent under.** If the supplier returns such a journal, or it needs [correcting](month.md#readings-that-arrive-after-sending), the new organisation does it. The corrected journal has the old one's name too, and the old one can read it. A real reading in place of an estimate is only a line in the new one's journal (D-41).
8. Nothing of the building is removed (D-24) while one of the two may still read it.

| The building moves on | Old organisation | New organisation |
| --- | --- | --- |
| 24 October 2026 | reads October with 48.00 Gcal | opens November at 194.22 and has the line of +0.09 for October (D-41) |
| 11 October 2026, after a split | hands in 6 to 10 October, 14.51 Gcal | hands in 11 to 23 October, 33.49 Gcal |

**Built last, and after an ADR:** [ADR-0007](../adr/0007-users-and-organisations.md#consequences) only names a way to give rows another organisation, which would take them from the old one.

## Must never happen

- An answer, a count or its delay tells that an address has an account, or that another organisation exists.
- Somebody of us acts under the name of a member.

## The pages

Where a picture differs, this text counts. Handing over a building has none before its ADR.

| Page | Pictures |
| --- | --- |
| Signing in | [sign in](../design/screens/account/sign-in.png), [forgotten](../design/screens/account/forgot.png), [new password](../design/screens/account/new-password.png), [too many attempts](../design/screens/account/sign-in-locked.png), [invitation](../design/screens/account/invitation.png), [for another address](../design/screens/account/invitation-other.png), second factor: [setup](../design/screens/account/code-setup.png), [code](../design/screens/account/sign-in-code.png) |
| Account | [account](../design/screens/account/account.png) |
| Members | [members](../design/screens/organisation/org-members.png), [only one administrator](../design/screens/organisation/org-members-one.png), [inviting](../design/screens/organisation/invite-dialog.png), [removing](../design/screens/organisation/remove-member.png), [removing who pays](../design/screens/organisation/remove-payer.png) |
| Support | [open](../design/screens/organisation/org-support.png), [opening](../design/screens/organisation/open-support.png), [what support sees](../design/screens/frame/support-view.png), [our list](../design/screens/platform/accesses.png) |
| History, by building and person | [history](../design/screens/organisation/org-history.png) |

## Good when

| What a person can tell us | Until then, a session checks |
| --- | --- |
| A colleague uploads a file within five minutes of opening the invitation | a journey from the letter to the first file, with a new address and with a known one |
| Asked "who still has access?", the administrator answers from one page | remove a keeper who has a half-typed day open: saving it is refused, and nothing of the organisation comes back |
| A keeper gets in on the last evening, although somebody tries their address | ten wrong passwords from a new browser, then the right one from the known browser, from a new one, and after a new password |
| An administrator says what our support looked at | open a period and a file as support, end the access in between, compare the list; and look from a second session of the same person |
| "Who changed the 21st?" is answered within a minute | for each row of the table above one change, its entry, and the same change with the entry made to fail |
| The old and the new company each know what is theirs | both rows of the example; then a new reading for November, which the old one must not see |

The table [Who may do what](#who-may-do-what) is tried for every request with each role, and by somebody who has the role only elsewhere: the [isolation suite](development/testing.md#the-isolation-suite) comes first of all.

## Not here

| What | Where it comes |
| --- | --- |
| Signing up, the consent and the offer, creating an organisation, adding buildings | [The first day](first-day.md) |
| Closing an organisation, removing an account, how long we keep what about people | [Leaving](leaving.md) |
| Scanning uploads for viruses | [The installation](installation.md#viruses) |
| Being told when somebody tries many foreign ids, handling a leak | [Operations](operations.md#what-makes-the-phone-ring) |

## Not known

- Whether the supplier's inspector may have a login (Q-12). Until then none of their own; invited as a viewer they would see every building.
- Whether the new company may see the names of the old one's people in a building's history. D-29 gives it the whole history; a lawyer should see it (Q-42).
