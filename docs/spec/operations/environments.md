# Environments

Summary: what runs where and with which stand-ins, how one gets a filled product on one's own machine, and the test server.
Read this when: you set up a machine, need data to look at, or change `deploy/`.

A rule without a source is my own choice. It is made for a small team with one server and 30 to 300 buildings at first ([evidence](../../discovery/evidence.md#what-the-owner-told-us)).

## The five environments

| Environment | Where | Data | For |
| --- | --- | --- | --- |
| development | a developer's or session's machine: `make db`, `make dev` | made up, and the sample files | building |
| CI | GitHub Actions, `make verify` | made up, and the sample files | every pull request |
| test server | a small server in Russia, always on | made up, and the sample files | the owner looks at what was built, and a release is tried ([more](#the-test-server)) |
| rehearsal | a small server in Russia, switched on when needed | restored backups for one day, then deleted | restoring, and trying a release on real sizes |
| production | one server in Russia | customers' data | customers |

Production is one machine with Docker and `deploy/compose.yaml`: Caddy, the program, PostgreSQL and the PDF converter. 4 processors, 8 GB of memory and 200 GB of disk are enough for some thousand metering points: the largest consumer is files, about 2.4 GB a year for 1 000 points ([ADR-0005](../../adr/0005-storage-and-migrations.md#alternatives-with-the-measurement-that-decided)), and an export needs that space a second time for a week. PostgreSQL and the program are reachable from inside only; from outside only ports 80 and 443 answer, and SSH with keys.

## What runs where

| | Development | Test server | Rehearsal | Production |
| --- | --- | --- | --- | --- |
| Address | `localhost` | its own, protected by one password for everybody who may look | none from outside | the site |
| Program and pages | from the working copy | the images of a commit on `main` | the images of production | the images of a commit on `main` |
| Database, PDF | `deploy/compose.dev.yaml` | in `compose.yaml` | a restored backup | in `compose.yaml` |
| Mail, card payment | stand-ins | stand-ins | none (`-quiet`) | the real ones |
| Data | made up, the sample | made up, the sample | customers', for one day | customers' |
| Search engines | - | `SITE_INDEXED=no` | - | `SITE_INDEXED=yes` |

## Stand-ins

`backend/cmd/standins` is one small program with the stand-ins that the [tests](../development/testing.md#kinds-of-tests) use, so there is one of each and no further product to run. It speaks SMTP and T-Bank's requests, and has a page: all mails with their links, and all payments with the buttons "paid", "refused" and "no answer". It listens on `:8090`; the setting `STANDINS_URL` is the address under which a browser finds this page, and the one it gives as the bank's. It is in an image of its own, `standins`, which CI builds beside the two others; the image of the program doesn't contain it.

## A filled product on one's own machine

`make dev` starts everything with an empty database. `make sample` then brings the [sample as a customer](../development/test-cases.md#the-sample-as-a-customer) over HTTP, by the same code as the tests, and reads the links of the mails from the stand-in. It prints the addresses and passwords of four users: administrator, keeper, viewer, platform administrator. On a database that has the sample already it says so and changes nothing. `make sample BUILDINGS=300` adds an organisation with 300 made-up buildings.

The clock is the real one, so the months after the sample are there, open and without readings. So that the subscription doesn't end with the trial, the platform administrator of the sample sets four made-up prices and enters a term of a year by invoice.

## The test server

The owner's answer of 27 December 2026 ([pull request #12](https://github.com/spushjo/YourPipe/pull/12)): one small server in Russia, always on from the first milestone.

- 2 processors, 4 GB of memory, 40 GB of disk. `deploy/compose.yaml` with `deploy/compose.test.yaml` over it, which adds the stand-ins and, for Caddy, `deploy/test.caddy`: the password in front of every address (`/healthz` aside), and `/stand-ins/*`, which leads to the page of the stand-ins (`STANDINS_URL`). So whoever has the password can open every mailed link there. All people on this server are made up. In production there is neither the file nor the image, and the address answers 404.
- **No customer's data, no real card, no real mail** (the same answer). The sample's files are the exception D-15 allows inside the studio; nobody outside gets the password.
- A person releases to it with `deploy/release.sh <commit>`, the same script as for production, and always before production. That is also how the script itself is tried.
- It has no backup, and neither the release script nor `server -check` asks for one, because `SITE_INDEXED` is `no` there.
- **The sample comes from outside.** No image holds a customer's file. `deploy/reset-test.sh` on the server empties the database and starts the program again; it refuses to run where `SITE_INDEXED` is `yes`. Then a person starts `make sample URL=https://…` in a working copy of the repository. It asks for the server's password, does everything over HTTP, and reads the links under `/stand-ins/`. Once its users exist it names the one command that has to run on the server, `server -platform-administrator …`, and goes on after Enter.
- `SIGN_UP` is `open` there: the password is in front of it.
- `server -check` runs there too and sends its findings by day only.
