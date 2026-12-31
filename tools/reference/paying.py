"""The rules of docs/spec/paying-and-leaving.md: when a trial and a subscription end, from which day to which a term runs, what is charged and given back, and which INN is one."""
from __future__ import annotations

import calendar
import datetime as dt
from math import ceil

from cases import DAY1, text
from rules import D, rounded

day = dt.date.fromisoformat
MONTH, YEAR = D(150), D(1530)  # D-28
AFTER, TRIAL = 14, 75  # days that everything goes on after the paid date (D-23); the longest trial (D-26)
INVOICE_FROM = D(5000)  # D-27


def works_until(paid: dt.date) -> dt.date:
    """The last day on which everything works. Reading only never begins from the 20th to the 27th, but on the 28th."""
    last = paid + dt.timedelta(AFTER)
    begins = last + DAY1
    return begins.replace(day=27) if 20 <= begins.day <= 27 else last


def trial_ends(start: dt.date, journals: list[tuple[dt.date, str]]) -> dt.date:
    """The day on which a journal of a second month is made, at the latest 75 days after the first day. `journals`: the day each was made, and its month."""
    longest = start + dt.timedelta(TRIAL)
    months: set[str] = set()
    for made, month in sorted(journals):
        months.add(month)
        if len(months) == 2:
            return min(made, longest)
    return longest


def month_later(first: dt.date, months: int, anchor: int) -> dt.date:
    y, m = divmod(first.month - 1 + months, 12)
    return dt.date(first.year + y, m + 1, min(anchor, calendar.monthrange(first.year + y, m + 1)[1]))


def term(first: dt.date, months: int, anchor: int | None = None) -> tuple[dt.date, dt.date]:
    return first, month_later(first, months, anchor or first.day) - DAY1


def begins(paid_on: dt.date, before: dt.date | None) -> dt.date:
    """The first day of a term: after the last paid or trial day while everything still works, otherwise the day of the payment."""
    return before + DAY1 if before and paid_on <= works_until(before) else paid_on


def share(price: D, units: int, first: dt.date, last: dt.date, since: dt.date) -> D:
    """The price of these units from `since` to the end of the term, that day included."""
    return rounded(price * units * ((last - since).days + 1) / ((last - first).days + 1))


def inn(t: str) -> str | None:
    """`company`, `sole trader`, or nothing if the check digits are wrong. Zeros alone would pass them."""
    if not t.isdecimal() or len(t) not in (10, 12) or not int(t):
        return None
    weights = [3, 7, 2, 4, 10, 3, 5, 9, 4, 6, 8]
    check = lambda n: sum(int(c) * w for c, w in zip(t, weights[-n:])) % 11 % 10  # noqa: E731
    good = [check(9) == int(t[9])] if len(t) == 10 else [check(10) == int(t[10]), check(11) == int(t[11])]
    return ("company" if len(t) == 10 else "sole trader") if all(good) else None


TRIALS = [("October and November are made", "2026-10-01", [("2026-10-24", "2026-10"), ("2026-11-24", "2026-11")]),
          ("October is split, two journals on one day", "2026-10-01", [("2026-10-24", "2026-10"), ("2026-10-24", "2026-10"), ("2026-11-24", "2026-11")]),
          ("October is corrected before November is made", "2026-10-01", [("2026-10-24", "2026-10"), ("2026-11-24", "2026-10"), ("2026-11-25", "2026-11")]),
          ("only October is made", "2026-10-01", [("2026-10-24", "2026-10")])]
PAID_UNTIL = ["2026-10-04", "2026-10-05", "2026-10-11", "2026-10-13", "2026-12-31"]
TERMS = [("in the trial, which ends on 24.11.2026", "2026-11-10", "2026-11-24", 12), ("paid until 11.10.2026, everything still works", "2026-10-26", "2026-10-11", 1),
         ("paid until 11.10.2026, reading only", "2026-10-28", "2026-10-11", 1), ("the first payment of all", "2027-01-31", None, 1)]
INNS = ["7707329152", "7707329125", "500100732259", "500100732295", "0000000000", "770732915"]


def paying() -> dict:
    y0, y1 = term(day("2027-01-01"), 12)
    m0, m1 = term(day("2027-06-01"), 1)
    left = lambda since, last: (last - since).days + 1  # noqa: E731
    more, gone, later = day("2027-06-15"), y0 + dt.timedelta(100), day("2027-09-01")
    trials = []
    for about, start, made in TRIALS:
        last = trial_ends(day(start), [(day(a), b) for a, b in made])
        trials.append({"about": about, "first_day": start, "journals": [{"made": a, "month": b} for a, b in made], "last_day": last.isoformat(), "works_until": works_until(last).isoformat()})
    terms = []
    for about, paid_on, before, months in TERMS:
        first, last = term(begins(day(paid_on), before and day(before)), months)
        terms.append({"about": about, "paid_on": paid_on, "length": "year" if months == 12 else "month", "first_day": first.isoformat(), "last_day": last.isoformat()})
    first, last = term(day("2027-02-28"), 1, anchor=31)
    terms.append({"about": "its renewal", "paid_on": "2027-02-27", "length": "month", "first_day": first.isoformat(), "last_day": last.isoformat()})
    fewest = lambda price: ceil(INVOICE_FROM / price)  # noqa: E731
    return {"trials": trials, "works_until": [{"paid_until": p, "works_until": works_until(day(p)).isoformat()} for p in PAID_UNTIL], "terms": terms,
            "charged": {"price_month": text(MONTH), "price_year": text(YEAR), "ten_for_a_year": text(YEAR * 10),
                        "one_more": {"day": more.isoformat(), "days_left": left(more, y1), "days": left(y0, y1), "amount": text(share(YEAR, 1, y0, y1, more))},
                        "last_day_of_june": text(share(MONTH, 1, m0, m1, m1)), "three_from_the_first_of_june": text(share(MONTH, 3, m0, m1, m0))},
            "returned": {"after_100_days": {"last_day": (gone - DAY1).isoformat(), "days_left": left(gone, y1), "amount": text(share(YEAR, 10, y0, y1, gone))},
                         "with_one_more": {"last_day": (later - DAY1).isoformat(), "days_left": left(later, y1), "of_the_ten": text(share(YEAR, 10, y0, y1, later)), "of_the_eleventh": text(share(YEAR, 1, y0, y1, later))}},
            "invoice_from": {"month": {"units": fewest(MONTH), "amount": text(MONTH * fewest(MONTH))}, "year": {"units": fewest(YEAR), "amount": text(YEAR * fewest(YEAR))}},
            "inn": [{"typed": t, "is": inn(t)} for t in INNS]}
