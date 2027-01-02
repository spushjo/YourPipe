# Getting a new administrator

Summary: how a company gets a new administrator when the ones it has don't answer: its members ask for the role, or its head writes to us.
Read this when: you build the page of the members, an invitation, or anything a platform administrator can do to an organisation.
Status: waiting for Q-42

## Purpose

**The problem.** Without an administrator nobody can let in a colleague, take over the subscription or hand over a building. But whoever gives the role to the wrong person gives away the company's data.

**Whose job.** The keeper's: the only administrator has left the company, and somebody has to let in a colleague or pay. Or the head of a company, whose only user left and took the password along.

It belongs to [Access](access.md), whose rules hold here too.

## Members ask for the role

D-58. In the trial, in a paid term and after a lapse (D-38), but not in a closed organisation (D-24).

- `ADMIN-01` **A keeper asks on the page of the members.** A viewer may ask only while there is no keeper. One request at a time: whoever comes second sees whose is running.
- `ADMIN-02` **All members must be told** who asks and on which day the role is given.
- `ADMIN-03` **Each administrator must get a mail on days 1, 7 and 13**, the day of asking being day 1, in the organisation's time zone. It says who asks, on which day they get the role, and that doing nothing means yes. It can't be switched off.
- `ADMIN-04` **One administrator's refusal must end it.** The mail leads to a page with one button, which needs no signing in: whoever reads this mailbox could set a new password anyway (our choice). Opening the link [refuses nothing](access.md#members-and-invitations). Only a refusal counts as one, not that an administrator was seen on the site; there the open request is shown to them until it ends.
- `ADMIN-05` **Without a refusal the role must be given when day 15 begins.** The other administrators keep theirs until somebody removes them, and the new one is reminded of that.
- `ADMIN-06` It must also end when the one who asked withdraws it, leaves, is removed or gets the role from an administrator, and when the organisation is closed.
- `ADMIN-07` Whoever was refused may ask again. Then all 14 days and all three mails begin anew (our choice): an administrator who was there in spring can be gone in autumn.

`ADMIN-08` **Silence counts only if we have asked.** If our own sending is down and one of the three mails goes out late, the role is given no sooner than two days after the last of them, as on the 13th and 15th. A mailbox that no longer exists stops nothing, for that is the case this is made for (our choice).

| The only administrator is on holiday from 1 to 14 October 2026 | |
| --- | --- |
| 1 October | a keeper asks; first mail |
| 7 and 13 October | second and third mail |
| until the end of 14 October | a refusal ends it |
| 15 October, 0:00 | the keeper is administrator too |

Meanwhile keepers close and send as always. The subscription stays with whoever pays it, until the new administrator [takes the organisation over](subscription.md#who-covers-an-organisation) (D-36).

## The company writes to us

D-59. Only if the administrator was the only member; otherwise the members ask themselves. After a lapse too, but not for a closed organisation (D-24).

- `ADMIN-09` **The letter** names the organisation, the INN and an email address, and is signed by whoever the state register (ЕГРЮЛ, ЕГРИП) names as the head of the company with this INN. A person of ours must compare it with the register.
- `ADMIN-10` **The INN must be that of the last payment that covered this organisation** (D-52). "The last" is our choice: a company that paid for it years ago has no claim to it.
- `ADMIN-11` **A platform administrator finds the organisation by the exact INN** and may see its name and whether it has one member, nothing else. If the INN paid for several, each stands there so, and the one named in the letter counts (our choice). The platform writes to the old administrator, so that nobody of us needs their address.
- `ADMIN-12` **Then 3 working days,** in Moscow time. Working days are those of the official calendar for that year (производственный календарь), with the days the government moves; a copy is kept with the program. While the copy for a year is missing, nobody can be invited in that year, and the page says why (our choice). An objection takes one click, as above, and ends it. Once the company has settled the matter, it writes anew and the days begin again.
- `ADMIN-13` **On the third working day** after that mail a platform administrator may invite the address in the letter as administrator, if there is still only one member. From here it is an [invitation](access.md#members-and-invitations) like any other, and works after a lapse too. The old administrator keeps the role until the new one removes them.

Example: letter and mail on Thursday, 22 October 2026, the invitation on Tuesday, the 27th.

`ADMIN-14` **Whoever never paid starts a new organisation**, because there is no INN to compare a letter with.

`ADMIN-15` **A letter that doesn't fit must get the same answer whatever is wrong with it.** Otherwise a stranger could learn which companies are our customers.

## What is recorded

In the organisation's [record of changes](access.md#the-record-of-changes): who asked and when; who refused, objected or withdrew; that the role was given because nobody refused, as "платформа"; and for a letter its date, the INN, and who of us checked it and who invited. The letter itself isn't stored on the platform (our choice).

## Must never happen

- `ADMIN-16` Somebody becomes administrator after a refusal, also one of the same moment: one of the two holds, and all are told which.
- `ADMIN-17` Somebody of us gets in this way (D-22). The address of a platform administrator is refused, and no invitation is possible without the mail and the days before it.

## Pages

Where a picture differs, this text counts.

| Page | What is on it | Pictures |
| --- | --- | --- |
| Members | asking, the running request with its day, withdrawing and refusing | [asking](../../design/screens/organisation/role-ask.png), running: [who asked](../../design/screens/organisation/role-running.png), [an administrator](../../design/screens/organisation/role-running-admin.png) |
| Behind the link in the mail | who asks, for which organisation, what happens without an answer, one button | [asked](../../design/screens/account/role-refuse.png), [refused](../../design/screens/account/role-refused.png) |
| Forgotten password | what to do if the mailbox is gone too: a colleague asks for the role, or the head writes to us, with what the letter needs | [the two ways](../../design/screens/account/forgot-no-mail.png) |
| Ours, for a letter | the INN, the organisation, the day from which one can invite | [new](../../design/screens/platform/company-letter-new.png), [doesn't fit](../../design/screens/platform/company-letter-no.png), [three days](../../design/screens/platform/company-letter.png) |

## Good when

| What a person can tell us | Until then, a session checks |
| --- | --- |
| A keeper whose administrator has left gets the role without writing to us | the table above with a moved clock; once more after a lapse, and once with our sending down from the 13th to the 16th: the role on the 18th |
| An administrator on holiday stops it from the phone | refuse from a mail without signing in; open the link and press nothing: the request runs on |
| Nobody is surprised | every member sees the request, its day and its end |
| The head of a company gets in within a week | the example; the 26th is refused; so are a second member, an objection, the INN of an earlier payer, and an address of ours |

## Open questions

Whether a scan of the signed letter is enough, and what the offer has to say so that we may do this (Q-42).
