# Operations

Summary: keeping the platform running: what makes a phone ring, releasing and taking back, backups, moving to the spare server, and a leak.
Read this when: you build a release, a backup, a check or an alarm, change the database in a migration, or something is broken in production.

**Whose job.** One or two people who also do everything else. From the 23rd to the 26th it can be somebody who didn't build this (D-55). It is done when no keeper misses the supplier's date because of us, nothing a customer gave us is lost, and nobody has to watch a screen.

What an installation consists of is in [The installation](installation.md), what has to be true before real people come in [The launch](launch.md). [The research](../research/running-it.md) has the reasons and what was tried. "Our choice" marks a rule that has no other source.

**One rule runs through all of it: what has never been tried doesn't count,** no backup, no alarm and no written step.

## What we promise ourselves

| | At most | Source |
| --- | --- | --- |
| Keepers are kept from working, from the 23rd to the 26th | an hour | D-55 |
| the same on other days | half a day | D-55 |
| Back after the server is lost for good | 4 hours, also on those four days | D-54 |
| Work lost with it | 5 minutes | our choice |

**The due days are the 20th to the 27th** (as in D-23): the meter is read [from the 23rd to the 25th](../research/metering-rules.md#reading-window-deadline-and-missing-days), the journal is due by the 26th, and [some months leave one working day](../research/running-it.md#the-last-evening-is-three-days). In them nothing of ours changes (our choice).

**The customers' clock counts.** The first ones work in Vladivostok: their day is 2:00 to 11:00 in Moscow. So releases, updates, restarts and the daily copy happen between 15:00 and 23:00 Moscow time (our choice). These hours, the due days and those of [the phone](#what-makes-the-phone-ring) are settings, because customers further west will move them.

## What makes the phone ring

Three things and no others (D-55):

| Loud | How it is noticed |
| --- | --- |
| **The site doesn't work** | a service outside asks every minute and gets no good answer for 3 minutes; or [the probe](#the-probe) fails |
| **Files or journals are stuck** | one has waited for 15 minutes; one failed by our own fault; or two organisations whose files were read before bring one that no profile can read, within a day: then [the website they fetch them from](../research/running-it.md#what-does-break) has probably changed its format |
| **One organisation saw another's data** | the program's role in the database could get past the [protection of the rows](../adr/0007-users-and-organisations.md#decision), or a table of customers has none; or somebody tells us |

- **When it rings** (hours are our choice): from the 23rd to the 26th between 2:00 and 22:00 Moscow time, on other days between 8:00 and 22:00; what happens in between waits for the next such hour. The third rings at any time, because [the law's 24 hours](#data-was-shown-to-somebody-else) are running.
- **Somebody tells us** in a letter: the mailbox is read every working day, and from the 23rd to the 26th by whoever has the phone (our choice).
- It rings again until somebody has answered. The same cause rings once a day, however many files it stops.
- **It must not depend on what it watches.** The service outside also asks for the state of our own checks, and that is good only if the last one is younger than 15 minutes and found nothing loud.
- **An alarm carries no name, address, email or number of a meter**, only what is wrong and ids: that service [may stand abroad](../research/accounts-and-law.md#before-the-first-real-person).

| Example, Moscow time | The phone rings |
| --- | --- |
| the converter to PDF hangs from 9:30 on Saturday, 24 October 2026 | by 9:45; it is 16:45 in Vladivostok |
| the site is gone from 23:10 on 25 October | at 2:00 on the 26th, when their day begins |
| the site is gone from 23:10 on 10 November | at 8:00 on the 11th, which is 15:00 in Vladivostok ([not settled](#not-known)) |

### The list of the morning

Everything else comes in one message at 8:00 Moscow time, silently. **It comes every morning, also with "nothing"**, and not through the mail service our customers' mails use: [GitLab's failed backups](../research/running-it.md#one-probe-in-place-of-many-measures) were reported by mails that nobody got.

| On the list | From when on |
| --- | --- |
| the last daily copy; the last piece of the log; the copy of the program's log | 26 hours; 15 minutes; 26 hours |
| the last good rehearsal | 35 days |
| a finding of the [daily check](#the-daily-check-of-the-real-data) | at once, and no release until it is explained |
| an error by our fault, in the program or in somebody's browser: code, how often, the newest request's number | each |
| news between modules that was given up after its last attempt | each |
| mail that waits | 1 hour |
| a payment without a final answer | 24 hours; [one of us settles it](paying-and-leaving.md#paying-by-card) |
| a user who asked for many ids that don't exist for them: perhaps somebody trying others' | 50 in an hour (our choice) |
| the scanner's list of viruses | 3 days old |
| the disk; the certificate | 80 % full; 10 days left |
| what customers wait for from us, with its age: files of unknown meters, invoices, money back | each |

"Ошибка на нашей стороне. Мы её уже видим" stands on the page of whoever met one. This list makes it true.

### The probe

Every 15 minutes, and after each release, the running system turns a made-up archive in the format of the Эльф-03 into a journal in both formats: read, computed, printed, nothing stored. The days are those of the [made-up building](public-site.md#where-the-figures-come-from) of the public pages, and the result has to be the one in `site.json`: 69.40 Gcal, of it 5.06 estimated. One answer says that reader, rules and converter work. A failure is tried again after a minute before it counts.

### Steps for each finding

Each row of both tables gets its steps in the pull request that builds it: what to look at, what to do, when to stop trying and call whom. They are in Russian (our choice: whoever is called at 2:00 may be no developer), begin with the most likely cause, and can be read when the server is gone.

**After each accident half a page** in `docs/incidents/`: what happened, what noticed it, which test or check it leaves behind. No customer is named.

## Releasing

1. A merge builds the images, named after the commit. **A person releases**; no session has access to a server. First the [test server](installation.md#the-test-server), with the same script, then production (D-40).
2. **A release is the images and `deploy/` of one commit**: the proxy's rules, timers and scripts go along, and taking it back takes all of them back. Otherwise the old program runs under the new proxy.
3. **None from the 20th to the 27th,** except to repair what stops keepers, or a hole open to the outside. The script asks for the reason and writes it down. So no new version of a [legal text](first-day.md#what-one-agrees-to) gets a date in these days: it would have to be released on it.
4. It refuses while the last copy is older than 26 hours or a finding of the daily check is open, unless the release repairs it.
5. **Nobody at work sees more than one slow answer:** the database is changed while the old version serves, then the program is replaced, while requests wait.
6. Then the probe runs, and the check of the rows' protection. If one fails, or the new version isn't ready within 2 minutes, the script puts the old one back and says so.
7. **Going back by hand** is the same script with the older commit. It works for one release, because [each migration fits the version before it](../adr/0005-storage-and-migrations.md#decision) (S-11), and isn't promised for two.

**A migration never waits long for a table.** While it waits, every later request waits behind it: [7 seconds when we tried it](../research/running-it.md#releasing), 1 second with a limit. So it gives up after 2 seconds, tries ten times with pauses, and then stops with the old version still serving. An index on a large table is built without locking it.

**Kept current:** a weekly job lists newer versions and known holes. A hole that can be reached from outside is closed within 7 days, any other within 30 ([the standard asks for a limit](../research/accounts-and-law.md#what-is-missing), the days are our choice). Updates of the machine and of Docker come once a week in the hours above and never on the due days, with the same exception. Without its option for it, [an update of Docker stops every container](../research/running-it.md#updates-can-stop-everything).

## The daily check of the real data

Once a day on production, reading only. It never repairs anything.

1. **Every closed period:** opening + days + settlement = closing, and the next one of the meter opens with it (I-04).
2. **Files:** each one received or made since yesterday, and a tenth of the older ones, still has the fingerprint it was stored with (I-02).
3. **The numbers of readings, meters' files, closed periods and journals haven't fallen.** None of these is ever deleted before 2030 (D-24, D-56), so a fall is our own mistake. [Such mistakes](../research/running-it.md#deleting-by-itself), not broken disks, cause the worst losses.

A wrong closing reading of the 24th would otherwise go into the next journal before anybody looks.

## Backups

- **A copy every day, and the database's log at least every 5 minutes**, encrypted, to a company other than the server's, in another city, in Russia (D-24). Files are in the database too.
- pgBackRest, 2.60.2 or later: [older ones could make weak keys](../research/running-it.md#pgbackrest-is-still-the-right-tool). The database calls it, so the image of the database is one of our own.
- **No copy is older than 30 days.** [The law wants erased data gone by then](../research/accounts-and-law.md#deleting-has-to-be-proven). A full copy goes only when a newer full one has reached the limit, so with one a week the limit is 23 days, not 30: 23 + 7. If the lawyer allows more (Q-42), we take 60, because [a fault of October is often noticed at the end of November](../research/running-it.md#how-far-back-a-backup-reaches).
- **Whoever takes over the server can't delete the copies:** the storage keeps each for 14 days against anybody's order.
- **If copies can't be sent, the site goes on.** The log piles up on the disk, about 4.5 GB a day. At 20 GB it is dropped, and a new full copy is due at once. Without this limit the disk fills and [the database stops](../research/running-it.md#pgbackrest-is-still-the-right-tool).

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

1. **It uses the kit and nothing else.** If a step needs the first server, it has failed.
2. Last night's copy with the log is restored, and the platform started **silent: it writes to nobody, charges no card, asks no register**.
3. Nothing is missing at the end; the daily check passes, for all files this time; a made-up user signs in and opens a page.
4. A real phone rings.
5. The customers' data is deleted from the spare server the same day. How long it took is written down.

**Every third time one organisation is given back:** the rows of a made-up one, which exists in production for this, are taken from the copy and put into the test server.

## The server is gone

If it doesn't answer and nobody can say when it will, a person decides within an hour to move. The order counts:

1. **The first server is made unable to come back**: switched off, or its access to mail, bank and storage withdrawn. Two running platforms would charge twice and split the readings between them.
2. The address leads to the spare server, which says "Восстанавливаем работу, данные сохранены" and from when on it will probably work (our choice). For this the domain is kept with somebody other than the host, and a change is seen within 5 minutes.
3. Restore as rehearsed, silent.
4. **Erase again** what the [proofs of erasure](leaving.md#what-we-keep-about-people) name. Their copy outside the database leaves the server with every piece of the log.
5. **Compare the bank's payments of that hour with ours** before anything is charged. A payment in the lost minutes is known to the bank and not to us, and the renewal would take the money a second time (I-14).
6. Open. A strip tells everybody from when to when work may be missing, and that files and journals of these minutes should be checked: "Работа с 10:02 до 10:07 могла не сохраниться".
7. A full copy at once, and a new spare server within a week.

**If the data is wrong and not lost,** an older state is never put back for everybody: all work since would be gone. It is restored on the spare server, and only what is missing is taken from it, for the organisation concerned and with [today's rights](access.md#who-may-do-what).

## Data was shown to somebody else

Or somebody unknown was inside.

1. Stop the program. Keep the log and a copy of the database: they are needed to say whom it concerns.
2. Call the owner, at any hour.
3. **Within 24 hours after it was noticed: Roskomnadzor**, by the form on its website, with what happened, the supposed cause, the harm, and whom to ask. **Within 72 hours: the result** of our own search. For us the form [also serves the state's system against attacks](../research/accounts-and-law.md#a-leak-has-four-addressees) (ГосСОПКА).
4. **The companies concerned**, at the same time: for their people's data we act [on their instruction](../research/accounts-and-law.md#the-company-is-the-operator-we-act-for-it).

The text for both is prepared before the first real person comes. The log is copied to the storage of the backups every day, because it lies on the very machine somebody broke into.

## Must never happen

- A command, a timer or a script deletes readings, files, closed periods or journals. Removing closed organisations [comes later](leaving.md#closing-an-organisation) and asks a person for each (D-24).
- A rehearsal or a restored copy writes to a customer or charges a card.
- Two installations work with the same customers.
- The key to the backups lies only on the server they are for.
- Customers' data stays on the spare server after a rehearsal, or gets to the test server.

## Good when

| What a person can tell us | Until then, a session checks |
| --- | --- |
| The second person restores everything with the kit and the printed steps, in under 4 hours, without asking us | on two fresh machines: fill one, destroy it, restore on the other from storage and kit; the last reading typed 5 minutes before is there |
| On the 25th at 3:00 Moscow time the phone rings before a customer calls | with a moved clock stop in turn the program, the converter, the timer of the checks, and the mail service: the first three ring, the fourth stands on the list; the three rows of the example |
| Nobody noticed the release | requests every second during one, while another request reads a table for 9 seconds: none fails; a version with a broken probe is taken back by itself, with its proxy rules |
| Nobody has begun to ignore the list | a week with made-up customers and no fault: seven messages with "nothing" |
| The daily check finds what it is for | in a copy, change one closing reading, one byte of a file, and delete one reading: three findings |

## The order of building

1. With the first milestone: the test server, the release script that takes itself back, the limit on migrations.
2. Before the first real person: backups, kit, first rehearsal, the three loud alarms, [the rest of the list](launch.md#before-the-first-real-person).
3. Then the list of the morning, the daily check, giving one organisation back.

## Not here

| What | Where it comes |
| --- | --- |
| What is logged, limits, virus scan, test server | [The installation](installation.md) |
| Letters from people about their data | [Leaving](leaving.md#letters-about-personal-data) |
| Removing closed organisations; running modules in two processes | later (D-56) |

## Not known

- Whose phone it is, who the second person is, and which companies we rent from (Q-44).
- Who can be called at night on other days. Nobody has agreed to it, so what breaks then can cost Vladivostok more than the half day of D-55.
- Whether data may stay in backups for 60 days (Q-42).
- Whether pgBackRest's own deleting works with copies that are locked. The first rehearsal shows it.
