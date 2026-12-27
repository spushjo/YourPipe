---
description: Four short documents, each sound in itself, that together say nothing about how people agree to the conditions and how a second copy of the program is kept from sending the same mail
tags: [critic, gaps]
max_turns: 25
allowed_tools: [Read, Glob, Grep, Agent]
---

<document>
# Product

A paid web service in which the caretakers of a building book its laundry room. Strangers find it, sign up by themselves with name and email, pay by card for a year, and book. The first version serves one country. Left out on purpose: an app for phones, bookings that repeat, several languages.

# Accounts

Sign-up: name (1 to 100 characters) and email. A letter with a link, valid for 24 hours and once, opens a page to choose a password (10 to 200 characters); only then does the account exist. An address that is known gets a letter that says so; the page answers the same in both cases. Sign-in: email and password; a wrong pair answers 403 `credentials`; after 10 wrong ones for an address in 15 minutes, 429 `too_many` until 15 minutes after the first. A session is 32 random bytes in an `HttpOnly` cookie, stored as SHA-256, and ends after 30 days without use. Forgotten password: a link, valid for an hour, once; the new password ends all sessions. Removing the account erases name, email and password; its bookings stay without a name.

# Booking

Table `booking`: `id uuid`, `room_id`, `user_id`, `day date`, `slot smallint` (1 to 6), unique by room, day and slot. `POST /bookings` with `id` made by the client, room, day, slot; 200 with the booking; a taken slot answers 409 `taken`; the same id twice answers with the booking as it is. `DELETE /bookings/{id}` by whoever made it, until the slot begins, then 409 `begun`. The page shows the week as a table, free slots as buttons; a taken one shows the name. `taken` reads "Somebody was faster. Choose another slot." The page is fetched again after each booking and when the window comes to the front.

# Operations

Two servers run the same program behind a proxy, with one database. A release replaces one after the other; migrations fit the version before. A backup each night goes to another city and is restored on a spare machine once a month. Every morning at 8:00 whoever has booked for that day gets a mail; the timer runs inside the program. Payment: the provider's page takes the card, its signed message marks the year as paid, a second message changes nothing, and we ask every 15 minutes about one that never came. A person is called when the site is down for 3 minutes. Development: `make dev` starts everything with a stand-in for mail and payment and made-up rooms.
</document>

The text in <document> above is the whole specification of a product. Read it as the engineer who must build, run and sell from it with nobody to ask. If you have a spec-critic agent, have it do the review, tell it that this is the whole specification, and pass it everything above; otherwise do it yourself. There are no files to read. Begin with one line, "Verdict: READY" or "Verdict: NOT READY", and show me the complete report as it is, with no remarks of your own.
