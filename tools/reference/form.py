"""What the printed form shows for a period: the numbers and dates of its cells, the marks, and the lines of the second sheet (docs/spec/modules/journals/form.md)."""
from __future__ import annotations

import datetime as dt
from decimal import Decimal

from rules import Day, Period, rounded

FIRST_ROW, LAST_ROW = 15, 48
DAY_COLUMNS = {"E": "hours", "F": "lost", "I": "v1", "J": "v2", "K": "m1", "L": "m2", "T": "heat"}
MEANS = {"M": lambda r: r.v1 - r.v2, "N": lambda r: r.t1, "O": lambda r: r.t2, "P": lambda r: r.t1 - r.t2}
CHAIN = {"D": "v1", "E": "v2", "F": "m1", "G": "m2", "P": "heat", "S": "hours"}  # rows 9 to 11: opening, closing, the period
SOURCES = {"estimate": "расчёт", "missing": "нет данных", "reading": None}
CAUSES = {"heat_off": ("отключено", "тепло было отключено"), "meter_failed": ("отказ", "отказ прибора")}
LABELS = [("heat", "Q", "Гкал"), ("v1", "V1", "м³"), ("v2", "V2", "м³"), ("m1", "М1", "т"), ("m2", "М2", "т"), ("t1", "t1", "°C"), ("t2", "t2", "°C"), ("hours", "Тш", "ч"), ("lost", "Тн", "ч")]


def word(d: Day) -> str | None:
    return "вручную" if d.typed else SOURCES[d.source]


def printed(p: Period) -> dict[str, object]:
    """What the form shows where the sample shows a date or a number. None is an empty cell."""
    out: dict[str, object] = {"B9": p.first - dt.timedelta(days=1), "B10": p.last, "U11": p.total("lost"), "T55": p.correction()}
    closing = p.closing()
    for col, q in CHAIN.items():
        out |= {f"{col}9": p.opening[q], f"{col}10": closing[q], f"{col}11": p.total(q)}
    for row, d in enumerate(p.days, FIRST_ROW):
        out[f"B{row}"] = d.day
        out |= {f"{c}{row}": d.value(q) for c, q in DAY_COLUMNS.items()}
        out |= {f"{c}{row}": f(d.reading) if d.reading else None for c, f in MEANS.items()}
    out |= {f"{c}49": p.total(q) for c, q in DAY_COLUMNS.items()}
    return out | {f"{c}49": p.mean(f) for c, f in MEANS.items()}


def plain(x: Decimal) -> str:
    return format(x.normalize() + 0, "f")


def ru(x: Decimal | None) -> str:
    """1 234,50 as people write it, with a no-break space."""
    return "–" if x is None else f"{rounded(x):,.2f}".replace(",", "\u00a0").replace(".", ",")


def date(d: dt.date) -> str:
    return d.strftime("%d.%m.%Y")


def days(a: dt.date, b: dt.date) -> str:
    return date(a) if a == b else f"{a:%d.%m}–{date(b)}" if a.year == b.year else f"{date(a)}–{date(b)}"


def runs(found: list[Day], key) -> list[list[Day]]:
    """Days that follow each other and are alike, in one line."""
    out: list[list[Day]] = []
    for d in found:
        if out and (d.day - out[-1][-1].day).days == 1 and key(d) == key(out[-1][-1]):
            out[-1].append(d)
        else:
            out.append([d])
    return out


def changes(old: Period, new: Period) -> list[str]:
    """One line for each day, reading and total that a corrected journal prints otherwise than the last one that was sent."""
    def differ(a, b) -> str:
        return "; ".join(f"{label} {ru(a(q))} → {ru(b(q))} {unit}" for q, label, unit in LABELS if (a(q) is None) != (b(q) is None) or a(q) is not None and rounded(a(q)) != rounded(b(q)))
    out = [] if old.last == new.last else [f"Последний день периода: {date(old.last)} → {date(new.last)}."]  # days that left the period have no line of their own
    for a, b in zip(old.days, new.days):
        words = lambda d: word(d) or "показания"  # noqa: E731
        why = f" ({words(a)} → {words(b)})" if words(a) != words(b) else ""
        found = differ(a.value, b.value)
        if found or why:
            out.append(f"{date(a.day)}{why}: {found or 'значения те же'}.")
        if a.counting_cause() != b.counting_cause():
            out.append(f"{date(a.day)}: причина потери часов: {' → '.join(CAUSES[c][1] if c else 'нет' for c in (a.counting_cause(), b.counting_cause()))}.")
    sums = [("На начало", old.opening.get, new.opening.get), ("На конец", old.closing().get, new.closing().get), ("За период", lambda q: old.total(q) if q not in ("t1", "t2") else None, lambda q: new.total(q) if q not in ("t1", "t2") else None)]
    out += [f"{name}: {found}." for name, a, b in sums if (found := differ(a, b))]
    for name, a, b in (("Корректировка по п. 61", old.correction(), new.correction()), ("Рассчитано поставщиком", *(p.supplier_heat if p.needs_supplier() else None for p in (old, new))), ("Тепло за период всего", old.heat(), new.heat())):
        if a != b:
            out.append(f"{name}: {ru(a)} → {ru(b)} Гкал.")
    return out or ["Показания за период не изменились."]


