"""The cases of docs/spec/meters/models-and-forms.md: a second meter model, a meter read by hand, an open system, a supplier who wants days repeated. What is made up says so."""
from __future__ import annotations

import csv
import datetime as dt
import io
from dataclasses import replace
from decimal import Decimal

from cases import DAY1, FIRST, LAST, first_opening, november, october, period_json, text
from form import form
from read import BY_HAND, Reading, excel_day, export, number, workbook
from rules import MWH, QUANTITIES, D, Period, Span, computed_heat, full, period, rounded, settle, spread, supply_mass

GJ = D("4.1868")
OCT = lambda day: dt.date(2026, 10, day)  # noqa: E731
COLUMNS = ("t1", "t2", "v1", "v2", "m1", "m2", "heat", "hours")
TITLES = {"t1": ("t1", "°C"), "t2": ("t2", "°C"), "v1": ("V1", "м3"), "v2": ("V2", "м3"), "m1": ("M1", "т"), "m2": ("M2", "т"), "heat": ("Qтв", "ГДж"), "hours": ("Траб", "ч")}
NOT_READ = (12, 13)  # October days without a line
OPENING = {1: {"heat": D("155.00"), "v1": D("31200.00"), "v2": D("31190.00"), "m1": D("30300.00"), "m2": D("30300.00"), "hours": D("3266.46")},
           2: {"heat": D("61.20"), "v1": D("2710.00"), "v2": D("1960.00"), "m1": D("2668.00"), "m2": D("1941.00"), "hours": D("3266.46")}}  # of each input, on 9 October


def device() -> dict[int, list[Reading]]:
    """Made up: 10 to 16 October 2026 as a meter with two inputs would record them. Input 1 is the sample's heating, its masses made equal by the meter; input 2 is hot water with circulation, 5 °C cold water."""
    rows = {d.day.day: d.reading for d in october()[1].days}
    heating = []
    for day in range(10, 17):
        r = rows[day]
        if day == 15:
            heating.append(Reading(r.day, (), D(0), D(0), D(0), D(0), None, None, m1=D(0), m2=D(0)))
            continue
        both = rounded((supply_mass(r) + supply_mass(replace(r, v1=r.v2, t1=r.t2))) / 2)
        heating.append(replace(r, status=(), m1=both, m2=both, constant="П" if day == 16 else None))
    water = []
    for i, day in enumerate(range(10, 17)):
        r = Reading(OCT(day), (), D(24), D(0), D("30.55") + i * D("0.40"), D("22.30") + i * D("0.15"), D("58.20") - i * D("0.30"), D("45.10") - i * D("0.20"),
                    m1=D("30.10") + i * D("0.39"), m2=D("22.08") + i * D("0.15"))
        water.append(replace(r, heat=rounded(computed_heat(r, D(5)))))
    return {1: heating, 2: water}


def export_second_model() -> str:
    """The file of that device: one table for each input with the same titles, heat in GJ, units in a line of their own, `----` for nothing, running totals for input 1 only, which go on from its opening reading."""
    comma = lambda x: "----" if x is None else f"{x:.2f}".replace(".", ",")  # noqa: E731
    out = ["Отчёт о суточных параметрах;Прибор Пример-2 № 004217"]
    for number, rows in device().items():
        totals = ("v1", "v2", "m1", "m2", "heat", "hours") if number == 1 else ()
        out += ["", f"Тепловой ввод {number}", ";".join(["Дата", *(TITLES[c][0] for c in COLUMNS), "Тост", "НС", *(f"{TITLES[c][0]} итог" for c in totals)]),
                ";".join(["", *(TITLES[c][1] for c in COLUMNS), "ч", "", *(TITLES[c][1] for c in totals)])]
        total = {c: rounded(OPENING[number][c] * GJ) if c == "heat" else OPENING[number][c] for c in totals}
        for r in rows:
            values = {c: getattr(r, c) for c in COLUMNS} | {"heat": rounded(r.heat * GJ)}
            total = {c: total[c] + values[c] for c in totals}
            if r.day.day in NOT_READ:
                continue
            shown = [comma(None if r.hours == 0 and c != "hours" else values[c]) for c in COLUMNS]
            out.append(";".join([f"{r.day:%d.%m.%y}", *shown, comma(24 - r.hours), r.constant or "", *(comma(total[c]) for c in totals)]))
    return "\n".join(out) + "\n"


