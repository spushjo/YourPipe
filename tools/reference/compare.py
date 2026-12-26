"""The platform's 13 journals against the customer's workbook, printed cell by printed cell. Every difference needs a finding of evidence.md."""
from __future__ import annotations

from decimal import Decimal

from cases import is_copy, journals, text
from read import archive, excel_day, number, workbook
from rules import D, Period, normal, rounded

FIRST_ROW, LAST_ROW = 15, 48
DAY_COLUMNS = {"E": "hours", "F": "lost", "I": "v1", "J": "v2", "K": "m1", "L": "m2", "T": "heat"}
MEANS = {"M": lambda r: r.v1 - r.v2, "N": lambda r: r.t1, "O": lambda r: r.t2, "P": lambda r: r.t1 - r.t2}
CHAIN = {"D": "v1", "E": "v2", "F": "m1", "G": "m2", "P": "heat", "S": "hours"}  # rows 9 to 11: opening, closing, the period
IN_SHEET = {"v1": "F", "v2": "G", "heat": "P", "hours": "S"}  # where the old journal keeps the same running total


def printed(p: Period) -> dict[str, object]:
    """What the form shows where the sample shows a date or a number."""
    out: dict[str, object] = {"B9": p.first.fromordinal(p.first.toordinal() - 1), "B10": p.last, "U11": p.total("lost"), "T55": p.correction()}
    closing = p.closing()
    for col, q in CHAIN.items():
        out |= {f"{col}9": p.opening[q], f"{col}10": closing[q], f"{col}11": p.total(q)}
    for row, d in enumerate(p.days, FIRST_ROW):
        out[f"B{row}"] = d.day
        out |= {f"{c}{row}": d.value(q) for c, q in DAY_COLUMNS.items()}
        out |= {f"{c}{row}": f(d.reading) for c, f in MEANS.items()}
    out |= {f"{c}49": p.total(q) for c, q in DAY_COLUMNS.items()}
    out |= {f"{c}49": p.mean(f) for c, f in MEANS.items()}
    return out


def form(p: Period) -> dict[str, str | None]:
    """The numbers and dates of the printed form, rounded as printed, and the mark of each day (journals.md)."""
    out = {c: text(rounded(v)) if isinstance(v, Decimal) else v if v is None else v.isoformat() for c, v in printed(p).items()}
    words = {"estimate": "расчёт", "missing": "нет данных", "reading": None}
    causes = {"heat_off": "отключено", "meter_failed": "отказ", None: None}
    out |= {f"G{row}": words[d.source] or causes[d.cause] for row, d in enumerate(p.days, FIRST_ROW)}
    return out | {"T57": text(p.supplier_heat) if p.needs_supplier() else None, "T58": text(rounded(p.heat()))}


def compare() -> dict[str, dict]:
    made, out = journals(), {}
    carried: dict[str, set[str]] = {q: set() for q in IN_SHEET}  # findings that a running total brings along from earlier sheets
    before: dict[str, str] | None = None
    for name, cells in workbook().items():
        p, rows = made[name], archive(cells)
        found: list[dict] = []
        for q, col in IN_SHEET.items():
            if name == "06.26":
                carried[q] = set()
            elif before:
                was, typed = D(repr(float(before[f"{col}10"]))), number(cells[f"{col}9"])
                if rounded(was, D("0.0001")) != typed:
                    assert abs(was - typed) <= D("0.5"), (name, col, was, typed)  # no more than rounding
                    carried[q].add("E-08")
        own = {q: any(rounded(d.value(q)) != rounded(getattr(r, q)) for d, r in zip(p.days, rows)) for q in IN_SHEET}

        def reasons(cell: str, ours: object, theirs: object) -> set[str]:
            col, row = cell.rstrip("0123456789"), int(cell.lstrip("ABCDEFGHIJKLMNOPQRSTU"))
            if col == "B":
                return {"E-04"}
            if row in (9, 10, 11):
                if col in "FG" or col in "DE":
                    return {"E-06"}  # tonnes hold cubic metres, and the columns for cubic metres are empty
                if col == "U":
                    return {"E-05"}
                q = {v: k for k, v in IN_SHEET.items()}[col]
                return (carried[q] if row != 11 else set()) | ({"E-01"} if own[q] and row != 9 else set())
            if row == 49:
                if col in "IJ" or col in "KL":
                    return {"E-06"}
                if col == "F":
                    return {"E-05"}
                if col == "T" or col == "E":
                    return {"E-01"} if own[DAY_COLUMNS[col]] else set()
                value, why = MEANS[col], set()
                n = sum(f"{col}{r}" in cells for r in range(FIRST_ROW, LAST_ROW + 1))
                total = sum((value(r) for r in rows), D(0))
                assert abs(total / n - D(repr(float(theirs)))) < D("0.006"), (name, cell)  # the average is what the sheet's formula makes of its rows
                if n > len(rows):
                    why.add("E-03")
                if any(is_copy(rows, i) for i in range(len(rows))) and rounded(total / len(rows)) != ours:
                    why.add("E-01")
                if any(r.hours == 0 for r in rows):
                    why.add("E-10")
                return why
            if col in "KL":
                return {"E-06"}
            if col == "F":
                return {"E-05"}
            i = row - FIRST_ROW
            return {"E-01"} if p.days[i].source == "estimate" and is_copy(rows, i) else set()

        ours = printed(p)
        same = 0
        for cell, value in ours.items():
            raw = cells.get(cell)
            if isinstance(value, Decimal):
                theirs = None if raw is None else rounded(D(repr(float(raw))))
                equal = theirs == rounded(value)
                shown = text(rounded(value))
            else:
                theirs = excel_day(raw)
                equal, shown = theirs == value, value.isoformat()
            if equal:
                same += 1
                continue
            why = sorted(reasons(cell, rounded(value) if isinstance(value, Decimal) else value, raw))
            assert why, f"{name} {cell}: journal {theirs}, platform {shown}, and no finding explains it"
            found.append({"cell": cell, "journal": None if theirs is None else text(theirs) if isinstance(theirs, Decimal) else theirs.isoformat(), "platform": shown, "findings": why})
        for q in IN_SHEET:
            if own[q]:
                carried[q].add("E-01")
        filled = {c for c in cells if c in ours}
        zero = sorted(c for c, v in cells.items() if c[0] in "BCDEFGHIJKLMNOPQRSTU" and c not in filled and v == "0" and (FIRST_ROW <= int(c[1:]) <= FIRST_ROW + len(p.days) - 1 or int(c[1:]) in (9, 10, 11, 49)))
        out[name] = {"compared": len(ours), "same": same, "differences": found, "zeros_left_empty": len(zero)}
        before = cells
    return out


def codes_without_mark() -> dict:
    """The archive's status codes that the form does not carry (E-05), and lost hours, over the real days of the workbook."""
    rows = [d.reading for p in journals().values() for d in p.days if d.source == "reading"]
    return {"days": len(rows), "with_codes": sum(bool(r.status) for r in rows), "with_lost_hours": sum(r.hours < 24 for r in rows), "above_one_hour": sum(not normal(r) for r in rows)}
