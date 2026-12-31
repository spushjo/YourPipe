# Users

Summary: signing up, the consent and the offer, removing an account, and what happens to personal data.
Read this when: you touch signing up or a legal text, or store something about a person.

A rule without a source is my own choice. The reason stands beside it. Passwords, links, sessions and invitations are in [Access](../../access.md#signing-in), which counts where the two differ.

## Signing up, email and password

- **Signing up** (D-26) asks for name, email and [consent](#consent-and-offer). The answer is always "we sent you a letter", so nobody learns who has an account. A new address gets a link, valid for 24 hours, that opens a page to choose a password; only then does the account exist, and the person is signed in. A known address gets a letter saying that an account exists, with a link to set a new password. So there are no unconfirmed accounts, and nobody can put their own password on somebody else's address.
- A later sign-up for the same address makes the earlier link invalid. Any link that somebody opened from the mailbox proves the address; no second proof is asked.
- **Email** has at most 254 characters. **Name** has 1 to 100 characters and is what the record of changes shows.
- Whoever has no organisation lands on the [first steps](../../interface/month.md#the-first-steps) after signing in, a platform administrator on the device profiles.

## Consent and offer

Law 152-FZ asks for a consent to the processing of personal data that stands apart from every other text (since 1 September 2025, article 9); a sale over the internet needs a public offer. What the texts say is for the owner's lawyer; what the platform does with them is my own choice:

- **When.** Whoever gives us their name and email for the first time ticks a box of its own, which is empty at first: on the page for signing up, and on the page of an invitation if the address has no account. If the button is pressed without it, nothing is sent: [one sentence](../../interface/texts.md#consent-and-offer) below the box says why, and the box gets the keyboard. An inactive button wouldn't say what is missing. The server answers `platform.invalid` with the field `consent_version`. The box links to the text of the [consent](../../public-site/pages.md#pages) and, in a sentence of its own, to the policy.
- **What is stored:** which text, its version and the moment, in `accepted_document`. A [version](#versions-of-the-legal-texts) is a date; the interface sends the one it showed. Until the account exists it waits in `user_link` and disappears with it.
- **The offer** is accepted by paying: beside the button stands "Оплачивая, вы принимаете оферту" with the link. The payment keeps the version (`offer_version`), and `accepted_document` gets a row the first time. A renewal by the timer keeps the version of the payment before it.
- **A new version** of a text asks nobody by itself. The offer that counts is the one of the last payment. If the lawyer says that everybody has to consent anew, that is a feature.
- **Withdrawing the consent** is removing the account, or a letter to us; the policy says so.

## Versions of the legal texts

- Each text is a file `frontend/src/site/legal/<consent, offer or policy>/<date>.md`, and its version is that date. `make gen` writes the list of them, with the mark `draft`, into the module `accounts`. So the pages and the program always know the same versions.
- **The latest date holds,** from the release that brings it. `make verify` refuses a date after today: a text that is to hold later is merged on its day.
- `GET /accounts/site` names the versions of consent and offer that hold. The interface takes them from there when it draws a box or the button to pay.
- The server accepts only these. If a text changed while the page was open, the answer is `accounts.text_changed`: the interface asks for `site` again past its cache, empties the box, and the person agrees to the new text or doesn't.

## Before the site is open

The public pages have to be up before anybody may be let in: the bank looks at them, and the lawyer's texts may still be drafts. So the setting `SIGN_UP` is either `open` or the addresses that may sign up already, ours and the bank's. For any other address signing up answers `accounts.not_open`, and the page says so above the form. Invitations and signing in work as always. In production the program doesn't start with `SIGN_UP=open` while one of the three texts that hold is a draft. This is for the time before the launch only; afterwards anyone may sign up (D-26).

## Removing an account

A person removes their own account with their password. It is refused with `accounts.last_administrator` while they are the only administrator of an active organisation: they name another one or close it first. Then:

- the email, password, sessions and links are erased, memberships end, a stored card is deleted at the provider and here, and renewal stops. What was paid goes on covering its organisations until the paid date, and then the usual 14 days run for them;
- the name stays, but only in the records of organisations they belonged to, so that a number typed by hand still leads to a person (principle 4 of the [product](../../README.md#the-promise)). It goes with the data of the last such organisation; if there was none, it goes at once. The organisation answers for its journals, and we keep them on its behalf. **To be checked by the lawyer of D-24.**

The email can be used for a new account afterwards. It is a new user, without the old memberships. A trial is given once per user (D-26), so a person can get a second one this way. That is accepted: the platform keeps no list of erased addresses.

## Personal data

| What | Where | Until |
| --- | --- | --- |
| Name, email, password hash of users | `user_account` | the person removes the account; the name as [above](#removing-an-account) |
| Address of an invited person | `invitation` | 30 days after it was accepted, withdrawn or expired |
| Address and content of mails | `mail` | 30 days after sending or the last attempt |
| Session: times, browser and system | `session` | 90 days after the end |
| What a person agreed to, and when | `accepted_document`, `user_link` | 3 years after the account was removed, to prove the consent; to be checked by the lawyer |
| Failed sign-ins: a keyed hash of the address | `sign_in_failure` | one day |
| Messages | `notification`, `payer_notification` | 90 days after they are gone |
| The responsible person and telephone of a building, printed on the form | `supplier_requisite`, `journal` | with the organisation's data |
| Card | only the provider's token and the last four digits | the payer removes it or their account |

Who signs a journal signs on paper; the platform does not store who. No IP address is stored in the database. What the server's own log keeps is in [What is logged](../../operations/monitoring.md#what-is-logged).
