"""The figures of the public pages (docs/spec/pages/public-content.md): made-up buildings, counted by the rules of rules.py. The customer's figures never stand there (D-15)."""
from __future__ import annotations

import datetime as dt
from dataclasses import replace

from cases import DAY1, NAMES, period_json, text
from read import Reading
from rules import D, Period, computed_heat, period, rounded, settle

FIRST, LAST = dt.date(2026, 10, 24), dt.date(2026, 11, 23)
OPENING = {"v1": D("18204.60"), "v2": D("18117.20"), "m1": D(0), "m2": D(0), "heat": D("236.41"), "hours": D(2208)}
# Supply and return in m³, both temperatures, heat; one line a day, as on the approved pictures. The file ended on 21 November.
READ = """223.2 220.6 70.09 61.31 1.92|219.9 216.7 69.46 60.93 1.84|216.1 213.0 70.73 61.53 1.94|216.6 214.1 70.59 61.26 1.98|209.3 207.3 71.66 61.58 2.06|201.2 199.0 74.22 62.98 2.21
204.3 201.5 73.64 62.92 2.14|207.3 204.1 72.44 62.20 2.07|206.5 203.6 71.95 61.64 2.08|214.1 211.8 70.71 61.21 1.99|222.3 220.3 72.29 62.81 2.06|219.5 217.2 74.80 64.43 2.22
217.4 214.4 74.55 64.01 2.23|218.4 215.2 75.03 64.20 2.31|210.4 207.6 75.35 64.05 2.32|202.3 200.1 73.86 62.89 2.17|204.8 202.7 74.04 63.19 2.17|206.0 203.5 74.09 63.10 2.21
204.8 201.7 73.67 62.61 2.21|213.0 209.9 76.32 64.84 2.38|221.1 218.5 78.06 66.61 2.46|218.9 216.8 77.18 65.93 2.40|218.5 216.4 76.88 65.52 2.42|220.0 217.3 75.46 64.55 2.34
211.6 208.4 74.66 63.74 2.25|203.6 200.6 76.96 64.96 2.38|205.5 203.1 77.83 65.58 2.45|205.0 203.0 77.95 65.41 2.50|203.3 201.0 79.53 66.21 2.63"""
CAME = "206.2 203.7 78.64 65.89 2.56|204.1 201.8 77.98 65.54 2.47"  # 22 and 23 November, in the next file
CHANGED = dt.date(2026, 11, 12)  # the day on which the meter is replaced
LOST = (dt.date(2026, 11, 4), dt.date(2026, 11, 5))
# The other buildings of the first page: the readings above, begun some days later and times a factor, without the last days. The factors give the heat on the approved pictures.
OTHERS = (("ул. Озёрная, 3", 0, "1.1812", 0, "81.92"), ("ул. Парковая, 18", 1, "1.601", 1, "112.07"), ("ул. Полевая, 21", 0, "0.6859", 0, "47.58"), ("ул. Речная, 7", 5, "1.338", 3, "93.14"))
SLIP = dt.date(2026, 11, 14)  # the day on which the file of ул. Лесная, 4 has ten times the heat
# Three lines of a file as they stand in it: date, hours, heat, both volumes, both temperatures. Each has one cell that can't be read or be right.
BAD_LINES = (("10/30/2026", "24", "2.87", "####", "268.4", "71.2", "60.55"), ("11/4/2026", "24", "2.95", "281.7", "279.3", "728", "62.1"), ("11/18/2026", "24", "3.12", "274.5", "272.1", "75.4", ""))


def readings(rows: str, first: dt.date) -> list[Reading]:
    lines = [r.split() for r in rows.replace("\n", "|").split("|")]
    return [Reading(first + i * DAY1, (), D(24), D(q), D(v1), D(v2), D(t1), D(t2)) for i, (v1, v2, t1, t2, q) in enumerate(lines)]


def as_drawn(read: list[Reading]) -> None:
    """The pictures were made when an estimate repeated the last days. Their totals prove that the days above are theirs."""
    p = period(FIRST, LAST, read, OPENING, repeat=True)
    drawn = [text(p.total(q)) for q in ("heat", "v1", "v2", "m1", "m2")] + [text(t) for t in p.mean_temperatures()]
    assert drawn == ["69.47", "6553.2", "6473.4", "6390.09", "6352.17", "74.28", "63.52", "10.75"], drawn


