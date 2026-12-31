# Users

Summary: removing an account, and what happens to personal data.
Read this when: you write `paying-and-leaving`, or store something about a person.

A rule without a source is my own choice. The reason stands beside it. Signing up, the consent and the offer are in [The first day](../../first-day.md#signing-up), passwords and sessions in [Access](../../access.md#signing-in).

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
