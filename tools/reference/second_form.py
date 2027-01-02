"""What the second supplier's form shows for a period (D-62): running totals for each day, in MWh and Gcal, and nothing that explains them. What its page has no place for stands on the second sheet, whose lines form.py writes (docs/spec/journal/printed-journal.md)."""
from __future__ import annotations

import datetime as dt
from decimal import Decimal

from cases import FIRST, missing, november, october, other_file
from form import LABELS, notes, plain
from meters import hand_cases
from rules import MWH, Period, rounded

FIRST_ROW = 11
TOTALS = {"B": "mwh", "C": "heat", "E": "v1", "I": "hours"}  # row 10 the opening reading, then the end of each day, row 46 the difference
DAILY = {"D": lambda r: r.v1 / r.hours if r.hours else None, "F": lambda r: r.t1, "G": lambda r: r.t2, "H": lambda r: None if r.t1 is None else r.t1 - r.t2}
ON_THE_PAGE = [("mwh", "Q", "MWh"), *(x for x in LABELS if x[0] in ("heat", "v1", "t1", "t2", "hours"))]


def second_form(p: Period, **about) -> dict[str, object]:
    """Every number and date of the page, rounded to the 2 decimals its cells hold, the one line that leads to the second sheet, and that sheet."""
    out: dict[str, object] = {"A10": p.first - dt.timedelta(days=1)}
    closing = p.closing()
    upto = {c: p.opening.get(q) for c, q in TOTALS.items()}
    out |= {f"{c}10": x for c, x in upto.items()}
    for row, d in enumerate(p.days, FIRST_ROW):
        out[f"A{row}"] = d.day
        for c, q in TOTALS.items():
            if upto[c] is not None and d.reading:
                upto[c] += d.value(q)
            last = d.day == p.last  # its row closes the journal, with the settlement in it, and also if nobody read that day
            out[f"{c}{row}"] = closing.get(q) if last else upto[c] if d.reading else None
        out |= {f"{c}{row}": f(d.reading) if d.reading and d.source != "spread" else None for c, f in DAILY.items()}
    out |= {f"{c}46": None if p.opening.get(q) is None else closing[q] - p.opening[q] for c, q in TOTALS.items()}
    out |= {"D46": p.mean(DAILY["D"])} | dict(zip(("F46", "G46", "H46"), p.mean_temperatures()))
    in_mwh = "mwh" in p.opening
    out |= {"A48": out["B46"], "B48": f"÷ {plain(MWH).replace('.', ',')} =" if in_mwh else None, "D48": out["C46"] if in_mwh else None}
    shown = {c: plain(rounded(v)) if isinstance(v, Decimal) else v.isoformat() if isinstance(v, dt.date) else v for c, v in out.items()}
    lines, old = notes(p, labels=ON_THE_PAGE, apart=True, **about), about.get("replaces")
    return shown | {"A50": f"Исправленный журнал № {old[1]}, см. лист 2" if old else "Есть пояснения, см. лист 2" if lines else None, "notes": lines}


def second_form_cases() -> dict[str, object]:
    """Journals of the sample as if its supplier had this form, and the second part of October 2026 of the meter read by hand."""
    sent, corrected = october()[0], october(other_file())[1]
    start = {"opening": "последний журнал в Excel"}
    return {"second_form_october_corrected": second_form(corrected, replaces=(sent, 1, dt.date(2026, 10, 24)), **start), "second_form_november": second_form(november(sent)),
            "second_form_supplier_heat": second_form(missing(dt.date(2026, 10, 8), "40.00"), document="расчёт № 7 от 30.10.2026", **start),
            "second_form_read_by_hand": second_form(hand_cases()["second_part"], splits=((FIRST, "начало отопления"),))}
