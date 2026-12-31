# The least we need to run this without losing data or sleep

Research of 31 December 2026, for whoever writes `operations` and the rules for testing, and builds from them. It changes no decision: what it says against one is marked **For the owner**, what needs a professional's word **Lawyer**.

"SRE" is Google's book [Site Reliability Engineering](https://sre.google/sre-book/table-of-contents/) of 2016, "AIP" one of Google's [rules for APIs](https://google.aip.dev/). "Tried" means tried on 31 December 2026 on a laptop, with the images we have pinned. There is no program yet, so everything about it is judged by its documents. "Our text" means the documents of that day. [Running the platform](../spec/operations/running.md) replaced them the same evening and follows this research; the links lead there.

## What changes for our product

1. **Our night is the customers' working day.** From 22:00 to 8:00 Moscow time most alarms wait. In Vladivostok that is 5:00 to 15:00. The nightly backup runs there at 10:00 in the morning. Alarms, releases, backups and updates have to follow the customers' clock.
2. **"Back within 4 hours" assumes that we can rent a machine that day.** In October 2026 Yandex Cloud lost two of its zones in four days and stopped giving out capacity. Keep a small machine rented at a second company; the rehearsal server can be it.
3. **The keys to the backup may lie only on the machine that is gone.** No document says where the backup's passphrase, the settings and the program's images are kept apart from the server.
4. **What can delete a customer for good shouldn't run by itself every night.** The first organisation can be removed three years after it was closed, so 2030 at the earliest. Don't build the nightly job now, and have a person confirm each one later.
5. **The last days of the period are not a question of load.** 300 PDFs take about a minute. What stops a keeper is a file we can't read, a release of ours, a stuck queue, or a subscription that runs out. Of the first we wouldn't hear at all.
6. **A migration can stop every page.** It waits for a lock, and everybody else waits behind it: 7 seconds in our trial, 1 with a limit. Set the limit.
7. **Test what happens when something fails.** In the best study we found, most of the worst failures came from code that handles errors. Our tests are strong on numbers and isolation and name few failures of the parts around the program.

Points 1 and 2 cost somebody's time or money, so the owner decides them. So does [when a subscription may run out](#what-breaks-first).

## What we assumed without a source

| Our text | Verdict |
| --- | --- |
| At most 5 minutes of work are lost, back within 4 hours ([backups](../spec/operations/recovery.md#backups)) | the first is realistic, the second [only with a machine that is there already](#a-machine-that-is-there-already) |
| At night only a dead site and the backup wake somebody ([monitoring](../spec/operations/running.md#alarms)) | right idea, [wrong night and wrong second alarm](#our-night-is-their-day) |
| Backups are kept for 30 days and then forget | [up to 37 days](#how-far-back-a-backup-reaches) with a full copy each week |
| A restored copy is checked by 100 random statements and files | good, but [once a month and not on the real data](#check-the-real-data-every-day) |
| pgBackRest | right. It was given up in April 2026 and [is maintained again](#pgbackrest-is-still-the-right-tool) |
| 300 journals take some 5 minutes ([ADR-0009](../adr/0009-pdf-from-the-excel-file.md)) | [about 1 minute](#load-is-not-the-problem) |
| Machine updates install themselves at night | they can [stop every container](#updates-can-stop-everything), in Vladivostok's morning |
| Images come from GitHub's registry at each release | works, but [not to be relied on when we restore](#what-has-to-lie-outside-the-machine) |

## Losing no data

### A machine that is there already

**When a data centre fails, everybody wants a new machine at once.**
Source: two accounts of October 2026, on [Habr](https://habr.com/ru/articles/1093198/) (12 October) and by [a small agency](https://levitsky-c.ru/articles/avariya-yandex-cloud-oktyabr-2026-chto-otkazalo) (23 October), and [SecurityLab](https://www.securitylab.ru/news/578589.php). They cite the provider's status page, which refused us.
What it says: drones hit three of Yandex's data centres from 8 to 11 October. Two of the cloud's zones went dark. From the 10th capacity was handed out by hand, on the 11th not at all. Object storage could still be read, but writing failed at times. Whoever had planned to create machines after the accident couldn't. The advice for a small company is a daily copy at a second provider and a tried plan for starting there.
For us: our copies go to another company in another city, which was right. But the machine to restore them on would have to be rented on that day. The rehearsal server is "switched on when needed".
Do: keep the rehearsal server rented all the time, at the company that holds the backups or a third one, large enough to run production. The monthly rehearsal then practises the real move. Keep the domain's DNS with somebody else than the hosting, with a lifetime of 300 seconds, so that the address can move within minutes. **For the owner:** a second machine every month, or a promise of days in place of hours.
Confidence: high for what happened, though second hand; high that it concerns us.

### What has to lie outside the machine

**A backup is only as good as what one needs to open it.**
Source: SRE, [chapter 26](https://sre.google/sre-book/data-integrity/): "backups don't matter; what matters is recovery", and the question whether recovery depends on anything out of our control. pgBackRest, [repo-cipher-pass](https://pgbackrest.org/configuration.html). PostgreSQL 18, [continuous archiving](https://www.postgresql.org/docs/18/continuous-archiving.html): the log doesn't restore the configuration files.
For us: the copies are encrypted. The [settings](../spec/operations/installation.md#settings) are "in `/etc/yourpipe/env` on the server, readable by root only", and "none is in the repository". The passphrase and the access to the storage are named nowhere. If they lie only on the lost machine, the backups can't be read. The program's images are in GitHub's registry. We found no report of a block in Russia, but Docker's own registry was closed to Russian addresses for some days from [30 May 2024](https://habr.com/ru/articles/818565/).
Do: a rescue kit that two people can open without the server:

| In the kit | Kept |
| --- | --- |
| Passphrase of the backup, access to its storage | in a password manager, and on paper in a closed place |
| The file with the settings, encrypted | anew after each change |
| All images of the running release and of the one before, PostgreSQL and the converter included | as files beside the backup |
| `deploy/` of the running commit | the same place |
| Access to hosting, DNS, the domain, mail and the bank | in the password manager |
| The steps, on one page | printed |

The rehearsal uses nothing but this kit. If a step needs the production machine, it has failed.
Confidence: high.

### Deleting by itself

**The worst losses come from our own deleting, not from broken disks.**
Source: SRE, chapter 26: the most devastating deletions came from developers working on code that deletes. In its example from 2012 a clean-up job of Google Music removed about 600 000 audio files too many, and nobody noticed for a month. Atlassian, [report on April 2022](https://www.atlassian.com/engineering/post-incident-review-april-2022-outage): a script was given the wrong ids and removed 883 sites of 775 customers in 23 minutes. Monitoring stayed silent, because it was an ordinary deletion. Some customers waited 14 days, although their data was in the backups.
For us: `server -remove-closed` runs every night as the database's owner and deletes everything of an organisation, in every table it finds. Nothing stands between a wrong date and the loss. Everywhere else we are well protected: the program can't delete readings, files, statements or journals.
Do: leave this command out of the first version. The rule of D-24 stays, and its first case can't come before 2030. When it is built, it only lists who is due. A person starts the removal for one organisation by name, and it refuses one that isn't closed or whose day hasn't come. Expired links, sessions and mails are cleared daily, as planned. Requests to erase one person's data have [their own deadlines](accounts-and-law.md#deleting-has-to-be-proven).
Confidence: high for the danger; that nothing else needs the command before 2030 is read from D-24.

**Giving one customer something back is a different job from restoring everything.**
Source: Atlassian's report: they could bring back one database to a moment, but had no practised way for many single customers.
For us: the last research asked for [a description of restoring one organisation](accounts-and-law.md#what-is-missing). Our rehearsal restores the whole.
Do: every third rehearsal takes the rows of one made-up organisation out of the restored copy and puts them into the test server. An organisation of ours with made-up data has to exist in production for that.
Confidence: medium. It is rarely needed, but nobody should do it for the first time in earnest.

### Check the real data every day

**Bad data spreads, so look for it daily, but only for what would be a disaster.**
Source: SRE, chapter 26, on validation outside the program. Gmail's checks run daily and have each found real faults. Checks that are too strict get switched off.
For us: the best check we have, `server -check -deep`, runs once a month on a copy. A wrong closing reading made on the 24th goes into the next journal before anybody looks. All closed periods of 300 buildings are 3 600 statements a year, so there is no need for a sample.
Do: run it every day on production, and only report, never repair:

1. every closed period: opening + days + settlement = closing, and the next one opens with it (I-04);
2. every file made or received yesterday, and a tenth of the old ones: the stored hash fits the bytes (I-02);
3. the numbers of readings, files, statements and journals have not fallen since yesterday. This would have caught both accidents of [the section above](#deleting-by-itself).

A finding is reported by day, and no release goes out until it is explained.
Confidence: high for the idea, medium for the list.

### How far back a backup reaches

**Thirty days are shorter than our month.**
Source: SRE, chapter 26: many Google services keep 30 to 90 days, because quiet faults are noticed late. pgBackRest, [repo-retention-full-type](https://pgbackrest.org/configuration.html): an old full copy goes only when another one is also older than the limit.
For us: a fault of 24 October is often noticed when November is closed, on 24 to 26 November or later, after 31 days or more. And with one full copy a week, "30 days" means that data stays for up to 37. The text that [backups forget after 30 days](../spec/operations/recovery.md#backups) isn't true as planned, and the law wants erased data gone [within 30 days](accounts-and-law.md#deleting-has-to-be-proven).
Do: decide between two honest settings. For 30 days at most, set the limit to 23. For safety, set it to 60 and treat what lies in backups as blocked data, with the list of erasures applied after each restore. We recommend 60. **Lawyer:** whether the second is allowed. The [last research](accounts-and-law.md#deleting-has-to-be-proven) asks this already.
Confidence: high for the arithmetic, medium for 60.

**A burglar on the machine can delete the copies too.**
Source: pgBackRest, `repo-target-time`: storage that keeps old versions lets one read the backups as they were before the damage. [Selectel](https://docs.selectel.ru/en/s3/buckets/object-lock/), as an example of a Russian company, can lock files so that nobody deletes them before a date.
For us: the server holds the access to its own backups. Whoever takes it over can remove both.
Do: choose a storage with versions and a lock, and lock each copy for 14 days, shorter than either setting above. Try in the first rehearsal that old copies still expire.
Confidence: high for the risk; the two together are untried.

### pgBackRest is still the right tool

**It was given up in April 2026, and a group of companies took it over in May.**
Source: [LWN](https://lwn.net/Articles/1069951/); [Percona](https://percona.community/blog/2026/05/19/backrests-back-alright/); the project's [news](https://pgbackrest.org/news.html) and [releases](https://pgbackrest.org/release.html).
What it says: nine companies pay for it now, and it has had a release each month since September. Two repaired faults concern us. Before 2.59.3 the keys inside an encrypted store could be weak, and an update doesn't replace them. Before 2.60.2 one unreachable store kept the log from reaching the others.
For us: many pages found by a search still say that it is dead. The image `postgres:18.7-trixie` doesn't contain it (tried), and the database calls it from inside its own container. So we need an image of our own, which [no list of our images](../spec/operations/running.md#releasing) names.
Do: a fourth image, `db`: the pinned PostgreSQL with pgBackRest 2.60.2 or later. Make the store with this version, never with an older one. The rehearsal uses the same image. Sorting texts depends on the system's library, and the index of a text can be wrong under [another version of it](https://www.postgresql.org/docs/18/sql-altercollation.html).
Confidence: high.

**If copies can't be sent, the disk fills until the database stops.**
Source: PostgreSQL 18, [continuous archiving](https://www.postgresql.org/docs/18/continuous-archiving.html); pgBackRest, `archive-push-queue-max`: "Better to lose the backup than have PostgreSQL go down."
What it says: the log stays on the disk until it was sent. When the disk is full, PostgreSQL stops and stays down until there is space.
For us: tried with sending that always fails, on a small disk that we filled up. First every write was refused, then the database stopped with `PANIC: could not write to file`. We write a 16 MB piece at least every 5 minutes, so about 4.5 GB a day. From the alarm at 80 % of 200 GB to a full disk are about 9 days. So an unreachable storage is no reason to wake anybody at night, and forgetting it is a reason to stop.
Do: alarm by day when the last piece is older than 15 minutes. Set the limit to 20 GB, about four days, after which the log is dropped, the site goes on, and a new full copy is due. The morning mail says so until it is made. Keep one file of 2 GB on the disk that can be deleted in need.
Confidence: high.

### Small settings that decide much

| Setting | Why | Source |
| --- | --- | --- |
| The volume is mounted at `/var/lib/postgresql`, not at `…/data` | changed with version 18. With the old path the container refuses to start (tried); without any, the data goes when the container is replaced | [image](https://hub.docker.com/_/postgres) |
| Data checksums stay on | on by default since 18 (seen); pgBackRest reads them with each copy. A damaged page is an alarm | [PostgreSQL](https://www.postgresql.org/docs/18/checksums.html) |
| Memory limits for the program and the converter, together well below 8 GB | if memory runs out, Linux may kill the database | [PostgreSQL](https://www.postgresql.org/docs/18/kernel-resources.html) |
| No port of the database, the program or the converter is published | Docker's rules come before the machine's own firewall (ufw), which then protects nothing | [Docker](https://docs.docker.com/engine/network/packet-filtering-firewalls/) |

`deploy/ready.sh` checks all four on the real server.

## Sleeping at night

### Our night is their day

**Alarms wait while the first customers work.**
Source: our [monitoring](../spec/operations/running.md#alarms) and [backups](../spec/operations/recovery.md#backups); the evidence comes from Vladivostok, 7 hours ahead of Moscow.

| Moscow | Vladivostok | Planned then |
| --- | --- | --- |
| 22:00 to 8:00 | 5:00 to 15:00 | alarms wait, a dead site and the backup aside |
| 2:00 to 11:00 | 9:00 to 18:00, their working day | |
| 3:00 | 10:00 | the backup |
| 15:00 to 23:00 | 22:00 to 6:00 | nothing |

For us: if the converter hangs at 9:30 on the 24th, no keeper gets a journal until we are told at 15:00. Six of their nine working hours lie in our silence.
Do: turn it round. Releases, backups and updates of the machine happen between 15:00 and 23:00 Moscow time, when Vladivostok sleeps and we are awake. The hours stand in one setting, because customers further west will move them. What stops keepers from working is reported at once during their working hours, everything else by our day.
Confidence: high.

**For the owner:** who can be reached between 2:00 and 11:00 Moscow time on the 23rd to the 26th? One answer is somebody in the Far East. Another is nobody, said openly to customers with the hours of support. Both can be right, silence can't.

### One person can't stand by all the time

**Google calls eight people the least for being reachable day and night.**
Source: SRE, [chapter 11](https://sre.google/sre-book/being-on-call/): eight engineers on one site, and fewer than two alarms a shift. [Chapter 6](https://sre.google/sre-book/monitoring-distributed-systems/): each alarm that wakes somebody must be urgent, need a person, and be felt by users now or soon. [Chapter 1](https://sre.google/sre-book/introduction/): written steps make repairs about three times as fast.
For us: we are one or two. So the aim is a product that rarely needs a person in the hours when none is there. What a small team can have is few alarms, and steps written before they are needed.
Do: three loud alarms in their working hours, each with its steps on one page:

1. the site doesn't answer, or the [probe](#one-probe-in-place-of-many-measures) fails;
2. files or journals have waited for more than 15 minutes;
3. data of one organisation was shown to another.

Everything else in our table goes into one mail in the morning. That is not a loss: a full disk is announced 9 days ahead, a certificate 10.
Confidence: high for the principle; the three are our choice.

### One probe in place of many measures

**Watch the job, not the parts.**
Source: SRE, chapter 6, on symptoms before causes; [Software Engineering at Google](https://abseil.io/resources/swe-book/html/ch14.html), chapter 14, on probers: known requests sent to the real system all the time.
For us: twelve findings describe parts. None says whether a file can become a journal at this moment.
Do: every 15 minutes `server -check` reads a made-up archive in the format of the Эльф-03 ([no image holds a customer's file](../spec/operations/installation.md#the-test-server)), computes a period and makes the PDF, all without storing anything, and compares the heat with the expected figure. The answer is the state of the reader, the rules and the converter in one.
Confidence: high.

**An alarm that is silent because it is broken looks like a good day.**
Source: GitLab, [report on January 2017](https://about.gitlab.com/blog/postmortem-of-database-outage-of-january-31/): an engineer deleted the wrong database. The daily backup had failed for some time, and the mails about it had been rejected for lack of DMARC. The way out was a copy that happened to be 6 hours old. SRE, chapter 26: alarm when the sign of success stays away.
For us: `server -check` runs on the machine it judges and reports through our own mail. If its timer stops, nobody hears of it. The service outside asks only `/healthz`, which knows nothing of the timer.
Do: the service outside asks for `/healthz/checked` as well, which answers 200 only if the last check is younger than 15 minutes and found nothing loud. Then a dead machine, a dead timer and a loud finding arrive by one way that doesn't need us. Ring the real phone with every monthly rehearsal, not only before launch. Alarms carry no name and no address, because [the service may stand abroad](accounts-and-law.md#before-the-first-real-person).
Confidence: high.

### Releasing

**Most accidents follow a change, and going back is the quickest repair.**
Source: SRE, chapter 1: about 70 % of outages come from changes to a running system. Microsoft, [152 serious incidents of Teams](https://www.microsoft.com/en-us/research/wp-content/uploads/2022/09/3542929.3563482.pdf), 2022: 27 % were faults in code, 13 % in configuration, 13 % in the rollout. Nearly 80 % were ended without repairing code or configuration, and going back was faster than repairing. Software Engineering at Google, chapter 14: changed configuration is the first reason for their large outages.
For us: one script for test and production, and the old image comes back by itself. That is what they recommend. Two things are missing. The script fetches images, but nothing says how `compose.yaml`, the `Caddyfile` and the timers get to the server or back. And nothing forbids a release on the 25th.
Do: a release is the commit's images and its `deploy/` together, and going back takes both back. No release from the 20th to the 27th, except to repair something that stops keepers. The script asks for the reason. After each release the probe runs once.
Confidence: high.

**A migration needs a limit on waiting.**
Source: PostgreSQL 18, [lock_timeout](https://www.postgresql.org/docs/18/runtime-config-client.html); GitLab's [guide for migrations](https://docs.gitlab.com/development/migration_style_guide/), which gives up quickly and tries again.
What it says: changing a table needs it for a moment alone. If a long request is reading, the migration waits, and all later requests wait behind the migration.
For us: tried. One reader held the table for 9 seconds. A plain read that came after the migration took 7.1 seconds without a limit. With a limit of 2 seconds it took 1.1, and the migration gave up. Our requests end after 10 seconds with "Ошибка на нашей стороне". [ADR-0005](../adr/0005-storage-and-migrations.md) says that migrations run while the old version serves, but not this.
Do: `server -migrate` sets 2 seconds, tries ten times with pauses, then stops with the old version still running. `make upgrade-test` runs once with a long reader in the way. An index on a large table is built with `concurrently`.
Confidence: high.

### Updates can stop everything

**Updating Docker stops the containers.**
Source: Docker, [live restore](https://docs.docker.com/engine/daemon/live-restore/): when the daemon ends, it shuts down running containers, unless this option is on. It helps for small updates only.
For us: security updates install themselves "at night", so perhaps at 10:00 in Vladivostok, on the 25th.
Do: switch the option on. Updates and the restart of the machine come once a week, between 15:00 and 23:00 Moscow time, and not from the 20th to the 27th, with an urgent hole as the exception. After it the probe runs.
Confidence: high.

## What breaks first

### The last evening is three days

**The rush is from the 24th to the 26th, and some months leave one working day.**
Source: [the reading window](metering-rules.md#reading-window-deadline-and-missing-days): the meter is read from the 23rd to the 25th, and the supplier has the readings by the 26th. Late readings can cost the building its meter for the month. The calendar of 2027, without moved holidays.
For us: a period that ends on the 23rd can be finished from the 24th on. In April and July 2027 only the 26th itself is a working day, in September and December only the 24th. A morning without us is then half of the time there is. If we are gone, a keeper can still do it by hand, as today. At 4 minutes a building, 50 of them are more than 3 hours.
Do: what is said about "the last days" in this document means the 20th to the 27th. If customers with other closing days come, take the days from their buildings.
Confidence: high for the calendar, medium that keepers work on these days and not earlier.

### Load is not the problem

Source: our own measurements. [ADR-0005](../adr/0005-storage-and-migrations.md#also-measured): 650 files of three years each in 19 seconds. Tried for this: the sample's sheet `10.26 2` through the pinned converter, with 1 GB of memory and 4 processors. 30 PDFs took 5.6 seconds one after another and 4.6 with three at a time, with 179 MB of memory in use.
For us: 300 buildings that all close in one hour are 300 files and 300 PDFs, about a minute of work. More at a time hardly helps. The real server will be slower, perhaps by three times, and that doesn't matter either.
Do: spend nothing on speed, a second converter or a cache.
Confidence: high for this size.

### What does break

In the order in which we expect it. The order is our judgement, because nobody runs this product yet.

| What | How we would know today | Do |
| --- | --- | --- |
| **A file we can't read.** Most files come from the website of one service. If it changes a title, all keepers fail on the same day | not at all: a file that waits for its person is no fault of ours | count waiting files by reason and profile. Two organisations with the same unreadable format within a day is a loud alarm |
| **Our release or setting** | the script, within 2 minutes | [no release in these days](#releasing) |
| **Reading or making hangs** | after 10 to 15 minutes, but silent until 15:00 in Vladivostok | [the probe, and their hours](#our-night-is-their-day) |
| **Somebody can't sign in:** the mail with the link doesn't come, or a stranger [locked the account](accounts-and-law.md#what-is-missing) | mail that waits, after 1 hour. A mail that lands in the spam, never | in these days after 10 minutes. The page after "forgotten password" says how to reach us |
| **The subscription runs out on the 25th,** and only reading is left (D-23) | it is no fault, so nothing says so | **For the owner:** let nothing run out from the 20th to the 27th, but on the 28th. It costs us at most 8 days and saves a keeper's month |
| **The machine or its data centre** | the service outside, after 3 minutes | [the second machine](#a-machine-that-is-there-already) |
| **The disk is full** | at 80 %, some 9 days before | nothing more |

**The first row matters most.** Source: Microsoft's study: of the incidents that monitoring can't notice, 42 % came from something outside that one depends on. Our reader is forgiving since the [trial](trial-notes.md#what-the-owner-said), but it has only seen the files we have.
Do: ask one keeper to upload a fresh file on the 20th of each month. Then a changed format is found four days before it hurts.
Confidence: medium; whether the service ever changes its files is unknown (Q-16).

## Written for a larger company

SRE, [chapter 9](https://sre.google/sre-book/simplicity/), calls every line of code a liability. We looked for what in our text costs something now and helps only a larger company. The ADRs stand, so the last column is a proposal for step 3.

| In our text | Verdict | Proposal |
| --- | --- | --- |
| Five modules with contracts | keep. It lets two sessions work in one night, which is our case (D-06) | none |
| Modules in two processes: `-run`, `-peers`, signed calls, all tests in both layouts | early. Needed when we fetch readings ourselves (D-11), and D-07 asks only that it stays possible | keep the rule that calls go through contracts. Build the second process with D-11; until then test one layout |
| Outbox with 20 kinds of events | partly. The [trial](trial-notes.md#fine-the-spec-stays-as-it-is) built the whole month without one, because open periods are computed each time | keep it for work that takes time or goes outside: reading a file, making a journal, mail, the start of a day. For each other event ask first whether the page can compute the answer when it is opened |
| Turns between organisations in the queue | keep. It is small and measured | none |
| Load test of S-09 | once, before launch | not a target anybody maintains |
| Five environments | keep four in mind, since [rehearsal becomes the spare machine](#a-machine-that-is-there-already) | none |
| Twelve alarms with twelve limits | too many to be woken by | [three loud ones and a morning mail](#one-person-cant-stand-by-all-the-time) |
| Counting working time from signals of the page each minute | costs a request each minute, background work and a table, for one number | ask five keepers after their second month, count later if the answers differ |

What we leave out on purpose, although the book treats it at length: error budgets, dashboards, gradual rollout to a part of the users, a standby database that takes over by itself, on-call shifts. Each needs more traffic, machines or people than we have. For availability one sentence is enough: **from the 23rd to the 26th nobody is kept from working for more than an hour, in the rest of the month for more than half a day.** The first half depends on the owner's answer about who can be reached.

### Our API beside Google's rules

Most of ours agrees, so [our conventions](../spec/system/architecture.md#the-path-of-a-request) hold only what differs from a common habit.

| Rule | Ours | |
| --- | --- | --- |
| [AIP-155](https://google.aip.dev/155): a repeated request with the same id gives the same result | [What always holds](../spec/invariants.md#a-repeat) | the same |
| [AIP-154](https://google.aip.dev/154): refuse a change to something that moved meanwhile | [Two at once](../spec/invariants.md#two-at-once), for days and closing | the same; for contract data the last one wins, on purpose |
| [AIP-151](https://google.aip.dev/151): long work answers at once with something to ask about | files, journals, downloads | the same |
| [AIP-193](https://google.aip.dev/193): an error has a fixed code that programs read, apart from its text | `code`, `data` | the same |
| [AIP-194](https://google.aip.dev/194): repeat by itself only what can't change anything twice, and only if the service was unreachable | [Working pages](../spec/pages/working-pages.md), nothing lost | the same: closing is never repeated by the page |
| [AIP-163](https://google.aip.dev/163): a way to try without doing | the closing dialog, trying a profile | the same |
| [AIP-233](https://google.aip.dev/233): many at once may succeed in part if each is complicated, and then each failure is named | closing a ticked list on the server (D-48) | **write it down:** each building closes by itself, and the answer names every one that didn't and why |
| [AIP-180](https://google.aip.dev/180): never break an old client, but whoever owns all clients decides for themselves | "within `v1` fields are never renamed" | looser is enough: the only old client is a page that was open during a release, so one version back |
| [AIP-158](https://google.aip.dev/158): lists come in pages from the start, because adding it later breaks clients | only lists that grow without end | ours is fine, for the same reason |

## Which tests find what hurts

**Most disasters pass through code that handles an error.**
Source: Yuan and others, [Simple Testing Can Prevent Most Critical Failures](https://www.usenix.org/system/files/conference/osdi14/osdi14-paper-yuan.pdf), OSDI 2014. They studied 198 failures reported by users of five distributed systems.
What it says: 92 % of the catastrophic ones came from wrong handling of errors that the program had noticed. In 58 % simple tests of that code would have found the fault. In 35 % it was trivial: an error ignored, a handler that held only "TODO", or one that stopped everything. 77 % of all failures could be repeated in a unit test.
For us: those are databases on many machines, written mostly in Java, so the shares don't carry over. The mechanism does: nobody tries the path of a failure by hand. We test the death of the program between two steps, and the bank and the mail server answering wrongly. We don't test the converter failing, the database gone in mid-request, or a full disk.
Do: one table-driven test for each thing outside the program (database, converter, mail, bank, disk): it refuses, it hangs, it answers nonsense, it comes back. After each the state is whole, the person sees a true sentence, and the work goes on by itself. The linter refuses an ignored error and a "TODO" in a handler.
Confidence: high for the direction.

**A test that sometimes fails teaches people to ignore red.**
Source: Google's [testing blog](https://testing.googleblog.com/2016/05/flaky-tests-at-google-and-how-we.html), 2016: 1.5 % of runs were unreliable, and 84 % of the changes from green to red involved such a test. Software Engineering at Google, [chapter 11](https://abseil.io/resources/swe-book/html/ch11.html): from about 1 % on, tests lose their value. As a rough guide 80 % are narrow, 15 % join a few parts, 5 % go through everything. A share of covered lines is a poor goal.
For us: here sessions read the result, and a merge while CI is red [has happened before](../spec/development/git-and-ci.md). Our rule to repair or delete the same day is right. The tests in a browser are the likeliest to fail by chance.
Confidence: high.

What the [trial](trial-notes.md#the-answer) found fits: of eight harmful holes five showed in an expected file, in the browser or on the printed page, none on reading.

| Kind of test | Verdict | Why |
| --- | --- | --- |
| Reference numbers, the printed form | first of all | finds the fault residents pay for, in seconds |
| Isolation, with its proof that it can fail | keep whole | the one mistake that can't be taken back |
| Crash and repeat | keep, and widen to [failures outside](#which-tests-find-what-hurts) | see above |
| Two at once, a hundred rounds | keep for closing, units and the last administrator | the others need one round of two |
| Upgrade | keep, add [the long reader](#releasing) | the only test of a release before a release |
| Harmful files | keep | the one thing a stranger sends |
| Journeys | one for each way that ends in a paper, a payment or a lost customer, about eight in place of 17 | slow, and the likeliest to fail by chance. The rest is tested over HTTP |
| Stories of each component in each state | only for parts with behaviour of their own: table, day panel, fields, dialogs | a wrong button is seen, and costs nobody money |
| Motion: the same pixel, no text between old and new | by eye with the first page that has it, not in the gate | costs time in every run; the fault is small |
| Both layouts | [later](#written-for-a-larger-company) | nothing runs apart yet |
| Load | once | [not our problem](#load-is-not-the-problem) |
| **New:** the server as it is | `ready.sh` and the probe, after each release | configuration is in no test, and a common cause |
| **New:** the restore, from the kit alone | monthly | SRE: only a full restore proves that one can restore |

The verdicts on stories, journeys and motion are our judgement. No study we found measures them.

## The least, as a list

What `operations` has to demand before the first customer. All else can wait.

1. A backup every day and the log every 5 minutes, at another company, encrypted and locked.
2. The rescue kit, and a rehearsal that uses only the kit, on the spare machine.
3. One script that releases images and `deploy/` together and takes both back; migrations with a limit on waiting.
4. The probe, the daily check of the real data, and a service outside that hears of both.
5. Three loud alarms that reach a phone, each with its steps, and hours that somebody has agreed to.
6. No releases or updates from the 20th to the 27th.
7. After each accident half a page: what happened, what noticed it, which test or check it leaves behind. SRE, [chapter 15](https://sre.google/sre-book/postmortem-culture/), asks for it after any loss of data.

## Looked for and not found

- The provider's own report on October 2026: its pages asked us to prove that we are no robot.
- Whether GitHub's registry is reliably reachable from Russian servers. Try it on the test server for a month and count.
- A study of which tests pay off for a small team with one web application. The ones we found are about large companies or databases.
- How pgBackRest's own deleting and a lock on the storage get along. The first rehearsal shows it.
- What happens when LibreOffice dies in the middle of a file. We tried to provoke it and couldn't tell whether it had worked.
- When keepers really work in these days. We infer it from the law and the sample.

## Who can answer the rest

**The owner**

1. Who can be reached between 2:00 and 11:00 Moscow time from the 23rd to the 26th? If nobody: do we tell customers so? We recommend one person for these four days a month.
2. Is a second machine rented all the time, at another company? We recommend yes. Without it the promise is days, not 4 hours.
3. May a subscription that would run out from the 20th to the 27th go on until the 28th (D-23)? We recommend yes.
4. Who is the second person who can open the rescue kit?
5. May the measure of working time be a question to five keepers at first?

**A lawyer:** whether erased data may lie in backups for up to 60 days, blocked and never restored.

**The first keepers**

1. В какие дни месяца вы делаете журналы и до которого часа?
2. Что вы сделаете, если 25-го числа программа не откроется полдня?
3. Менялся ли когда-нибудь формат файлов на сайте, откуда вы их скачиваете?