def lost(r: Reading) -> Reading:
    """The same day with 10 hours lost, and 14 hours' share of everything counted."""
    part = lambda x, step: (x * 14 / 24).quantize(D(step))  # noqa: E731
    return replace(r, hours=D(14), heat=part(r.heat, "0.01"), v1=part(r.v1, "0.1"), v2=part(r.v2, "0.1"))


def times(r: Reading, by: str) -> Reading:
    return replace(r, heat=rounded(r.heat * D(by)), v1=rounded(r.v1 * D(by), D("0.1")), v2=rounded(r.v2 * D(by), D("0.1")))


def window(everything: list[Reading], own: Period) -> dict:
    """The six buildings of the first page, and the day that has to be checked."""
    slipped = [replace(times(r, "0.768"), heat=D("18.40")) if r.day == SLIP else times(r, "0.7843") for r in everything]
    wrong = next(r for r in slipped if r.day == SLIP)
    typed = replace(wrong, heat=rounded(computed_heat(wrong)))
    before, after = (period(FIRST, LAST, [day if r.day == SLIP else r for r in slipped], OPENING) for day in (wrong, typed))
    rows = [{"building": "ул. Лесная, 4", "heat": text(after.total("heat")), "estimated_days": 0}]
    assert (text(before.total("heat")), rows[0]["heat"], typed.heat) == ("70.92", "54.36", D("1.84"))
    for name, later, by, missing, drawn in OTHERS:
        read = [times(replace(everything[(i + later) % len(everything)], day=r.day), by) for i, r in enumerate(everything)][:len(everything) - missing]
        assert all(abs(computed_heat(r) - r.heat) <= r.heat * 3 / 100 for r in read), name
        p = period(FIRST, LAST, read, OPENING)
        assert text(p.total("heat")) == drawn, (name, p.total("heat"))
        rows.append({"building": name, "heat": drawn, "estimated_days": missing})
    rows.append({"building": "ул. Садовая, 12", "heat": text(own.total("heat")), "estimated_days": 2})
    return {"buildings": rows, "to_check": {"building": rows[0]["building"], "day": SLIP.isoformat(), "heat_in_file": text(wrong.heat), "computed_heat": text(typed.heat), "period_heat_before": text(before.total("heat")),
            "period_heat_after": rows[0]["heat"], "daily_heat": {r.day.isoformat(): text(r.heat) for r in slipped}}, "bad_lines": [list(x) for x in BAD_LINES]}


def site() -> dict:
    read = readings(READ, FIRST)
    as_drawn(read)
    came = readings(CAME, dt.date(2026, 11, 22))
    everything = [*read, *came]
    for r in everything:
        assert abs(computed_heat(r) - r.heat) <= r.heat * 3 / 100, r.day  # else the product would ask about a day of its own example
    sent = period(FIRST, LAST, read, OPENING)
    next(d for d in sent.days if d.day == dt.date(2026, 11, 9)).typed = "по табло прибора"
    line = settle(sent, came)
    worked = sent.worked()
    causes = {c: period(FIRST, LAST, [lost(r) if r.day in LOST else r for r in everything], OPENING, dict.fromkeys(LOST, c)) for c in ("heat_off", "meter_failed")}
    fresh = OPENING | {"v1": D("104.20"), "v2": D("102.60"), "heat": D("1.17"), "hours": D(12)}
    old: Period = period(FIRST, CHANGED - DAY1, [r for r in everything if r.day < CHANGED], OPENING)
    new: Period = period(CHANGED + DAY1, LAST, [r for r in everything if r.day > CHANGED], fresh)
    return {"about": "made up; nothing here is a customer's", "november": period_json(sent), "window": window(everything, sent),
            "line_in_december": {"days": [d.isoformat() for d in line.days], **{name: {NAMES[q]: text(f(q)) for q in ("heat", "v1", "v2", "m1", "m2")} for name, f in (("estimated", line.estimated.get), ("measured", line.measured.get), ("difference", line.difference))}},
            "mean_supply_temperature": {"right": text(sent.mean_temperatures()[0]), "empty_rows_as_zero": text(rounded(sum(d.reading.t1 for d in worked) / len(sent.days)))},
            "point_61": {c: period_json(p) for c, p in causes.items()}, "replacement": {"old": period_json(old), "gap": [CHANGED.isoformat()], "new": period_json(new)}}
