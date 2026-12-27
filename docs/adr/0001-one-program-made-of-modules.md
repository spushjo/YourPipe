# ADR-0001: One program made of modules, five of them

Status: Accepted, amended by [ADR-0007](0007-users-and-organisations.md): there is no customer any more, read "organisation"

Date: 2026-12-26

## Context

WTrain's backend is cut by technical layer. One feature touches a median of 5 packages, 15 of 19 features edited one route file, and no part can run on its own. Here several customers share an installation (D-01), sessions work unattended and in parallel (D-06), and parts must be able to become services later (D-07).

Three designs were judged by the [scenarios](../spec/system/scenarios.md). "Measured" means on the spike or on WTrain's history; the rest is reasoning.

| Scenario | WTrain's layers | One program of modules | Services from the first day |
| --- | --- | --- | --- |
| S-01 new file format | holds: a profile is data in any design | holds, measured | holds |
| S-02 new protocol | fails: driver, service, model and web packages change | holds: 1 module, measured | holds: 1 service |
| S-03 forgotten filter | fails: one database role sees every row | holds, measured | holds, if every service repeats the protection |
| S-04 late readings, crash | can hold, but nothing makes a feature do it | holds, measured | holds with the same outbox, and a network between |
| S-05 old journal | holds: stored bytes, in any design | holds, measured | holds |
| S-06 polling apart | fails: shared packages have to move first | holds: 0 files, measured | holds: it is apart already |
| S-07 two sessions, one night | fails: 505 of 946 pairs of WTrain's features change a common file | holds: 0 of 14 pairs conflict, measured | holds within a service; a changed contract needs two releases in order |
| S-08 limit | holds in one transaction | holds with a lock in one module, measured | the same lock, and a call that can fail between claim and use |
| S-09 heavy customer | fails: no queue, no turns | holds with one worker, measured: see below | holds best: own processor and memory |
| S-10 water | holds | holds, measured | holds |
| S-11 release while serving | one schema for all, changed by every feature | holds, measured | every pair of service versions has to fit, at every release |
| S-12 disputed value | one join | two requests, measured | two requests |

What each costs a small team whose code is written by agents:

- **Layers:** cheapest on the first day. Then every feature is spread over the program, and two sessions in one night collide.
- **Modules:** 824 lines of shared code in the spike (`backend/internal/platform`), a schema and a role per module, and the discipline that a call to another module is not a join.
- **Services:** the same shared code, and five deployments, five pipelines and five processes to start before an agent can try one screen. No scenario needs more than one part to run apart.

## Decision

One Go program and one PostgreSQL database, made of five modules in `backend/internal/modules/<name>`. A module owns its tables, its routes, its texts and its background work. Others reach it only as [ADR-0002](0002-contracts-and-events.md) says.

| Module | Owns | May call |
| --- | --- | --- |
| `accounts` | customers, organisations, buildings, people, roles, sessions, subscriptions and the units counted against them | nobody |
| `metering` | metering points, meters and their replacement, the list of quantities, every reading ever received, checks on readings | `accounts` |
| `ingestion` | device profiles, uploaded files, imports, connections, drivers | `accounts`, `metering` |
| `periods` | periods and the day they end, estimates, downtime, totals and averages, corrections, every rule that yields a reported number | `accounts`, `metering` |
| `journals` | suppliers and what their form requires of a building, templates, journals and their states, the exact files sent | `accounts`, `periods` |

Calls go only in these directions. News in the other direction travels as an event. `journals` computes no figure and `periods` knows no form.

This differs from the design we set out to test in two places:

1. **`periods` and `journals` are two modules, not one.** The spec's own list (the entries of the five modules in `.claude/skills/spec/documents.md`, as they were then) has 27 points that demand behaviour. With one module for both, 14 of them (52 %) lie in it; split, the largest module has 8 (30 %). Unattended runs never put two sessions into one module, so the largest share caps what a night can do at once: 1.9 against 3.4 sessions on average. The calls between the two are one: `periods.close`, which returns the frozen statement.
2. **Device profiles belong to `ingestion`, not to `metering`.** The code that follows a profile is there. In `metering`, every new option of a profile would change two modules.

## Measured

| Drill | WTrain | Spike |
| --- | --- | --- |
| Spread: units one feature touches | median 5, most 12 (19 features) | median 1, most 1 (6 features) |
| Central file: features that edited one route file | 15 of 19 | 0 of 6; there is none |
| Boundaries: imports past a contract, tables of another module | 7 of 8 services import the web layer; the user table is used by 5 services | 0 and 0 |
| Extraction: files changed outside `ingestion` when it runs apart | not possible | 0; either process survived the other being killed, and a half-done import finished by itself |
| Isolation: customer filter deleted from a query | one user per installation | another customer still gets "not found", also with the filter gone from every read query |

How far to trust them:

- The six features are small and were chosen by the author of the design, from the spec's list. Of the 27 points above, 4 need two modules (changed values of a known day, the origin of a value, a meter replaced inside a period, estimates on the form). `/backlog` cuts such a step into a feature for the contract and one that uses it, so the honest expectation is a median of 1 and a most of 2.
- S-09 holds only because imports run one at a time. While five customers had 500 to 650 files of three years each waiting, another customer's page took 10.6 to 11.2 ms at p95 in three runs, against 7.4 to 7.9 on an idle and quiet machine: about 1.4 times, where twice is allowed. With `ingestion` apart it was 14 ms in the one run made. With three workers it was 2.0 to 3.0 times in four runs, three of them above the mark. The upload of the other customer was accepted within 0.3 s in every run; 5 s are allowed. All this ran on one laptop that also held the database, and `make load-test` has to repeat it on the real server.

## Consequences

- A screen that shows data of two modules gets it from the module that owns its main subject, which asks the other through a contract, in one call for all rows.
- There are no foreign keys between modules. What others point to is archived, never deleted.
- A new arrow in the table above is an architecture change and needs an ADR.

## What would make us think again

- `slice_check.py spread` shows more than one feature in four touching two modules: the cut is wrong.
- One module holds more than half of the open features for two milestones: cut it.
- `ingestion` needs its own scaling: take it out ([how](../spec/system/architecture.md#taking-a-module-out)). That is planned for, not a change of mind.
