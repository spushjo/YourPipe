# The launch

Summary: what has to be true before the first real person and before the first customer, who sees to it, and how we find out whether the product does what it is for.
Read this when: you prepare the launch, write `deploy/ready.sh`, or build what counts the measures.
Status: waiting for Q-08, Q-42, Q-43, Q-44

## Purpose

**The problem.** [The law](../../research/accounts-and-law.md#before-the-first-real-person) counts from the first real person, not from the launch, and a late notice costs 100 000 to 300 000 ₽.

**Whose job.** The owner's. They want to open the doors once, without a fine, a page the bank rejects, or a first customer whose data nobody could restore. And a quarter later they want to know whether it was worth it.

It belongs to [Running the platform](running.md).

**One rule runs through all of it: a script checks what it can see and asks a person for the rest.** `deploy/ready.sh <address>` prints both lists with what is still open. Until nothing is, `SIGN_UP` holds [named addresses only](../customers/first-day.md#signing-up). Setting it to `open` is the launch.

## Before the first real person

That is anybody whose name isn't made up: also a keeper who tries the product for us. [The law](../../research/accounts-and-law.md#before-the-first-real-person) counts from there, not from the launch, and a late notice costs 100 000 to 300 000 ₽.

| What | Who |
| --- | --- |
| The notice to Roskomnadzor, sent | owner |
| A person responsible for personal data, internal rules, the assessment of harm, the level of protection with its threats, the list of who may see data | owner, lawyer |
| Hosting, spare server, backup and mail are in Russia (D-24), each under a contract that binds them to protect the data | owner |
| Consent, policy and offer from the lawyer, none a draft (Q-42) | owner, lawyer |
| [Address and seller](../pages/public-site.md#addresses) on the site | owner |
| [Backups, the kit, and one rehearsal](recovery.md#backups) that used only the kit | session, both who can open it |
| The [three loud alarms](running.md#alarms) have rung a real phone, and somebody has agreed to answer it (Q-44) | owner, session |
| The [letters for a leak](recovery.md#when-data-has-leaked), prepared | owner, lawyer |
| All [headers, limits and settings](installation.md), seen by the script on the real address | session |

## Before the first customer

| What | Who |
| --- | --- |
| Tax system, VAT and documents (Q-43); the bank's contract, for which [the public pages have to be up](../pages/public-site.md#build-order); one real payment, its receipt, and the money given back | owner, accountant |
| Prices for a building, by the month and by the year (D-28) | owner |
| Name and domain, and the right to a look that follows DTF's (D-09, a default) | owner |
| Mail arrives at Яндекс, Mail.ru and Gmail and not in the spam | owner, session |
| Every address of the sitemap answers, `http` and `www.` lead on, the site is known to Яндекс Вебмастер and Google Search Console | session, owner |
| Heavy organisations beside an ordinary one, [on the real server](installation.md#good-when) | session |
| One keeper has made October and November with it from their own files, while we watched (D-56) | owner |

## Whether it succeeds

| Measure | Before | Aim |
| --- | --- | --- |
| Estimated days without a mark | 19 days in 13 sheets, 7.0 % of the heat ([E-01](../../discovery/evidence.md#what-is-wrong-in-the-journal)) | none |
| Estimated days not settled in the journal after | 17 of 17 | none whose readings had arrived by then |
| Journals with a wrong mean | 12 of 13 sheets (E-03) | none: the [reference](../development/test-cases.md#where-expected-numbers-come-from), in every release |
| Working time for a building and month | 4 minutes on average, up to 10, by the owner's estimate | the median not above 4, the settlement included |
| Sent journals that the supplier returns | not known (Q-08) | after a year at most half of the first full quarter |
| Where customers come from | none yet | no aim; sign-ups by the [page they began on](../pages/public-site.md#what-we-measure), trials and first payments in total |

- `LAUNCH-01` **Working time is the hard one.** By hand, four minutes buy one journal with errors. If it takes longer here, people go back to Excel.
- `LAUNCH-02` **It must be asked, not counted** (D-56): five keepers after their second month, how long they needed for all their buildings and what held them up. If their answers differ widely, counting it in the product comes back.
- `LAUNCH-03` **The others are counted by a command on the server**, by month, over all organisations. It must print numbers and never the name of a company, a building or a person.
- `LAUNCH-04` A journal counts in the month its period ends in, and is counted anew each time, because journals are sent and returned late.
- `LAUNCH-05` **Nothing may lead from a trial or a payment to the page where the sign-up began** (owner, 2 January 2027): it would say whose sign-up it was, which `SITE-13` doesn't store. So we see which page brings people, and not which one brings customers who pay.

## Good when

| What a person can tell us | Until then, a session checks |
| --- | --- |
| The owner sees on one page what is missing, and who has to do it | `ready.sh` against a server with one wrong header, `SITE_INDEXED=no` and a draft: it names all three |
| A stranger can't get in a day too early | with a row open, an address that isn't named is refused |
| The figures of the measures can be believed | the 13 periods of the sample and [October with two estimated days](../journal/month.md#the-journey) through the product: 2 estimated days, none without a mark; then one mark is missing in a copy of the sheet, and the command says 1 |

## Open questions

Whether the five keepers will be there after two months, and what they compare with: nobody has timed Excel, the 4 minutes are an estimate.