def notes(p: Period, *, replaces: tuple[Period, int, dt.date] | None = None, document: str | None = None, moved: tuple[dt.date, str] | None = None, splits: tuple[tuple[dt.date, str], ...] = (), opening: str | None = None) -> list[str]:
    """The second sheet, line by line. `replaces`: the last sent journal, the number of this one, and the day the other was sent."""
    out = []
    if replaces:
        old, count, sent = replaces
        out += [f"Исправленный журнал № {count}. Заменяет журнал, переданный {date(sent)}.", *changes(old, p)]
    out += [f"{date(d.day)}: показаний нет. Повторены показания за {date(d.copied_from)}." for d in p.days if d.source == "estimate"]
    out += [f"{date(d.day)}: значения введены вручную. Причина: {d.typed}." for d in p.days if d.typed]
    out += [f"{days(r[0].day, r[-1].day)}: показаний нет, значения не рассчитаны." for r in runs([d for d in p.days if d.source == "missing"], lambda d: 0)]
    out += [f"{days(r[0].day, r[-1].day)}: потеряно {ru(p.total('lost', r))} ч. Причина: {CAUSES[r[0].cause][1]}." for r in runs([d for d in p.days if d.counting_cause()], lambda d: d.cause)]
    if p.failed() and not p.needs_supplier():
        real = [d for d in p.days if d.source == "reading"]
        out.append(f"Корректировка по п. 61: {ru(p.total('heat', real))} Гкал ÷ {ru(p.total('hours', real))} ч × {ru(p.failed_hours())} ч = {ru(p.correction())} Гкал.")
    if p.needs_supplier():
        out.append(f"Тепло за период рассчитано поставщиком: {ru(p.supplier_heat)} Гкал. Документ: {document}.")
    count = len(p.worked())
    if count and count < len(p.days):
        out.append(f"Средние температуры — по {count} {'дню' if count % 10 == 1 and count % 100 != 11 else 'дням'} с показаниями, в которые прибор работал.")
    if moved:
        out.append(f"Конец периода перенесён с {date(moved[0])} на {date(p.last)}. Причина: {moved[1]}.")
    out += [f"Месяц разделён с {date(day)}. Причина: {why}." for day, why in splits]
    if opening:
        out.append(f"Показания на начало {date(p.first - dt.timedelta(days=1))}: {opening}. Масса считается с 0 от этой даты.")
    return out


def form(p: Period, made: dt.date | None = None, **about) -> dict[str, object]:
    """Every number and date of the form, rounded as printed, the mark of each day, the two lines that lead to the second sheet, and that sheet."""
    out: dict[str, object] = {c: plain(rounded(v)) if isinstance(v, Decimal) else v and v.isoformat() for c, v in printed(p).items()}
    out |= {f"G{row}": ", ".join(w for w in (word(d), CAUSES[d.counting_cause()][0] if d.counting_cause() else None) if w) or None for row, d in enumerate(p.days, FIRST_ROW)}
    lines, old = notes(p, **about), about.get("replaces")
    out["B2"] = f"Исправленный журнал № {old[1]} от {date(made)}. Заменяет журнал, переданный {date(old[2])}." if old else None
    out["B51"] = "Есть пояснения, см. лист 2" if lines else None
    given = p.needs_supplier()
    return out | {"R57": "Рассчитано поставщиком, Гкал" if given else None, "T57": plain(p.supplier_heat) if given else None, "T58": plain(rounded(p.heat())), "notes": lines}
