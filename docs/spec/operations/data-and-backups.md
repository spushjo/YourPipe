# Data, backups and mail

Summary: where data lies and for how long, how a closed organisation is removed, backups and their rehearsal, and how mail is sent.
Read this when: you store something new, change backups or mail, or something has to be restored.

A rule without a source is my own choice.

## Where data lives

D-24: server, database, files and backups are in Russia, and so are the mail service and whoever runs the machines. Files are in the database, so there is one thing to protect.

| Data | Until |
| --- | --- |
| Everything of an organisation: readings, files, statements, journals, records | 3 years after it was closed |
| Users, mails, sessions, invitations | as in [What we keep about people](../leaving.md#what-we-keep-about-people) |
| Payments, subscriptions, prices | the end of the [fifth year after the year of payment](../leaving.md#what-we-keep-about-people); to be confirmed by an accountant (Q-43) |
| Backups | 30 days |
| Logs of the program, of Caddy | 30 days, 14 days |
| Done events | 14 days; `platform/event` deletes them |

What the owner has to settle before launch is in the [list](releasing.md#before-the-first-customer).

## Removing a closed organisation

Built before 2030 (D-56). Nothing removes an organisation by itself (D-24): the platform lists those whose day `remove_after` has come, a person of ours confirms each by name, and only then `server -remove-closed` works, with the database owner's rights, because the program itself may not delete such rows. It deletes, module by module, every row with its `organisation_id`, then the organisation. The tables are found by their column, so a new table is not forgotten; a test compares the list with the tables in the database. If it is interrupted, it is started again and goes on. Then the names of removed users whom no organisation has in its records any more are erased. It leaves the [proof of erasure](../leaving.md#what-we-keep-about-people). Backups forget the data 30 days later.

## Backups

- **pgBackRest** makes a full copy every Sunday, a differential one every other night at 3:00 Moscow time, and sends the write-ahead log at least every 5 minutes. The copies are encrypted and go to storage of another company in another city, in Russia. After each copy that succeeded the script notes it with `server -backed-up` in the table `operation`. When the log last went out is known to PostgreSQL itself (`pg_stat_archiver`). If either is too old or missing, `server -check` [says so](monitoring.md#what-wakes-a-person-up). Its version is pinned by the feature that builds it.
- Promise to ourselves: at most 5 minutes of work are lost, and the platform is back within 4 hours after the machine is gone.
- **Rehearsal, on the first Monday of each month:** `deploy/rehearse.sh` works on the rehearsal server:
  1. it restores last night's backup, with the log up to the last piece;
  2. it starts the current version with `-quiet`: no timers, no consumers, no mail, no payment provider. So the copy writes to nobody and charges no card;
  3. `server -check -deep` finds that nothing is missing at the end: production notes the time of every check, each 5 minutes, and the last one in the copy is at most 15 minutes older than the start of the rehearsal. It recomputes the sums of 100 random statements (I-04), and compares the hashes of 100 random files;
  4. the script makes a user in the copy (`server -rehearsal-user`, which works only with `-quiet`), signs in as them, and opens a page;
  5. it deletes the data, writes how long it took, and tells production with `server -rehearsed <day>`, over SSH with a key that may run only this. It is kept in the table `operation`. If that is older than 35 days, `server -check` says so.
- A backup nobody has restored doesn't count as one: the first customer is not let in before the first rehearsal has passed.

## Mail

Sent by SMTP with TLS through a Russian mail service, from an address of our own domain with SPF, DKIM and DMARC. Each mail is plain text with one link at most and never carries a reading, a file or a password.

While mail can't be sent, everything goes on except what needs a link: signing up, a forgotten password, a new address and accepting an invitation. Messages on the page appear anyway. Mails wait and are tried again after 1, 5, 15 and 60 minutes, then every 6 hours for 3 days, and are then `failed`. The [mail about work](../told-unasked.md#messages-and-the-mail-of-the-morning) isn't sent after its day.
