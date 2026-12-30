"""The cases every release must reproduce, made from the customer's files with rules.py."""
from __future__ import annotations

import datetime as dt
from dataclasses import replace
from decimal import Decimal

from read import Reading, archive, excel_day, export, number, workbook
from rules import DAY_HOURS, QUANTITIES, D, Period, density, full, mass, normal, period, rounded, settle
from screen import screen

NAMES = {"v1": "supply_volume", "v2": "return_volume", "m1": "supply_mass", "m2": "return_mass", "heat": "heat", "hours": "hours_worked"}
DAY1 = dt.timedelta(days=1)
RESET = "06.26"  # the first sheet after the running totals began again (E-07)
FIRST, LAST = dt.date(2026, 10, 6), dt.date(2026, 10, 23)  # the first period of the sample on the platform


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
    out = {"day": d.day.isoformat(), "source": "hand" if d.typed else d.source}
    if d.estimated_from:
        out["estimated_from"] = [x.isoformat() for x in d.estimated_from]
    if d.source == "missing":
        return out
    if d.counting_cause():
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
            "settlements": [{"first_day": s.first.isoformat(), "last_day": s.last.isoformat(), "days": [x.isoformat() for x in s.days], "estimated": totals(s.estimated), "measured": totals(s.measured),
                             "difference": totals({q: s.difference(q) for q in QUANTITIES})} for s in p.settled],
            "means": means(p), "correction": text(p.correction()), "supplier_heat": text(p.supplier_heat), "period_heat": text(p.heat()),
            "days": [day_json(d) for d in p.days]}


def means(p: Period) -> dict:
    return {"supply_temperature": text(p.mean(lambda r: r.t1)), "return_temperature": text(p.mean(lambda r: r.t2)),
            "temperature_difference": text(p.mean(lambda r: r.t1 - r.t2)), "flow_difference": text(p.mean(lambda r: r.v1 - r.v2))}


def first_opening() -> dict[str, Decimal]:
    """What the keeper types when the sample moves to the platform after 5 October 2026: the closing readings of the last old journal (D-30, D-19)."""
    cells = workbook()["10.26"]
    return {"v1": number(cells["F10"]), "v2": number(cells["G10"]), "m1": D(0), "m2": D(0), "heat": number(cells["P10"]), "hours": number(cells["S10"])}


def october(file: list[Reading] | None = None) -> tuple[Period, Period]:
    """October, the first period on the platform: as it was sent, with the readings up to the 21st, and as it is with the meter's later file."""
    real = [d.reading for d in journals()["10.26 2"].days if d.source == "reading"]
    later = {r.day: r for r in real} | {r.day: r for r in file or export() if r.day <= LAST}
    return period(FIRST, LAST, real, first_opening()), period(FIRST, LAST, list(later.values()), first_opening())


def november(before: Period, file: list[Reading] | None = None) -> Period:
    """The November that follows an October: it settles the days that October estimated (D-41)."""
    file = file or export()
    real = {d.day: d.reading for d in before.days if d.source == "reading"} | {r.day: r for r in file if r.day <= LAST}
    return period(LAST + DAY1, dt.date(2026, 11, 23), [r for r in file if r.day > LAST], before.closing(), before=list(real.values()), settled=settle(before, file))


def other_file() -> list[Reading]:
    """Made up: the meter's file, but with 2.79 instead of 2.81 Gcal on 21 October, a day that October's journal had as read."""
    return [replace(r, heat=D("2.79")) if r.day == dt.date(2026, 10, 21) else r for r in export()]


def gap_inside() -> Period:
    """Made up: October as first sent, but 12 and 13 October are missing too, with real days on both sides (D-43)."""
    p = october()[0]
    return period(p.first, p.last, [d.reading for d in p.days if d.source == "reading" and d.day.day not in (12, 13)], p.opening)


def june(cause: str, last: dt.date | None = None) -> Period:
    made = journals()
    p, nxt = made[RESET], made["07.26"]
    last = last or p.last
    days = [d.reading for d in [*p.days, *nxt.days] if d.source == "reading" and d.day <= last]
    return period(p.first, last, days, p.opening, {r.day: cause for r in days})  # also on days that lost an hour or less, where it must not count


def june_corrected() -> Period:
    """Made up: June again after the cause was changed to a failed meter, and 2 June typed by hand with 8 hours of work instead of 7.52."""
    p = june("meter_failed")
    day = p.days[7]
    typed = replace(day, reading=replace(day.reading, hours=D(8), heat=D("0.51"), status=()), typed="по распечатке с прибора")
    return replace(p, days=[*p.days[:7], typed, *p.days[8:]])