def read_second_model(file: str) -> dict[int, tuple[list[Reading], list[Span]]]:
    """The readings of each input in the platform's units, and the spans that the running totals make out of the gaps."""
    found: dict[int, tuple[list[Reading], list[Span]]] = {}
    before: dict[str, Decimal] | None = None
    head: list[str] = []
    for cells in csv.reader(io.StringIO(file), delimiter=";"):
        if cells and cells[0].startswith("Тепловой ввод"):
            rows, spans = found.setdefault(int(cells[0].split()[-1]), ([], []))
            before = None
        elif cells and cells[0] == "Дата":
            head = cells
        elif cells and cells[0][:1].isdigit():
            raw = dict(zip(head, cells))
            get = lambda title: None if raw[title] == "----" else D(raw[title].replace(",", "."))  # noqa: B023, E731
            unit = lambda q, x: x if x is None or q != "heat" else rounded(x / GJ, D("0.000001"))  # noqa: E731
            v = {c: unit(c, get(TITLES[c][0])) for c in COLUMNS}
            if v["hours"] == 0:
                v |= {c: D(0) for c in ("v1", "v2", "m1", "m2", "heat")}  # a meter that stood still (D-44)
            r = Reading(dt.datetime.strptime(raw["Дата"], "%d.%m.%y").date(), (), **v, constant=raw["НС"] or None)
            total = {q: get(f"{TITLES[q][0]} итог") for q in QUANTITIES} if f"{TITLES['heat'][0]} итог" in raw else None
            if rows and total and r.day - rows[-1].day > DAY1:
                own = {c: get(TITLES[c][0]) or D(0) for c in QUANTITIES}
                spans.append(Span(rows[-1].day + DAY1, r.day - DAY1, {q: unit(q, total[q] - before[q] - own[q]) for q in QUANTITIES}))
            rows.append(r)
            before = total
    return found


def with_shares(p: Period, spans: list[Span], readings: list[Reading] = ()) -> Period:
    """The same period, with the days of the spans as shares and not as estimates."""
    known = sorted(readings, key=lambda r: r.day)
    given = {}
    for s in spans:
        given |= spread(s, [r for r in known if full(r) and r.day < s.first][-1:] + [r for r in known if full(r) and r.day > s.last][:1])
    return replace(p, days=[replace(given[d.day], cause=d.cause) if d.day in given else d for d in p.days])


def second_model() -> dict[str, Period]:
    read = read_second_model(export_second_model())
    heating = with_shares(period(OCT(10), OCT(16), read[1][0], OPENING[1], {OCT(15): "heat_off"}), read[1][1])
    return {"1": heating, "2": replace(period(OCT(10), OCT(16), read[2][0], OPENING[2]), system="hot_water")}


def gap_with_totals() -> Period:
    """Made up: October as first sent, without lines for 12 and 13 October, from a meter whose file has running totals (D-43)."""
    p = october()[0]
    lost = [d for d in p.days if d.day.day in NOT_READ]
    span = Span(lost[0].day, lost[-1].day, {q: p.total(q, lost) for q in ("heat", "v1", "v2", "hours")})
    rows = [d.reading for d in p.days if d.source == "reading" and d not in lost]
    return with_shares(period(p.first, p.last, rows, p.opening), [span], rows)


def spread_over_the_end() -> Period:
    """Made up: November after October was sent with its two estimated days. The next file has running totals but begins with the 27th, so 22 to 26 October are spread, and the first two of them settle the estimate (D-41, D-43)."""
    sent, file = october()[0], export()
    gap = [r for r in file if OCT(22) <= r.day <= OCT(26)]
    span = Span(gap[0].day, gap[-1].day, {q: sum((getattr(r, q) for r in gap), D(0)) for q in ("heat", "v1", "v2", "hours")})
    rows = [d.reading for d in sent.days if d.source == "reading"] + [r for r in file if r.day > OCT(26)]
    given = spread(span, [next(r for r in rows if r.day == OCT(21)), next(r for r in rows if r.day == OCT(27))])
    line = settle(sent, [d.reading for x, d in given.items() if x <= LAST])
    return with_shares(period(LAST + DAY1, dt.date(2026, 11, 23), rows[len(sent.days) - 2:], sent.closing(), before=rows[:len(sent.days) - 2], settled=line), [span], rows)


Shown = dict[str, Decimal]  # what the display shows at the end of a day: heat in MWh, supply volume, hours


def sheet_by_hand(name: str) -> tuple[tuple[dt.date, Shown], tuple[dt.date, Shown], Decimal]:
    """The two readings of a sheet of the meter read by hand, and the running total in Gcal its journal opened with. Only the first and the last row of a sheet were read (E-16)."""
    cells = workbook(BY_HAND)[name]
    end = max(r for r in range(11, 45) if cells.get(f"A{r}") and cells.get(f"B{r}"))
    row = lambda r: (excel_day(cells[f"A{r}"]), {"mwh": number(cells[f"B{r}"]), "v1": number(cells[f"E{r}"]), "hours": number(cells[f"I{r}"])})  # noqa: E731
    return row(10), row(end), rounded(number(cells["C10"]))


