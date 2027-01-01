# Signing in

Summary: passwords, links by mail, sessions, wrong passwords, where one lands, and the second factor for platform administrators.
Read this when: you build anything about passwords, sessions, cookies or links sent by mail.
Status: settled

## Purpose

**The problem.** A keeper comes once a month, often on the last evening, and has to get in then, also while a stranger is trying passwords for their address.

**Whose job.** Everybody's: getting in on the evening of the 25th. It is done when whoever has the right password gets in, and a stranger learns nothing, not even who has an account.

## Out of scope

| What | Where it comes |
| --- | --- |
| Signing up and the consent | [The first day](first-day.md#signing-up) |
| Inviting and removing people | [Access](access.md#members-and-invitations) |
| Removing an account | [Leaving](leaving.md#removing-an-account) |

## Signing in

With email and password on our own site. **No sign-in by a foreign service may ever be added**, no "Sign in with Google": [the law forbids it](../../research/accounts-and-law.md#signing-in) and fines it.

The figures meet OWASP's first level; [the research](../../research/accounts-and-law.md#the-figures-for-signing-in) says where another standard asks for more.

| | Rule |
| --- | --- |
| Password | 10 to 200 characters of any kind, taken exactly as typed, with pasting allowed. Refused: the 3 000 most common ones of that length, and those that consist of the email, the person's name or the product's name. It never expires. Stored only as Argon2id with 19 MiB, 2 passes and 1 thread, or stronger |
| Forgotten password | a link by mail, once, 1 hour. The new password ends all sessions and earlier links, and a mail says so. Then one signs in with it |
| Changing the password | asks for the old one; ends all other sessions; a mail says so |
| Changing the email | asks for the password. The new address counts once its link was opened, within 24 hours; until then the old one does, and it is told at once |
| Session | ends after 30 days without use, and 90 days after signing in. Our choice: a keeper comes once a month and shouldn't have to sign in each time |
| Letters a stranger can cause | 5 an hour to one address. Further requests are answered as always and send nothing |

## Nobody learns who has an account

`SIGN-01` **Nobody may learn who has an account.** Signing in, signing up, a forgotten password and a new address must answer the same, and take the same time, whether the address is known or not.

## Wrong passwords

After 10 for one address within 15 minutes, further ones are refused until these 15 minutes are over, the right one too, and the page names the time. That alone would let a stranger shut a keeper out on the last evening. So:

- a browser in which this account has signed in before is known by [a cookie of its own](../../research/accounts-and-law.md#the-figures-for-signing-in) and has its own ten attempts. Attempts from elsewhere never shut it out. The cookie proves nothing else and survives signing out;
- a new password by mail lets one in at once, and makes that browser a known one;
- the count goes by address, not by caller, also for one without an account. Attempts at the same moment all count, and so do those where somebody signed in is asked for the password.

## Sessions

- `SIGN-02` The browser holds a random value of 256 bits in the cookie `__Host-yp_session`, which scripts can't read; the database holds only its hash. The same goes for links sent by mail, whose secret stands after the `#`, so that it is in no log.
- `SIGN-03` With the session must come and go [`yp_in`](../pages/public-site.md#who-is-signed-in-already), a cookie that proves nothing.
- `SIGN-04` A request that changes something must be refused if another site sent it. The one exception is the bank's message, which proves itself by its signature.
- `SIGN-05` Everybody must see where they are signed in, by browser, system and last use, and can end each or all others.
- `SIGN-06` Signing out must end the session on the server and leave nothing of the organisation in the browser.

## After signing in

One lands on the address one wanted; else on the month of the organisation used last in this browser. A wanted address counts only if it is a page of ours, or a link to us could lead people to another site.

## Second factor

`SIGN-07` **Platform administrators must have a second factor**, a code from an app: one wrong profile changes everybody's figures. Until it is set up, the mark opens nothing. A code works once, and wrong ones are counted and refused like [wrong passwords](#wrong-passwords) (our choice): six digits are soon guessed. Their session ends 24 hours after signing in. A new password by mail doesn't replace the code; a lost one is reset on the server.

## Must never happen

- `SIGN-08` An answer or its delay tells that an address has an account.

## Pages

Where a picture differs, this text counts.

| Page | Pictures |
| --- | --- |
| Signing in | [sign in](../../design/screens/account/sign-in.png), [forgotten](../../design/screens/account/forgot.png), [new password](../../design/screens/account/new-password.png), [too many attempts](../../design/screens/account/sign-in-locked.png), [invitation](../../design/screens/account/invitation.png), [for another address](../../design/screens/account/invitation-other.png), second factor: [setup](../../design/screens/account/code-setup.png), [code](../../design/screens/account/sign-in-code.png) |
| Account | [account](../../design/screens/account/account.png) |

## Good when

| What a person can tell us | Until then, a session checks |
| --- | --- |
| A keeper gets in on the last evening, although somebody tries their address | ten wrong passwords from a new browser, then the right one from the known browser, from a new one, and after a new password |