def missing(first_missing: dt.date, supplier_heat: str | None = None) -> Period:
    """October 2026 with no readings from a day on; the days before may come from the period before."""
    made = journals()
    p, prev = made["10.26 2"], made["10.26"]
    real = [d.reading for d in p.days if d.source == "reading" and d.day < first_missing]
    return period(p.first, p.last, real, p.opening, before=[d.reading for d in prev.days if d.source == "reading"],
                  supplier_heat=D(supplier_heat) if supplier_heat else None)


def failing(days: int) -> Period:
    """Made up: October 2026 with all its days read, but on its last days the meter failed for 12 of 24 hours."""
    p, opened = october()[1], journals()["10.26 2"].opening
    rows = [d.reading for d in p.days]
    rows = [replace(r, hours=D(12)) if r in rows[-days:] else r for r in rows]
    return period(p.first, p.last, rows, opened, {r.day: "meter_failed" for r in rows}, supplier_heat=D("61.00") if days > 15 else None)


def history() -> str:
    """The real days of the workbook as the meter's own file would hold them, so that a test can bring them in like a user."""
    lines = ["Архив прибора:Эльф (19503113).Посуточный архив,,,,,,,,,,", "Дата,Причина ненаработки,Наработка,Q1_под,V1_под,V1_обр,T1_под,T1_обр,Причина ненаработки_2,Наработка_2,Vc"]
    for p in journals().values():
        for r in (d.reading for d in p.days if d.source == "reading"):
            lines.append(",".join([f"{r.day.month}/{r.day.day}/{r.day.year} 0:00", ";".join(r.status) + ";" if r.status else "Ok", *(text(x) for x in (r.hours, r.heat, r.v1, r.v2, r.t1, r.t2)), "", "", ""]))
    return "\n".join(lines) + "\n"


def messy() -> str:
    """Made up: the 34 days of the meter's file, each cell written in another way that can still be read in only one. It must give readings_export.json."""
    dates = [lambda d: d.isoformat(), lambda d: f"{d:%d.%m.%Y}", lambda d: f"{d:%d.%m.%y}", lambda d: str((d - dt.date(1899, 12, 30)).days), lambda d: f"{d:%d.%m.%Y} 0:00:01"]
    comma = lambda x: text(x).replace(".", ",")  # noqa: E731
    numbers = [comma, lambda x: f" {comma(x)}\u00a0", lambda x: f"'{comma(x)}", lambda x: f"{x:.3f}".replace(".", ",")]
    units = {"heat": " Гкал", "v1": " м³", "v2": " м3", "t1": " °C", "t2": "°C"}
    lines = ["Выгрузка за октябрь и ноябрь;;;;;;;", "", "Архив прибора: Эльф (19503113). Посуточный архив;;;;;;;", "дата;Причина  ненаработки;НАРАБОТКА;Q1_под ;V1 под;V1_обр;Т1_под;Т1_обр"]  # the last two begin with a Cyrillic letter
    for i, r in enumerate(export()):
        cells = [numbers[(i + k) % 4](getattr(r, q)) + (unit if (i + k) % 5 == 0 else "") for k, (q, unit) in enumerate(units.items())]
        hours = f"{int(r.hours)}:00" if i % 3 == 0 and r.hours == int(r.hours) else comma(r.hours)
        lines.append(";".join([dates[i % 5](r.day), ";".join(r.status).join('""') if r.status else "OK", hours, *cells]))
    return "\n".join([*lines, f"Итого;;;{comma(sum(r.heat for r in export()))};;;;"]) + "\n"


