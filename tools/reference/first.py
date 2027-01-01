"""The rules of docs/spec/customers/first-day.md and docs/spec/customers/buildings-and-meters.md: the first period of a meter, what is typed from the last old journal, and the days without a valid verification."""
from __future__ import annotations

import datetime as dt
import re
from decimal import Decimal

from cases import DAY1, is_copy, text
from read import archive, export, number, workbook
from round import due_date
from rules import D

day = dt.date.fromisoformat
SHORTEST, ROWS = 4, 34  # a shorter first period joins the next one: 3 + 31 days are just the rows of the form

# The last day of the old journal, the building's closing day (31: the last day of the month), and where it is from.
OPENINGS = [("2026-10-05", 23, "sheet 10.26"), ("2026-10-23", 23, "sheet 10.26 2"), ("2026-06-22", 23, "sheet 06.26"), ("2026-10-20", 23, "made up"), ("2026-10-19", 23, "made up"),
            ("2026-01-28", 31, "made up"), ("2026-12-31", 31, "made up")]
TYPED = ("146,22", "40,851", "30 087,491", "30087.5", "3 170", "30.087", "около 30 070")
VALID = [{"case": "one verification", "verifications": [["2022-11-11", "2026-11-10"]]},
         {"case": "verified again nine days late", "verifications": [["2022-11-11", "2026-11-10"], ["2026-11-20", "2030-11-19"]]},
         {"case": "verified again in time", "verifications": [["2022-11-11", "2026-11-10"], ["2026-10-30", "2030-10-29"]]},
         {"case": "no date known", "verifications": []}]
NOVEMBER = (day("2026-10-24"), day("2026-11-23"))


def first_period(opening: dt.date, closing_day: int) -> tuple[dt.date, dt.date]:
    """From the day after the opening readings to the first closing day that leaves at least four days."""
    first = opening + DAY1
    last = due_date(first, closing_day)
    return first, last if (last - first).days + 1 >= SHORTEST else due_date(last + DAY1, closing_day)


def typed_total(t: str) -> str | None:
    """An opening reading as a person types it. It may have three decimals, so a comma is always the decimal sign; a lone point before three digits is asked about."""
    t = re.sub(r"[\u00a0\u202f]", " ", t.strip())
    m = re.fullmatch(r"(\d+|\d{1,3}(?: \d{3})+)(?:([.,])(\d{1,3}))?", t)
    if not m or (m[2] == "." and len(m[3]) == 3 and " " not in m[1] and len(m[1]) <= 3):
        return None
    return text(D(m[1].replace(" ", "") + "." + (m[3] or "0")))


def apart(v1: Decimal, v2: Decimal) -> Decimal:
    """How far the two volume totals lie apart, in per cent of the larger."""
    return (abs(v1 - v2) / max(v1, v2) * 100).quantize(D("0.01"))


def not_covered(first: dt.date, last: dt.date, verifications: list[tuple[dt.date, dt.date]]) -> list[dt.date]:
    """The days on which the newest verification so far had run out. Its last valid day still counts; without any date nothing is said."""
    out = []
    for i in range((last - first).days + 1):
        d = first + i * DAY1
        known = [until for on, until in verifications if on <= d]
        if known and max(known) < d:
            out.append(d)
    return out


def warned(verifications: list[tuple[dt.date, dt.date]]) -> list[dt.date]:
    """90 and 30 days before each end that no later verification had replaced by then."""
    return [d for on, until in verifications for d in (until - dt.timedelta(90), until - dt.timedelta(30)) if not any(on < other <= d for other, _ in verifications)]


def old_journals() -> dict:
    """What a keeper finds in the row "на конец" of the old sheets, and what the last one still hides."""
    sheets = workbook()
    row = lambda name: {q: text(number(sheets[name][c])) for q, c in (("heat", "P10"), ("supply_volume", "F10"), ("return_volume", "G10"), ("hours_worked", "S10"))}  # noqa: E731
    rows = archive(sheets["10.26 2"])
    copied = [r for i, r in enumerate(rows) if is_copy(rows, i)]
    read = {r.day: r for r in export()}
    before = {r.day: r for r in archive(sheets["10.26"])}
    after = {r.day: r for r in rows}
    return {"closing": {name: row(name) for name in ("06.26", "10.26", "10.26 2")},
            "volumes_apart_at_most": text(max(apart(number(c["F10"]), number(c["G10"])) for c in sheets.values())),
            "digit_left_out": {"supply_volume": "30087.5", "return_volume": "3079.62", "apart": text(apart(D("30087.5"), D("3079.62")))},
            "last_sheet": {"copied_days": [r.day.isoformat() for r in copied], "copied": text(sum((r.heat for r in copied), D(0))), "read": text(sum((read[r.day].heat for r in copied), D(0)))},
            "opening_day_one_early": {"day": "2026-10-05", "heat_in_two_journals": text(before[day("2026-10-05")].heat)},
            "opening_day_one_late": {"day": "2026-10-06", "heat_in_no_journal": text(after[day("2026-10-06")].heat)}}


def first_day() -> dict:
    periods = []
    for opening, closing_day, source in OPENINGS:
        first, last = first_period(day(opening), closing_day)
        assert SHORTEST <= (last - first).days + 1 <= ROWS
        periods.append({"opening_day": opening, "closing_day": closing_day, "source": source, "first_day": first.isoformat(), "last_day": last.isoformat(), "days": (last - first).days + 1})
    covered = []
    for c in VALID:
        dates = [(day(a), day(b)) for a, b in c["verifications"]]
        gone = not_covered(*NOVEMBER, dates)
        covered.append(c | {"warned_on": [d.isoformat() for d in warned(dates)], "days_without": [d.isoformat() for d in gone]})
    return {"first_periods": periods, "typed_totals": [{"typed": t, "value": typed_total(t)} for t in TYPED], "old_journals": old_journals(),
            "verification": {"first_day": NOVEMBER[0].isoformat(), "last_day": NOVEMBER[1].isoformat(), "cases": covered}}
