"""The rules of docs/spec/pages/working-pages.md for figures and dates: what a field makes of what is typed, and how a page writes a value. All cases are made up."""
from __future__ import annotations

import datetime as dt
import re

from rules import D, rounded

NUMBERS = ("2,81", "2.81", "30 087,5", "30087.50", "1.292,3", "1,292", "1 29,2", "2,8l", "")
DAYS = ("23.10.2026", "1.10.26", "11.05.2026", "11/5/2026", "31.11.2026", "23.10")
VALUES = ("2.81", "30087.5", "1.005", "-50.16", "-0.004", "0", None)
SPANS = (("2026-10-24", "2026-11-23"), ("2026-10-06", "2026-10-23"), ("2026-12-24", "2027-01-23"))
SPACE, MINUS, DASH = "\u00a0", "\u2212", "\u2013"


def typed_number(text: str) -> str | None:
    """A reading as a person types it, as a plain decimal. None: the field asks and nothing is saved."""
    t = re.sub(r"[\u00a0\u202f]", " ", text.strip())
    if "." in t and "," in t:  # both signs: the one further left can only separate thousands
        thousands = min(".,", key=t.index)
        t = t.replace(thousands, " ")
    m = re.fullmatch(r"(\d+|\d{1,3}(?: \d{3})+)(?:[.,](\d{1,2}))?", t)
    return f"{D(m[1].replace(' ', '') + '.' + (m[2] or '0')):.2f}" if m else None


def typed_day(text: str) -> str | None:
    """Day first, with points. With slashes the meter's files write the month first, so such a date is asked about."""
    m = re.fullmatch(r"(\d{1,2})\.(\d{1,2})\.(\d{2}|\d{4})", text.strip())
    try:
        return dt.date(int(m[3]) % 100 + 2000 if len(m[3]) == 2 else int(m[3]), int(m[2]), int(m[1])).isoformat() if m else None
    except ValueError:
        return None


def shown(value: str | None) -> str | None:
    """The digits of a value on a page. None: the page says in words that there is no value."""
    if value is None:
        return None
    x = rounded(D(value))
    return (MINUS if x < 0 else "") + f"{abs(x):,.2f}".replace(",", SPACE).replace(".", ",")


def span(first: str, last: str) -> str:
    a, b = dt.date.fromisoformat(first), dt.date.fromisoformat(last)
    return f"{a:%d.%m}{'' if a.year == b.year else f'.{a.year}'}{DASH}{b:%d.%m.%Y}"


def screen() -> dict:
    return {"typed_numbers": [{"typed": t, "value": typed_number(t)} for t in NUMBERS], "typed_days": [{"typed": t, "day": typed_day(t)} for t in DAYS],
            "shown_numbers": [{"value": v, "shown": shown(v)} for v in VALUES], "shown_periods": [{"first_day": a, "last_day": b, "shown": span(a, b)} for a, b in SPANS]}
