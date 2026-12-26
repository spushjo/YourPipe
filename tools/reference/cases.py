"""The cases every release must reproduce, made from the customer's files with rules.py."""
from __future__ import annotations

import datetime as dt
from decimal import Decimal

from read import Reading, archive, excel_day, export, number, workbook
from rules import DAY_HOURS, QUANTITIES, D, Period, density, mass, normal, period, rounded

NAMES = {"v1": "supply_volume", "v2": "return_volume", "m1": "supply_mass", "m2": "return_mass", "heat": "heat", "hours": "hours_worked"}
DAY1 = dt.timedelta(days=1)
RESET = "06.26"  # the first sheet after the running totals began again (E-07)


def text(x: Decimal | None) -> str | None:
    return None if x is None else format(x.normalize() + 0, "f")


def is_copy(rows: list[Reading], i: int) -> bool:
    """The day repeats an earlier day of the sheet in every value (E-01)."""
    same = lambda a, b: a.heat > 0 and (a.heat, a.v1, a.v2, a.t1, a.t2) == (b.heat, b.v1, b.v2, b.t1, b.t2)  # noqa: E731
    return any(same(rows[i], r) for r in rows[:i])


def opening(cells: dict[str, str]) -> dict[str, Decimal]:
    """What a person types from an old journal. Its "tonnes" are cubic metres (E-06), so they open the volumes; the tonnes start at 0 (D-19)."""
    return {"v1": number(cells["F9"]), "v2": number(cells["G9"]), "m1": D(0), "m2": D(0), "heat": number(cells["P9"]), "hours": number(cells["S9"])}


def journals() -> dict[str, Period]:
    """The 13 periods of the workbook as the platform would have closed them, with the readings there were at the time.

    Every day with more than one lost hour has the cause heat_off, as the old journal corrects nothing."""
    made: dict[str, Period] = {}
    start: dict[str, Decimal] = {}
    before: list[Reading] = []
    for name, cells in workbook().items():
        rows = archive(cells)
        real = [r for i, r in enumerate(rows) if not is_copy(rows, i)]
        if not made or name == RESET:
            start, before = opening(cells), []
        causes = {r.day: "heat_off" for r in real if not normal(r)}
        made[name] = p = period(rows[0].day, rows[-1].day, real, start, causes, before)
        start, before = p.closing(), real
    return made


def day_json(d) -> dict:
    out = {"day": d.day.isoformat(), "source": d.source}
    if d.copied_from:
        out["copied_from"] = d.copied_from.isoformat()
    if d.source == "missing":
        return out
    if d.cause:
        out["cause"] = d.cause
    r = d.reading
    out |= {"status": list(r.status) if d.source == "reading" else [], "hours_worked": text(r.hours), "hours_lost": text(d.value("lost")),
            "supply_volume": text(r.v1), "return_volume": text(r.v2), "supply_mass": text(d.value("m1")), "return_mass": text(d.value("m2")),
            "flow_difference": text(r.v1 - r.v2), "supply_temperature": text(r.t1), "return_temperature": text(r.t2),
            "temperature_difference": text(r.t1 - r.t2), "heat": text(r.heat)}
    return out


def period_json(p: Period) -> dict:
    totals = lambda d: {NAMES[q]: text(d[q]) for q in QUANTITIES}  # noqa: E731
    return {"first_day": p.first.isoformat(), "last_day": p.last.isoformat(), "opening": totals(p.opening), "closing": totals(p.closing()),
            "totals": totals({q: p.total(q) for q in QUANTITIES}) | {"hours_lost": text(p.total("lost"))},
            "means": means(p), "correction": text(p.correction()), "supplier_heat": text(p.supplier_heat), "period_heat": text(p.heat()),
            "days": [day_json(d) for d in p.days]}


def means(p: Period) -> dict:
    return {"supply_temperature": text(p.mean(lambda r: r.t1)), "return_temperature": text(p.mean(lambda r: r.t2)),
            "temperature_difference": text(p.mean(lambda r: r.t1 - r.t2)), "flow_difference": text(p.mean(lambda r: r.v1 - r.v2))}


def october() -> tuple[Period, Period, Period]:
    """October as first sent, corrected with the meter's file, and the November that follows it."""
    made = journals()
    first, file = made["10.26 2"], export()
    real = {d.day: d.reading for d in first.days if d.source == "reading"} | {r.day: r for r in file if r.day <= first.last}
    corrected = period(first.first, first.last, list(real.values()), first.opening)
    november = period(first.last + DAY1, dt.date(2026, 11, 23), [r for r in file if r.day > first.last], corrected.closing(), before=list(real.values()))
    return first, corrected, november


def june(cause: str, last: dt.date | None = None) -> Period:
    made = journals()
    p, nxt = made[RESET], made["07.26"]
    last = last or p.last
    days = [d.reading for d in [*p.days, *nxt.days] if d.source == "reading" and d.day <= last]
    return period(p.first, last, days, p.opening, {r.day: cause for r in days if not normal(r)})


def missing(first_missing: dt.date, supplier_heat: str | None = None) -> Period:
    """October 2026 with no readings from a day on; the days before may come from the period before."""
    made = journals()
    p, prev = made["10.26 2"], made["10.26"]
    real = [d.reading for d in p.days if d.source == "reading" and d.day < first_missing]
    return period(p.first, p.last, real, p.opening, before=[d.reading for d in prev.days if d.source == "reading"],
                  supplier_heat=D(supplier_heat) if supplier_heat else None)


