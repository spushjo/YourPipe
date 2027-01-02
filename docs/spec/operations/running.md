# Running the platform

Summary: keeping the platform running: what we promise ourselves, alarms, the list of the morning, releasing and taking back, and the daily check of the real data.
Read this when: you build a release, a check or an alarm, change the database in a migration, or something is broken in production.
Status: waiting for Q-44

## Purpose

**The problem.** Keepers hand in within four days of a month, and a fault on one of these evenings can cost them the supplier's date.

**Whose job.** One or two people who also do everything else. From the 23rd to the 26th it can be somebody who didn't build this (D-55). It is done when no keeper misses the supplier's date because of us, nothing a customer gave us is lost, and nobody has to watch a screen.

What an installation consists of is in [The installation](installation.md), what has to be true before real people come in [The launch](launch.md). [The research](../../research/running-it.md) has the reasons and what was tried.

**One rule runs through all of it: what has never been tried doesn't count,** no backup, no alarm and no written step.

## Out of scope

| What | Where it comes |
| --- | --- |
| What is logged, limits, virus scan, test server | [The installation](installation.md) |
| Letters from people about their data | [Leaving](../customers/leaving.md#letters-about-personal-data) |
| Removing closed organisations; running modules in two processes | later (D-56) |
| Backups, the spare server, a leak | [Backups and recovery](recovery.md#backups) |

## Service targets

| | At most | Source |
| --- | --- | --- |
| Keepers are kept from working, from the 23rd to the 26th | 1 hour | D-55 |
| the same on other days | half a day | D-55 |
| Back after the server is lost for good | 4 hours, also on those four days | D-54 |
| Work lost with it | 5 minutes | our choice |

`OPS-01` **The due days are the 20th to the 27th** (as in D-23): the meter is read [from the 23rd to the 25th](../../research/metering-rules.md#reading-window-deadline-and-missing-days), the journal is due by the 26th, and [some months leave one working day](../../research/running-it.md#the-last-evening-is-three-days). In them nothing of ours changes (our choice).

`OPS-02` **The customers' clock counts.** The first ones work in Vladivostok: their day is 2:00 to 11:00 in Moscow. So releases, updates, restarts and the daily copy happen between 15:00 and 23:00 Moscow time (our choice). These hours, the due days and those of [the phone](#alarms) are settings, because customers further west will move them.

## Alarms

Three things and no others (D-55):

| Loud | How it is noticed |
| --- | --- |
| **The site doesn't work** | a service outside asks every minute and gets no good answer for 3 minutes; or [the probe](#the-probe) fails |
| **Files or journals are stuck** | one has waited for 15 minutes; one failed by our own fault; or two organisations whose files were read before bring one that no profile can read, within a day: then [the website they fetch them from](../../research/running-it.md#what-does-break) has probably changed its format |
| **One organisation saw another's data** | the program's role in the database could get past the [protection of the rows](../../adr/0007-users-and-organisations.md#decision), or a table of customers has none; or somebody tells us |

- `OPS-03` **When it rings** (hours are our choice): from the 23rd to the 26th between 2:00 and 22:00 Moscow time, on other days between 8:00 and 22:00; what happens in between waits for the next such hour. The third rings at any time, because [the law's 24 hours](recovery.md#when-data-has-leaked) are running.
- `OPS-04` **Somebody tells us** in a letter: the mailbox is read every working day, and from the 23rd to the 26th by whoever has the phone (our choice).
- `OPS-05` It must ring again until somebody has answered. The same cause rings once a day, however many files it stops.
- `OPS-06` **It must not depend on what it watches.** The service outside also asks for the state of our own checks, and that is good only if the last one is younger than 15 minutes and found nothing loud. It asks for each of the three things apart, so that one somebody has answered doesn't hide the next, and it holds the hours of `OPS-03`, because a server that is gone can't. What it asks and when it may ring stands in `deploy/`, whichever service it is (our choice).
- `OPS-07` **An alarm must carry no name, address, email or number of a meter**, only what is wrong and ids, and neither must [the list of the morning](#the-list-of-the-morning) (our choice): the service that brings them [may stand abroad](../../research/accounts-and-law.md#before-the-first-real-person).

| Example, Moscow time | The phone rings |
| --- | --- |
| the converter to PDF hangs from 9:30 on Saturday, 24 October 2026 | by 9:45; it is 16:45 in Vladivostok |
| the site is gone from 23:10 on 25 October | at 2:00 on the 26th, when their day begins |
| the site is gone from 23:10 on 10 November | at 8:00 on the 11th, which is 15:00 in Vladivostok ([not settled](#open-questions)) |

### The list of the morning

Everything else comes in one message at 8:00 Moscow time, silently. **It comes every morning, also with "nothing"**, and not through the mail service our customers' mails use: [GitLab's failed backups](../../research/running-it.md#one-probe-in-place-of-many-measures) were reported by mails that nobody got.

| On the list | From when on |
| --- | --- |
| the last daily copy; the last piece of the log; the copy of the program's log | 26 hours; 15 minutes; 26 hours |
| the last good rehearsal | 35 days |
| a finding of the [daily check](#the-daily-check-of-the-real-data) | at once, and no release until it is explained |
| an error by our fault, in the program or in somebody's browser: code, how often, the newest request's number | each |
| news between modules that was given up after its last attempt | each |
| mail that waits | 1 hour |
| a payment without a final answer | 24 hours; [one of us settles it](../customers/paying.md#paying-by-card) |
| a user who asked for many ids that don't exist for them: perhaps somebody trying others' | 50 in an hour (our choice) |
| the scanner's list of viruses | 3 days old |
| the disk; the certificate | 80 % full; 10 days left |
| what customers wait for from us, with its age: files of unknown meters, invoices, money back | each |

"Ошибка на нашей стороне. Мы её уже видим" stands on the page of whoever met one. This list makes it true.

### The probe

Every 15 minutes, and after each release, the running system turns a made-up archive in the format of the Эльф-03 into a journal in both formats: read, computed, printed, nothing stored. The days are those of the [made-up building](../pages/public-content.md#where-the-figures-come-from) of the public pages, and the result has to be the one in `site.json`: 69.40 Gcal, of it 5.06 estimated. One answer says that reader, rules and converter work. A failure is tried again after a minute before it counts.

### Steps for each finding

Each row of both tables gets its steps in the pull request that builds it: what to look at, what to do, when to stop trying and call whom. They are in Russian (our choice: whoever is called at 2:00 may be no developer), begin with the most likely cause, and can be read when the server is gone.

`OPS-08` **After each accident half a page** in `docs/incidents/`: what happened, what noticed it, which test or check it leaves behind. No customer is named.

## Releasing

- `OPS-09` A merge builds the images, named after the commit. **A person must release**; no session may have access to a server. First the [test server](installation.md#the-test-server), with the same script, then production (D-40).
- `OPS-10` **A release must be the images and `deploy/` of one commit**: the proxy's rules, timers and scripts go along, and taking it back takes all of them back. Otherwise the old program runs under the new proxy.
- `OPS-11` **There must be none from the 20th to the 27th,** except to repair what stops keepers, or a hole open to the outside. The script asks for the reason and writes it down. So no new version of a [legal text](../customers/first-day.md#consent-and-offer) gets a date in these days: it would have to be released on it.
- `OPS-12` It must refuse while the last copy is older than 26 hours or a finding of the daily check is open, unless the release repairs it.
- `OPS-13` **Nobody at work may see more than one slow answer:** the database is changed while the old version serves, then the program is replaced, while requests wait.
- `OPS-14` Then the probe runs, and the check of the rows' protection. If one fails, or the new version isn't ready within 2 minutes, the script must put the old one back and say so.
- `OPS-15` **Going back by hand** is the same script with the older commit. It works for one release, because [each migration fits the version before it](../../adr/0005-storage-and-migrations.md#decision) (S-11), and isn't promised for two.

`OPS-16` **A migration never waits long for a table.** While it waits, every later request waits behind it: [7 seconds when we tried it](../../research/running-it.md#releasing), 1 second with a limit. So it gives up after 2 seconds, tries ten times with pauses, and then stops with the old version still serving. An index on a large table is built without locking it.

`OPS-17` **Kept current:** a weekly job lists newer versions and known holes. A hole that can be reached from outside is closed within 7 days, any other within 30 ([the standard asks for a limit](../../research/accounts-and-law.md#what-is-missing), the days are our choice). Updates of the machine and of Docker come once a week in the hours above and never on the due days, with the same exception. Without its option for it, [an update of Docker stops every container](../../research/running-it.md#updates-can-stop-everything).

## The daily check of the real data

Once a day on production, reading only. It never repairs anything.

- `OPS-18` **Every closed period:** opening + days + settlement = closing, and the next one of the meter opens with it (I-04).
- `OPS-19` **Files:** each one received or made since yesterday, and a tenth of the older ones, still has the fingerprint it was stored with (I-02).
- `OPS-20` **The numbers of readings, meters' files, closed periods and journals haven't fallen.** None of these is ever deleted before 2030 (D-24, D-56), so a fall is our own mistake. [Such mistakes](../../research/running-it.md#deleting-by-itself), not broken disks, cause the worst losses.

A wrong closing reading of the 24th would otherwise go into the next journal before anybody looks.

## Must never happen

- `OPS-21` A command, a timer or a script deletes readings, files, closed periods or journals. Removing closed organisations [comes later](../customers/leaving.md#closing-an-organisation) and asks a person for each (D-24).

## Good when

| What a person can tell us | Until then, a session checks |
| --- | --- |
| On the 25th at 3:00 Moscow time the phone rings before a customer calls | with a moved clock stop in turn the program, the converter, the timer of the checks, and the mail service: the first three ring, the fourth stands on the list; the three rows of the example |
| Nobody noticed the release | requests every second during one, while another request reads a table for 9 seconds: none fails; a version with a broken probe is taken back by itself, with its proxy rules |
| Nobody has begun to ignore the list | a week with made-up customers and no fault: seven messages with "nothing" |
| The daily check finds what it is for | in a copy, change one closing reading, one byte of a file, and delete one reading: three findings |

## Build order

1. With the first milestone: the test server, the release script that takes itself back, the limit on migrations.
2. Before the first real person: backups, kit, first rehearsal, the three loud alarms, [the rest of the list](launch.md#before-the-first-real-person).
3. Then the list of the morning, the daily check, giving one organisation back.

## Open questions

- Whose phone it is, who the second person is, and which companies we rent from (Q-44).
- Who can be called at night on other days. Nobody has agreed to it, so what breaks then can cost Vladivostok more than the half day of D-55.
