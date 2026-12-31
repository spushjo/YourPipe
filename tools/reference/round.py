"""The rules of docs/spec/journal/many-buildings.md: which group a period is in, what an upload leaves missing, which of two files counts, and on which mornings a mail names a journal. All cases are made up."""
from __future__ import annotations

import datetime as dt
from collections import Counter

day = dt.date.fromisoformat
TODAY = day("2026-10-24")
OCTOBER = {"month": "2026-10", "first_day": "2026-09-24", "last_day": "2026-10-23"}
FIRST = OCTOBER | {"last_day": "2026-10-05"}
SECOND = OCTOBER | {"first_day": "2026-10-06"}

# What is said of a period only where it differs from: open, read to its end, nothing asked.
PERIODS = [
    ("ул. Зелёная, 1", "every day is read", OCTOBER, {"last_read": "2026-10-23"}),
    ("ул. Зелёная, 3", "read up to the 21st", OCTOBER, {"last_read": "2026-10-21"}),
    ("ул. Зелёная, 5", "read up to the 19th", OCTOBER, {"last_read": "2026-10-19"}),
    ("ул. Зелёная, 7", "read up to the 18th", OCTOBER, {"last_read": "2026-10-18"}),
    ("ул. Зелёная, 9", "read up to the 18th, and a check asks about the 10th", OCTOBER, {"last_read": "2026-10-18", "asks": True}),
    ("ул. Зелёная, 11", "read up to 3 October, and the supplier's figure is entered", OCTOBER, {"last_read": "2026-10-03", "supplier_heat": True}),
    ("ул. Кирова, 2", "read up to the 21st, and a check asks about the 10th", OCTOBER, {"last_read": "2026-10-21", "asks": True}),
    ("ул. Кирова, 4", "every day is read except the 12th, which is estimated", OCTOBER, {"last_read": "2026-10-23", "inside": 1}),
    ("ул. Кирова, 6", "September: returned by the supplier", {"month": "2026-09", "first_day": "2026-08-24", "last_day": "2026-09-23"}, {"last_read": "2026-09-23", "journal": "returned"}),
    ("ул. Кирова, 6", "October of the same meter: every day is read", OCTOBER, {"last_read": "2026-10-23", "before_open": True}),
    ("ул. Речная, 1", "closed, the journal is made", OCTOBER, {"last_read": "2026-10-23", "journal": "made"}),
    ("ул. Речная, 3", "sent with two estimated days, whose readings have come since", OCTOBER, {"last_read": "2026-10-23", "journal": "sent"}),
    ("ул. Речная, 5", "sent, then a file with another value for the 10th", OCTOBER, {"last_read": "2026-10-23", "journal": "sent", "differs": True}),
    ("ул. Речная, 7", "split: the first part is sent", FIRST, {"last_read": "2026-10-05", "journal": "sent"}),
    ("ул. Речная, 7", "split: the second part is read up to the 21st", SECOND, {"last_read": "2026-10-21"}),
    ("ул. Лесная, 2", "ends on the 28th, read up to the 23rd", {"month": "2026-10", "first_day": "2026-09-29", "last_day": "2026-10-28"}, {"last_read": "2026-10-23"}),
    ("ул. Лесная, 4", "ends on the 28th, and a check asks about the 10th", {"month": "2026-10", "first_day": "2026-09-29", "last_day": "2026-10-28"}, {"last_read": "2026-10-23", "asks": True}),
    ("ул. Лесная, 6", "read by hand, the last time on 21 October", OCTOBER, {"last_read": "2026-10-21", "by_hand": True}),
    ("ул. Лесная, 8", "read by hand on 24 October", OCTOBER, {"last_read": "2026-10-24", "by_hand": True}),
    ("ул. Лесная, 10", "no file has come", OCTOBER, {"last_read": None}),
]
WITHOUT_PERIOD = ["ул. Лесная, 12"]  # the meter was taken away on 20 September, the next one isn't there yet


def group(p: dict, today: dt.date) -> str:
    """The first group that fits."""
    last, read = day(p["last_day"]), day(p["last_read"]) if p["last_read"] else dt.date.min
    if p.get("journal"):
        if p.get("differs") or p["journal"] in ("returned", "failed"):
            return "decide"
        return "done" if p["journal"] in ("sent", "accepted") else "send"
    if last > today:
        return "decide" if p.get("asks") else "running"
    comes = last if p.get("by_hand") else max(last - dt.timedelta(4), day(p["first_day"]))
    if read < comes and not p.get("supplier_heat"):
        return "wait"
    return "decide" if p.get("asks") else "earlier" if p.get("before_open") else "close"