def estimate_error() -> list[dict]:
    """How far two ways to estimate miss: hide the last one to four real days of each sheet, estimate them, compare the heat."""
    made, out = journals(), []
    for hide in range(1, 5):
        repeat = mean = real_heat = D(0)
        for p in made.values():
            rows = [d.reading for d in p.days if d.source == "reading"]
            left, hidden = [r for r in rows[:-hide] if normal(r)], rows[-hide:]
            if len(left) < hide:
                continue
            real = sum(r.heat for r in hidden)
            repeat += abs(sum(r.heat for r in left[-hide:]) - real)
            mean += abs(sum(r.heat for r in left) / len(left) * hide - real)
            real_heat += real
        out.append({"hidden_days": hide, "repeat_percent": text(rounded(repeat / real_heat * 100, D("0.1"))), "mean_percent": text(rounded(mean / real_heat * 100, D("0.1")))})
    return out


def heat_check() -> dict:
    """The meter's heat against volume x density x temperature difference, with 1 Gcal per 1000 t and degree."""
    rows = [r for p in journals().values() for r in (d.reading for d in p.days if d.source == "reading")] + [r for r in export() if r.day > dt.date(2026, 10, 21)]
    out = []
    for r in rows:
        if r.hours == 0 or r.heat == 0:
            continue
        by_volume = mass(r.v1, r.t1) * (r.t1 - r.t2) / 1000
        out.append({"day": r.day.isoformat(), "meter": text(r.heat), "computed": text(rounded(by_volume)), "difference": text(rounded(by_volume - r.heat)),
                    "percent": text(rounded((by_volume / r.heat - 1) * 100, D("0.1")))})
    return {"days": out, "largest_difference": max(out, key=lambda x: abs(D(x["difference"]))), "largest_percent": max(out, key=lambda x: abs(D(x["percent"])))}


def volume_as_mass() -> dict:
    v = m = D(0)
    for cells in workbook().values():
        for r in archive(cells):
            v, m = v + r.v1, m + mass(r.v1, r.t1)
    return {"supply_volume": text(v), "supply_mass": text(rounded(m)), "percent": text(rounded((m / v - 1) * 100, D("0.1")))}


def water() -> dict:
    """A made-up file of a cold water meter (S-10): a running total, and one day with the total read by the platform as a difference."""
    totals = ["118.204", "120.377", "121.950", "124.081", "126.500"]
    lines = ["Счётчик ВСХ-15;0012345", "Дата;Объём, м3"] + [f"{d:02d}.10.2026;{t.replace('.', ',')}" for d, t in enumerate(totals, 1)]
    return {"file": "\r\n".join(lines) + "\r\n", "serial_number": "0012345", "cold_water_total": totals, "days": ["2026-10-02", "2026-10-03", "2026-10-04", "2026-10-05"],
            "cold_water_volume": [text(D(b) - D(a)) for a, b in zip(totals, totals[1:])], "total": text(D(totals[-1]) - D(totals[0]))}


def money() -> dict:
    """What a card is charged, with made-up prices: a term, units added inside it, and a year (D-28)."""
    def added(price: str, units: int, start: dt.date, paid_until: dt.date, today: dt.date) -> str:
        days, left = (paid_until - start).days + 1, (paid_until - today).days + 1
        return text(rounded(D(price) * units * left / days))
    y0, y1 = dt.date(2027, 1, 1), dt.date(2027, 12, 31)
    m0, m1 = dt.date(2027, 6, 1), dt.date(2027, 6, 30)
    return {"price_building_month": "500", "price_building_year": "5000",
            "ten_buildings_year": "50000", "eleventh_from_2027-06-15": added("5000", 1, y0, y1, dt.date(2027, 6, 15)),
            "eleventh_days_left": str((y1 - dt.date(2027, 6, 15)).days + 1), "eleventh_term_days": "365",
            "one_more_in_june_on_the_last_day": added("500", 1, m0, m1, m1), "three_more_on_the_first_day": added("500", 3, m0, m1, m0)}


def all_cases() -> dict[str, object]:
    first, corrected, november = october()
    off, failed = june("heat_off"), june("meter_failed")
    many = missing(dt.date(2026, 10, 8), "31.50")
    some = missing(dt.date(2026, 10, 9))
    return {
        "readings_export": [day_json(Day_from(r)) for r in export()],
        "journals": {n: period_json(p) for n, p in journals().items()},
        "october_corrected": period_json(corrected), "november": period_json(november),
        "june_heat_off": period_json(off), "june_meter_failed": period_json(failed),
        "over_15_days": period_json(many), "exactly_15_days": period_json(some),
        "density": [{"temperature": t, "density": text(density(D(t)))} for t in ("0", "20", "50", "65.54", "75.45", "90", "105.41", "150")],
        "estimate_error": estimate_error(), "heat_check": heat_check(), "volume_as_mass": volume_as_mass(), "water": water(), "money": money(),
    }


def Day_from(r: Reading):
    from rules import Day
    return Day(r.day, "reading", r)