def estimate_error() -> list[dict]:
    """How far three ways to estimate miss: hide the last one to four real days of each sheet, estimate them, compare the heat."""
    made, out = journals(), []
    for hide in range(1, 5):
        three = repeat = mean = real_heat = D(0)
        for p in made.values():
            rows = [d.reading for d in p.days if d.source == "reading"]
            left, hidden = [r for r in rows[:-hide] if normal(r)], rows[-hide:]
            if len(left) < hide:
                continue
            real = sum(r.heat for r in hidden)
            last = [r for r in rows[:-hide] if full(r)][-3:]
            three += abs(rounded(sum(r.heat for r in last) / len(last)) * hide - real)
            repeat += abs(sum(r.heat for r in left[-hide:]) - real)
            mean += abs(sum(r.heat for r in left) / len(left) * hide - real)
            real_heat += real
        out.append({"hidden_days": hide, "three_days_percent": text(rounded(three / real_heat * 100, D("0.1"))), "repeat_percent": text(rounded(repeat / real_heat * 100, D("0.1"))), "mean_percent": text(rounded(mean / real_heat * 100, D("0.1")))})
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
    # What the checks of docs/spec/numbers.md would say if a profile had two columns exchanged, and how far the two volumes lie apart.
    asks = lambda heat, v1, t1, t2: abs((c := mass(v1, t1) * (t1 - t2) / 1000) - heat) > D("0.03") and abs(c - heat) > heat * D("0.03")  # noqa: E731
    apart = lambda r, v1, v2: (mass(v1, r.t1) - mass(v2, r.t2)) / mass(v1, r.t1) * 100  # noqa: E731
    warm = [r for r in rows if r.hours and r.heat]
    flowing = [r for r in rows if r.v1 and r.v2]
    fixed = next(r for r in rows if r.day == dt.date(2026, 10, 21))
    sizes = {"rows": len(rows), "warm": len(warm), "asks_as_it_is": sum(asks(r.heat, r.v1, r.t1, r.t2) for r in warm),
             "asks_volumes_exchanged": sum(asks(r.heat, r.v2, r.t1, r.t2) for r in warm), "flowing": len(flowing), "balance_asks": sum(abs(apart(r, r.v1, r.v2)) > 4 for r in flowing), "balance_notes": sum(abs(apart(r, r.v1, r.v2)) > 2 for r in flowing),
             "asks_temperatures_exchanged": sum(asks(r.heat, r.v1, r.t2, r.t1) for r in warm), "asks_gigajoules": sum(asks(r.heat * D("4.1868"), r.v1, r.t1, r.t2) for r in warm),
             "return_above": sum(apart(r, r.v1, r.v2) < 0 for r in flowing), "return_above_percent": text(rounded(-min(apart(r, r.v1, r.v2) for r in flowing))), "supply_above_percent": text(rounded(max(apart(r, r.v1, r.v2) for r in flowing))),
             "gigajoules_example": text(rounded(fixed.heat * D("4.1868"))), "computed_example": text(rounded(mass(fixed.v1, fixed.t1) * (fixed.t1 - fixed.t2) / 1000))}
    return {"days": out, "sizes": sizes, "largest_difference": max(out, key=lambda x: abs(D(x["difference"]))), "largest_percent": max(out, key=lambda x: abs(D(x["percent"])))}


def volume_as_mass() -> dict:
    v = m = D(0)
    for cells in workbook().values():
        for r in archive(cells):
            v, m = v + r.v1, m + mass(r.v1, r.t1)
    return {"supply_volume": text(v), "supply_mass": text(rounded(m)), "percent": text(rounded((m / v - 1) * 100, D("0.1")))}


def water() -> dict:
    """A made-up file of a cold water meter (S-10) that has only a running total, and the meter's opening reading of the day before."""
    opened = "116.054"
    totals = ["118.204", "120.377", "121.950", "124.081", "126.500"]
    lines = ["Счётчик ВСХ-15;0012345", "Дата;Объём, м3"] + [f"{d:02d}.10.2026;{t.replace('.', ',')}" for d, t in enumerate(totals, 1)]
    return {"file": "\r\n".join(lines) + "\r\n", "serial_number": "0012345", "opening_day": "2026-09-30", "opening": opened, "cold_water_total": totals,
            "days": [f"2026-10-0{d}" for d in range(1, 6)], "cold_water_volume": [text(D(b) - D(a)) for a, b in zip([opened, *totals], totals)], "total": text(D(totals[-1]) - D(opened))}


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
    sent, remade = october()
    corrected = october(other_file())[1]
    off, failed = june("heat_off"), june("meter_failed")
    many = missing(dt.date(2026, 10, 8), "31.50")
    some = missing(dt.date(2026, 10, 9))
    return {
        "readings_export": [day_json(Day_from(r)) for r in export()],
        "journals": {n: period_json(p) for n, p in journals().items()},
        "october": period_json(sent), "october_remade": period_json(remade), "october_corrected": period_json(corrected), "october_gap_inside": period_json(gap_inside()),
        "november": period_json(november(sent)), "november_after_remade": period_json(november(remade)), "november_after_corrected": period_json(november(corrected, other_file())),
        "june_heat_off": period_json(off), "june_meter_failed": period_json(failed), "june_corrected": period_json(june_corrected()),
        "over_15_days": period_json(many), "exactly_15_days": period_json(some),
        "failed_15_days": period_json(failing(15)), "failed_16_days": period_json(failing(16)),
        "density": [{"temperature": t, "density": text(density(D(t)))} for t in ("0", "20", "50", "65.54", "75.45", "90", "105.41", "150")],
        "estimate_error": estimate_error(), "heat_check": heat_check(), "volume_as_mass": volume_as_mass(), "water": water(), "money": money(), "screen": screen(),
    }


def Day_from(r: Reading):
    from rules import Day
    return Day(r.day, "reading", r)