WORST = ["nothing_read", "ends_early", "days_missing_inside", "complete", "running", "needs_no_file"]


def readings(p: dict, today: dt.date) -> str:
    """What the readings of one period still lack. The last day is in a meter's archive only when it is over."""
    last = day(p["last_day"])
    if p.get("journal") or p.get("supplier_heat"):
        return "needs_no_file"
    if last > today:
        return "running"
    if p["last_read"] is None or day(p["last_read"]) < day(p["first_day"]):
        return "nothing_read"
    if day(p["last_read"]) < min(last, today - dt.timedelta(1)):
        return "ends_early"
    return "days_missing_inside" if p.get("inside") else "complete"


def after_upload(rows: list[dict], today: dt.date) -> dict[str, int]:
    """Every building once, with the worst of its periods."""
    each: dict[str, str] = {}
    for r in rows:
        each[r["building"]] = min(each.get(r["building"], "needs_no_file"), r["readings"], key=WORST.index)
    found = Counter(each.values())
    return {"buildings": len(each) + len(WITHOUT_PERIOD)} | {k: found[k] for k in WORST} | {"without_period": len(WITHOUT_PERIOD)}


def due_date(last: dt.date, due_day: int) -> dt.date:
    """The first due day on or after the period's last day. A month without such a day has its last one instead."""
    def in_month(y: int, m: int) -> dt.date:
        end = (dt.date(y + m // 12, m % 12 + 1, 1) - dt.timedelta(1)).day
        return dt.date(y, m, min(due_day, end))
    this = in_month(last.year, last.month)
    return this if this >= last else in_month(last.year + last.month // 12, last.month % 12 + 1)


def workday_before(d: dt.date) -> dt.date:
    return d - dt.timedelta(max(0, d.weekday() - 4))


def mornings(last: dt.date, due: dt.date) -> list[dt.date]:
    """Two days before the due date and on it; from a weekend back to its Friday; never before the period can be closed."""
    return sorted({max(last, workday_before(due - dt.timedelta(2))), max(last, workday_before(due))})


ENDS = [("2026-10-23", 26), ("2026-11-23", 26), ("2026-12-23", 26), ("2026-10-05", 26), ("2026-10-23", 25), ("2026-10-23", 23), ("2026-10-23", 5), ("2027-02-28", 31)]

# Two files of one meter: which one counts for 21 October. "asks": the platform can't know.
FILES = [
    {"case": "one upload; the name says nothing about the age", "files": [{"name": "archive.csv", "last_day": "2026-11-22", "heat": "2.79"}, {"name": "archive_oct.csv", "last_day": "2026-10-21", "heat": "2.81"}]},
    {"case": "one upload, both end on the same day", "files": [{"name": "a.csv", "last_day": "2026-11-22", "heat": "2.79"}, {"name": "b.csv", "last_day": "2026-11-22", "heat": "2.81"}]},
    {"case": "the same, with the same value", "files": [{"name": "a.csv", "last_day": "2026-11-22", "heat": "2.81"}, {"name": "b.csv", "last_day": "2026-11-22", "heat": "2.81"}]},
]


def counts(files: list[dict]) -> str:
    newest = max(f["last_day"] for f in files)
    values = {f["heat"] for f in files if f["last_day"] == newest}
    return values.pop() if len(values) == 1 else "asks"


def month_round() -> dict:
    rows = [{"building": b, "about": about, **period, **facts} for b, about, period, facts in PERIODS]
    rows = [r | {"group": group(r, TODAY), "readings": readings(r, TODAY)} for r in rows]
    due = [(day(last), n, due_date(day(last), n)) for last, n in ENDS]
    return {"today": TODAY.isoformat(), "periods": rows, "without_period": WITHOUT_PERIOD, "after_upload": after_upload(rows, TODAY),
            "due": [{"last_day": a.isoformat(), "due_day": n, "due_date": d.isoformat(), "mails": [m.isoformat() for m in mornings(a, d)]} for a, n, d in due],
            "files_of_one_meter": [f | {"counts": counts(f["files"])} for f in FILES]}
