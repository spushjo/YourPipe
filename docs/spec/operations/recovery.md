# Backups and recovery

Summary: backups, the rescue kit, the monthly rehearsal, moving to the spare server, and what to do when data has leaked.
Read this when: you build or change a backup, prepare a rehearsal, or the server or somebody's data is lost.
Status: waiting for Q-42

## Purpose

**The problem.** A backup nobody has restored may be worthless, and its key may lie on the very server that is gone. After a leak the law gives 24 hours.

**Whose job.** One of two people who can open the rescue kit, perhaps at night and without the one who built this. It is done when the platform is back within 4 hours with everything but the last 5 minutes.

**One rule runs through all of it: what has never been tried doesn't count.**

## Out of scope

| What | Where it comes |
| --- | --- |
| What rings and when, releases, the daily check | [Running the platform](running.md) |
| What is erased about people, and its proof | [Leaving](../customers/leaving.md#what-we-keep-about-people) |

## Backups

- `REC-01` **A copy every day, and the database's log at least every 5 minutes**, encrypted, to a company other than the server's, in another city, in Russia (D-24). Files are in the database too.
- pgBackRest, 2.60.2 or later: [older ones could make weak keys](../../research/running-it.md#pgbackrest-is-still-the-right-tool). The database calls it, so the image of the database is one of our own.
- `REC-02` **No copy may be older than 30 days.** [The law wants erased data gone by then](../../research/accounts-and-law.md#deleting-has-to-be-proven). A full copy goes only when a newer full one has reached the limit, so with one a week the limit is 23 days, not 30: 23 + 7. If the lawyer allows more (Q-42), we take 60, because [a fault of October is often noticed at the end of November](../../research/running-it.md#how-far-back-a-backup-reaches).
- `REC-03` **Whoever takes over the server must not be able to delete the copies:** the storage keeps each for 14 days against anybody's order.
- `REC-04` **If copies can't be sent, the site must go on.** The log piles up on the disk, about 4.5 GB a day. At 20 GB it is dropped, and a new full copy is due at once. Without this limit the disk fills and [the database stops](../../research/running-it.md#pgbackrest-is-still-the-right-tool).

### The rescue kit

What one needs to restore everything without the first server (D-54). The owner and one more person can open it:

| In it | Where |
| --- | --- |
| the key of the backups and the access to their storage | a password manager, and on paper in a closed place |
| all [settings](installation.md#settings), encrypted | beside the backups, anew after each change |
| the images of the running release and the one before, database and converter too, and their `deploy/` | beside the backups, at each release: the registry they came from may not answer |
| access to both servers, the domain, mail, the bank | the password manager |
| the steps | printed |

### The rehearsal

Once a month, outside the due days, on the spare server:

- `REC-05` **It must use the kit and nothing else.** If a step needs the first server, it has failed.
- `REC-06` Last night's copy with the log is restored, and the platform started **silent: it writes to nobody, charges no card, asks no register**.
- `REC-07` Nothing is missing at the end; the daily check passes, for all files this time; a made-up user signs in and opens a page.
- `REC-08` A real phone must ring.
- `REC-09` The customers' data is deleted from the spare server the same day. How long it took is written down.

`REC-10` **Every third time one organisation is given back:** the rows of a made-up one, which exists in production for this, are taken from the copy and put into the test server.

## When the server is lost

If it doesn't answer and nobody can say when it will, a person decides within an hour to move. The order counts:

- `REC-11` **The first server must be made unable to come back**: switched off, or its access to mail, bank and storage withdrawn. Two running platforms would charge twice and split the readings between them.
- `REC-12` The address leads to the spare server, which says "Восстанавливаем работу, данные сохранены" and from when on it will probably work (our choice). For this the domain is kept with somebody other than the host, and a change is seen within 5 minutes.
- `REC-13` Restore as rehearsed, silent.
- `REC-14` **Erase again** what the [proofs of erasure](../customers/leaving.md#what-we-keep-about-people) name. Their copy outside the database leaves the server with every piece of the log.
- `REC-15` **Compare the bank's payments of that hour with ours** before anything is charged. A payment in the lost minutes is known to the bank and not to us, and the renewal would take the money a second time (I-14).
- `REC-16` Open. A strip tells everybody from when to when work may be missing, and that files and journals of these minutes should be checked: "Работа с 10:02 до 10:07 могла не сохраниться".
- `REC-17` A full copy at once, and a new spare server within a week.

`REC-18` **If the data is wrong and not lost,** an older state is never put back for everybody: all work since would be gone. It is restored on the spare server, and only what is missing is taken from it, for the organisation concerned and with [today's rights](../customers/access.md#who-may-do-what).

## When data has leaked

Or somebody unknown was inside.

- `REC-19` Stop the program. Keep the log and a copy of the database: they are needed to say whom it concerns.
- `REC-20` Call the owner, at any hour.
- `REC-21` **Within 24 hours after it was noticed: Roskomnadzor**, by the form on its website, with what happened, the supposed cause, the harm, and whom to ask. **Within 72 hours: the result** of our own search. For us the form [also serves the state's system against attacks](../../research/accounts-and-law.md#a-leak-has-four-addressees) (ГосСОПКА).
- `REC-22` **The companies concerned**, at the same time: for their people's data we act [on their instruction](../../research/accounts-and-law.md#the-company-is-the-operator-we-act-for-it).

The text for both is prepared before the first real person comes. The log is copied to the storage of the backups every day, because it lies on the very machine somebody broke into.

## Must never happen

- `REC-23` A rehearsal or a restored copy writes to a customer or charges a card.
- `REC-24` Two installations work with the same customers.
- `REC-25` The key to the backups lies only on the server they are for.
- `REC-26` Customers' data stays on the spare server after a rehearsal, or gets to the test server.

## Good when

| What a person can tell us | Until then, a session checks |
| --- | --- |
| The second person restores everything with the kit and the printed steps, in under 4 hours, without asking us | on two fresh machines: fill one, destroy it, restore on the other from storage and kit; the last reading typed 5 minutes before is there |

## Build order

Before the first real person, as part 2 of [Running the platform](running.md#build-order).

## Open questions

- Whether data may stay in backups for 60 days (Q-42).
- Whether pgBackRest's own deleting works with copies that are locked. The first rehearsal shows it.