def by_hand(first: dt.date, last: dt.date, opened: tuple[dt.date, Shown], gcal: Decimal, readings: list[tuple[dt.date, Shown]], failed: tuple[dt.date, ...] = ()) -> Period:
    """A period of a meter read by hand (D-47). `gcal`: the running total of the last journal, which goes on by what the display counted since, / 1.163 and rounded to 0.01, so that every column of the paper adds up (D-60). `failed`: the days on which the keeper says that the meter failed (D-61)."""
    with_heat = lambda shown: shown | {"heat": gcal + rounded((shown["mwh"] - opened[1]["mwh"]) / MWH)}  # noqa: E731
    opening = {"v2": None, "m1": None, "m2": None} | with_heat(opened[1])
    before, days = (opened[0], opening), {}
    for day, shown in readings:
        now = with_heat(shown)
        days |= spread(Span(before[0] + DAY1, day, {q: now[q] - before[1][q] for q in now}, True, tuple(x for x in failed if before[0] < x <= day)))
        before = (day, now)
    earlier = [d for x, d in days.items() if x < first]
    opening = {q: None if x is None else x + sum((d.value(q) for d in earlier), D(0)) for q, x in opening.items()}
    return Period(first, last, opening, [d for x, d in days.items() if first <= x <= last])


def hand_cases() -> dict[str, Period]:
    """Three sheets of the meter read by hand, each as the platform's first journal; the reading of 5 October 2026 and the failures are made up."""
    def sheet(name: str, **more) -> Period:
        opened, end, gcal = sheet_by_hand(name)
        return by_hand(opened[0] + DAY1, end[0], opened, gcal, [end], **more)
    opened, end, gcal = sheet_by_hand("10.26")
    middle = (FIRST - DAY1, {"mwh": D("8796.43"), "v1": D("410911.5"), "hours": D(45497)})
    one, two = (opened[0] + DAY1, FIRST - DAY1, opened, gcal), (FIRST, end[0], opened, gcal)
    christmas = tuple(dt.date(2025, 12, 24) + k * DAY1 for k in range(3))
    return {"whole": sheet("10.26"), "first_part": by_hand(*one, [end]), "second_part": by_hand(*two, [end]),
            "first_part_read": by_hand(*one, [middle, end]), "second_part_read": by_hand(*two, [middle, end]),
            "too_many_hours": sheet("10.25"), "too_few_hours": sheet("01.26"),
            "failed_one_day": sheet("01.26", failed=christmas[:1]), "failed_three_days": sheet("01.26", failed=christmas)}


def repeated() -> Period:
    """October as first sent, for a supplier who wants the last full days repeated (D-16)."""
    p = october()[0]
    return period(p.first, p.last, [d.reading for d in p.days if d.source == "reading"], first_opening(), repeat=True)


def open_system() -> dict:
    """The day of D-45 from a public report, and November 2026 of the sample as if its system were open."""
    day = Reading(dt.date(2023, 5, 4), (), D(24), D("0.40"), None, None, D("55.03"), D("48.87"), m1=D("36.33"), m2=D("32.28"))
    closed = november(october()[0])
    as_open = replace(closed, system="open")
    names = ("supply_temperature", "return_temperature", "temperature_difference")
    show = lambda p: dict(zip(names, map(text, p.mean_temperatures())))  # noqa: E731
    return {"day": {"day": day.day.isoformat(), "supply_mass": text(day.m1), "return_mass": text(day.m2), "supply_temperature": text(day.t1), "return_temperature": text(day.t2), "cold_water_temperature": "5",
                    "heat": text(day.heat), "open_formula": text(rounded(computed_heat(day, D(5)))), "closed_formula": text(rounded(computed_heat(day)))},
            "november_means": {"plain": show(closed), "weighted": show(as_open)}}


def meter_cases() -> dict[str, object]:
    made, hand = second_model(), hand_cases()
    made_up = {"form_read_by_hand_failed": form(hand["failed_three_days"], opening="журнал за декабрь")}
    return made_up | {"second_model": {n: period_json(p) for n, p in made.items()}, "october_gap_with_totals": period_json(gap_with_totals()),
            "november_spread_over_end": period_json(spread_over_the_end()),
            "read_by_hand": {n: period_json(p) for n, p in hand.items()}, "october_repeated": period_json(repeated()), "open_system": open_system(),
            "form_second_model": form(made["1"], opening="акт допуска"), "form_hot_water": form(made["2"], opening="акт допуска"), "form_read_by_hand": form(hand["second_part"], splits=((FIRST, "начало отопления"),)), "form_october_repeated": form(repeated(), opening="последний журнал в Excel")}
