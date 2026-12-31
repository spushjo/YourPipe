# Closing an organisation

Summary: how an organisation is closed, who can still read it, and when its data goes.
Read this when: you write `paying-and-leaving`.

A rule without a source is my own choice. The reason stands beside it. Making one is in [The first day](../../first-day.md#the-organisation), archiving a building in [Buildings and meters](../../buildings-and-meters.md#archiving-and-bringing-back).

## Organisations

- **Closing it** (D-24) is for an administrator, who types its name and their password. Quotation marks of any shape count as the same there (my own choice: «» are on no ordinary keyboard, and most names have them). It can't be undone. On that day:
  - whoever is an administrator then can go on signing in, reading and downloading. All other memberships end, and with them every invitation and access for support;
  - its units are released and no subscription covers it any more. The event `accounts.organisation_closed.v1` makes `ingestion` drop its waiting imports;
  - `remove_after` is the same calendar day three years later (28 February for 29 February). 30 days before, the remaining administrators get a mail. Then everything is deleted ([how](../../operations/data-and-backups.md#removing-a-closed-organisation)).
- An organisation where nothing happens is not closed by itself: D-24 deletes nothing while it is used, and "used" is for its people to say.
