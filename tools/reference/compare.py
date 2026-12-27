"""The platform's 13 journals against the customer's workbook, printed cell by printed cell.

Every difference needs a finding of evidence.md, and both sides are checked: the journal shows what the finding says, and the platform shows what follows from the sheet's own readings."""
from __future__ import annotations

import datetime as dt
from decimal import Decimal

import cases
import form as forms
import rules
from cases import is_copy, journals, text
from form import CHAIN, DAY_COLUMNS, FIRST_ROW, LAST_ROW, MEANS, printed
from read import archive, excel_day, number, workbook
from rules import D, normal, rounded

IN_SHEET = {"v1": "F", "v2": "G", "heat": "P", "hours": "S"}  # where the old journal keeps the same running total
WRONG_COPY = dt.date(2026, 2, 23)  # the only day for which the old journal repeated another day than the rule of D-16 does
NEAR = D("0.006")  # a printed number against one that was not rounded


# Density of water in kg/m3 every 10 degrees from 0 to 110, from the usual handbook tables: a second source beside the formula of rules.py.
TABLE = [D(x) for x in ("999.8", "999.7", "998.2", "995.7", "992.2", "988.0", "983.2", "977.8", "971.8", "965.3", "958.4", "951.0")]


def is_mass(m: Decimal, v: Decimal, t: Decimal) -> bool:
    """The mass of a day against the table, read between its lines: 0.15 kg/m3 is what the reading and the table's last digit can make, 0.005 t the rounding."""
    i = int(t // 10)
    dense = TABLE[i] + (TABLE[i + 1] - TABLE[i]) * (t - 10 * i) / 10
    return abs(m - v * dense / 1000) <= v * D("0.15") / 1000 + D("0.00501")


def compare() -> dict[str, dict]:
    made, out = journals(), {}
    sheets = [archive(cells) for cells in workbook().values()]
    read_on = {r.day: r for rows in sheets for i, r in enumerate(rows) if not is_copy(rows, i)}
    carried: dict[str, set[str]] = {}  # findings that a running total brings along from earlier sheets
    drift: dict[str, Decimal] = {}  # and by how much the old journal's is off
    before: dict[str, str] | None = None
    for name, cells in workbook().items():
        p, rows = made[name], archive(cells)
        sheet = lambda cell: D(repr(float(cells.get(cell) or 0)))  # noqa: E731, B023
        found: list[dict] = []
        for q, col in IN_SHEET.items():
            if before is None or name == "06.26":
                carried[q], drift[q] = set(), D(0)
            else:
                was, typed = D(repr(float(before[f"{col}10"]))), number(cells[f"{col}9"])
                drift[q] += was - typed
                if rounded(was, D("0.0001")) != typed:
                    assert abs(was - typed) <= D("0.5"), (name, col, was, typed)  # no more than rounding
                    carried[q].add("E-08")
        off = {q: p.total(q) - sum((getattr(r, q) for r in rows), D(0)) for q in IN_SHEET}  # what the copied days make of the period
        own = {q: any(rounded(d.value(q)) != rounded(getattr(r, q)) for d, r in zip(p.days, rows)) for q in IN_SHEET}
        ours = printed(p)

        def running(q: str, row: int) -> set[str]:
            """A running total or a sum differs by exactly what was rounded and copied before."""
            expected = (drift[q] if row in (9, 10) else 0) + (off[q] if row != 9 else 0)
            assert abs(ours[f"{next(c for c, x in CHAIN.items() if x == q)}{row}"] - sheet(f"{IN_SHEET[q]}{row}") - expected) < NEAR, (name, q, row)
            return (carried[q] if row != 11 else set()) | ({"E-01"} if own[q] and row != 9 else set())

        def reasons(cell: str, value: object, theirs: object) -> set[str]:
            col, row = cell.rstrip("0123456789"), int(cell.lstrip("ABCDEFGHIJKLMNOPQRSTU"))
            if col == "B":  # the right day in a wrong month
                assert value == p.first + dt.timedelta(days=row - FIRST_ROW if row >= FIRST_ROW else -1 if row == 9 else len(p.days) - 1), (name, cell)
                return {"E-04"} if theirs.day == value.day and theirs.month != value.month else set()
            if row in (9, 10, 11):
                if col == "U":
                    return {"E-05"} if not theirs and value == sum((24 - d.reading.hours for d in p.days), D(0)) else set()
                q = CHAIN[col]
                if col in "DE":  # empty boxes; the volumes stand in those for tonnes
                    running(q, row)
                    return {"E-06"} if not theirs else set()
                if col in "FG":
                    weighed = ours[f"{col}11"] == sum((ours[f"{'K' if col == 'F' else 'L'}{FIRST_ROW + i}"] for i in range(len(p.days))), D(0))  # and each day is weighed below
                    return {"E-06"} if weighed and ours[f"{col}10"] == ours[f"{col}9"] + ours[f"{col}11"] else set()
                return running(q, row)
            if row == 49:
                if col in "IJ":
                    return {"E-06"} if not theirs and value == ours[f"{'D' if col == 'I' else 'E'}11"] else set()
                if col in "KL":
                    q = "v1" if col == "K" else "v2"
                    return {"E-06"} if abs(theirs - sum((getattr(r, q) for r in rows), D(0))) < NEAR and value == sum((ours[f"{col}{FIRST_ROW + i}"] for i in range(len(p.days))), D(0)) else set()
                if col == "F":
                    return {"E-05"} if not theirs and value == ours["U11"] else set()
                if col in "TE":
                    assert abs(value - theirs - off[DAY_COLUMNS[col]]) < NEAR, (name, cell)
                    return {"E-01"} if own[DAY_COLUMNS[col]] else set()
                mean, why = MEANS[col], set()
                n = sum(f"{col}{r}" in cells for r in range(FIRST_ROW, LAST_ROW + 1))
                total = sum((mean(r) for r in rows), D(0))
                assert abs(total / n - theirs) < NEAR, (name, cell)  # the average is what the sheet's formula makes of its rows
                good = [mean(r) for i, r in enumerate(rows) if not is_copy(rows, i) and r.hours > 0]
                assert value == rounded(sum(good, D(0)) / len(good)), (name, cell)  # and ours is the mean of its real days
                if n > len(rows):
                    why.add("E-03")
                if any(is_copy(rows, i) for i in range(len(rows))) and rounded(total / len(rows)) != value:
                    why.add("E-01")
                if any(r.hours == 0 for r in rows):
                    why.add("E-10")
                return why
            day, row_there = p.days[row - FIRST_ROW], rows[row - FIRST_ROW]
            source = read_on[day.copied_from or day.day]
            if col in "KL":
                q, t = ("v1", source.t1) if col == "K" else ("v2", source.t2)
                return {"E-06"} if rounded(theirs) == rounded(getattr(row_there, q)) and is_mass(value, getattr(source, q), t) else set()
            if col == "F":
                return {"E-05"} if not theirs and value == 24 - source.hours else set()
            expected = MEANS[col](source) if col in MEANS else getattr(source, DAY_COLUMNS[col])
            return {"E-01"} if day.day == WRONG_COPY and is_copy(rows, row - FIRST_ROW) and rounded(expected) == rounded(value) else set()

        same = 0
        for cell, value in ours.items():
            raw = cells.get(cell)
            if isinstance(value, Decimal):
                theirs = None if raw is None else D(repr(float(raw)))
                equal, shown = theirs is not None and rounded(theirs) == rounded(value), text(rounded(value))
            else:
                theirs = excel_day(raw)
                equal, shown = theirs == value, value.isoformat()
            if equal:
                same += 1
                continue
            why = sorted(reasons(cell, value, theirs))
            assert why, f"{name} {cell}: journal {theirs}, platform {shown}, and no finding explains it"
            found.append({"cell": cell, "journal": None if theirs is None else text(rounded(theirs)) if isinstance(theirs, Decimal) else theirs.isoformat(), "platform": shown, "findings": why})
        for q in IN_SHEET:
            drift[q] += off[q]
            if own[q]:
                carried[q].add("E-01")
        filled = {c for c in cells if c in ours}
        zero = sorted(c for c, v in cells.items() if c[0] in "BCDEFGHIJKLMNOPQRSTU" and c not in filled and v == "0" and (FIRST_ROW <= int(c[1:]) <= FIRST_ROW + len(p.days) - 1 or int(c[1:]) in (9, 10, 11, 49)))
        out[name] = {"compared": len(ours), "same": same, "differences": found, "zeros_left_empty": len(zero)}
        before = cells
    return out


def prove() -> list[str]:
    """Break one rule at a time: the comparison has to notice each. Returns those it did not notice."""
    def lost_too_much(day, name, value=rules.Day.value):
        return value(day, name) + 5 if name == "lost" else value(day, name)

    def colder_supply(day, name, value=rules.Day.value):
        return rules.mass(day.reading.v1, day.reading.t2) if name == "m1" and day.reading else value(day, name)

    def repeats_the_first_day(*args, right=rules.period):
        p = right(*args)
        p.days = [rules.Day(d.day, "estimate", p.days[0].reading, p.days[0].day) if d.source == "estimate" else d for d in p.days]
        return p
    broken = {
        "masses 1 % too large": (rules, "mass", lambda v, t, mass=rules.mass: mass(v, t) * D("1.01")),
        "the misprinted coefficient of journal_check.py": (rules, "density", lambda t, f=rules.density: f(t) * (1 + D("16.879850e-3") * t) / (1 + D("16.89785e-3") * t)),
        "supply weighed at the return's temperature": (rules.Day, "value", colder_supply),
        "masses rounded to 0.1 t": (rules, "mass", lambda v, t, mass=rules.mass: rounded(mass(v, t), D("0.1"))),
        "five lost hours more on each day": (rules.Day, "value", lost_too_much),
        "every mean 1.23": (rules.Period, "mean", lambda p, f: D("1.23")),
        "every date a day late": (forms, "printed", lambda p, f=printed: {c: v + dt.timedelta(days=1) if isinstance(v, dt.date) else v for c, v in f(p).items()}),
        "estimates repeat the first day": (cases, "period", repeats_the_first_day),
        "running totals start one too high": (rules.Period, "closing", lambda p, f=rules.Period.closing: {q: v + 1 for q, v in f(p).items()}),
    }
    unnoticed = []
    for what, (owner, name, wrong) in broken.items():
        right = getattr(owner, name)
        setattr(owner, name, wrong)
        here = globals().get(name)
        if owner is not rules.Day and owner is not rules.Period and here is not None:
            globals()[name] = wrong
        try:
            compare()
            unnoticed.append(what)
        except AssertionError:
            pass
        finally:
            setattr(owner, name, right)
            if here is not None:
                globals()[name] = here
    return unnoticed


def codes_without_mark() -> dict:
    """The archive's status codes that the form does not carry (E-05), and lost hours, over the real days of the workbook."""
    rows = [d.reading for p in journals().values() for d in p.days if d.source == "reading"]
    return {"days": len(rows), "with_codes": sum(bool(r.status) for r in rows), "with_lost_hours": sum(r.hours < 24 for r in rows), "above_one_hour": sum(not normal(r) for r in rows)}
