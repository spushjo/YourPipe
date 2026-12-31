# Organisations and buildings

Summary: how an organisation is made and closed, and how buildings are added, changed, archived and restored.
Read this when: you make, change or close an organisation, or add or archive a building.

A rule without a source is my own choice. The reason stands beside it. Who may do what, members, support and a building that changes hands are in [Access](../../access.md).

## Organisations

- Any user creates one: name (1 to 200 characters, printed at the top of the journal) and time zone, proposed from the browser. They become its first administrator. It joins the subscription of its creator; if they have none, their trial starts ([rule](subscription.md#the-trial)). If their subscription has [lapsed](subscription.md#what-a-lapsed-subscription-stops), which after a trial is 14 days after its last day, the answer is `accounts.subscription_lapsed`.
- An administrator changes the name and the time zone. Journals that exist keep the old name.
- **Closing it** (D-24) is for an administrator, who types its name and their password. Quotation marks of any shape count as the same there (my own choice: «» are on no ordinary keyboard, and most names have them). It can't be undone. On that day:
  - whoever is an administrator then can go on signing in, reading and downloading. All other memberships end, and with them every invitation and access for support;
  - its units are released and no subscription covers it any more. The event `accounts.organisation_closed.v1` makes `ingestion` drop its waiting imports;
  - `remove_after` is the same calendar day three years later (28 February for 29 February). 30 days before, the remaining administrators get a mail. Then everything is deleted ([how](../../operations/data-and-backups.md#removing-a-closed-organisation)).
- An organisation where nothing happens is not closed by itself: D-24 deletes nothing while it is used, and "used" is for its people to say.

## Buildings

- An administrator adds one with an address (1 to 300 characters) and, if they like, a name. The last day of its periods is asked on the same page and belongs to `periods`; supplier and contract data belong to `journals`. The interface sends these as separate requests, and a building without them is complete: the page says what is missing.
- Two buildings of an organisation may not have the same address, archived ones included: `accounts.address_taken`. Whoever wants that one back restores it. Letters' case and repeated spaces don't count.
- Changing the address changes no journal that exists.
- **Archiving** (D-23): the building and its metering points stop counting at once, and it leaves the overview. Its readings and journals can be read. Nothing in it can be changed, a file for its meters waits with `accounts.building_archived`, and an open correction stays open. The event `accounts.building_archived.v1` tells the others.
- **Restoring** claims a unit for the building and for each point that was released with it; if they don't all fit, the answer is `accounts.unit_limit` and nothing is restored. Periods are made up to today. After a long pause the keeper usually records new opening readings, so that the pause is a gap ([Replacing or resetting a meter](../../hard-months.md#a-meter-that-is-replaced-or-reset)).
- The same address may exist in two organisations.
