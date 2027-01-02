"""What the sample's form shows for a period: the numbers and dates of its cells, the marks, and the lines of the second sheet (docs/spec/journal/printed-journal.md). The second supplier's page is in second_form.py."""
from __future__ import annotations

import datetime as dt
from decimal import Decimal

from rules import MWH, Day, Period, rounded

FIRST_ROW, LAST_ROW = 15, 48
DAY_COLUMNS = {"E": "hours", "F": "lost", "I": "v1", "J": "v2", "K": "m1", "L": "m2", "T": "heat"}
MEANS = {"M": lambda r: None if r.v2 is None else r.v1 - r.v2, "N": lambda r: r.t1, "O": lambda r: r.t2, "P": lambda r: None if r.t1 is None else r.t1 - r.t2}
SETTLED = {"E": "hours", "I": "v1", "J": "v2", "K": "m1", "L": "m2", "T": "heat"}  # row 50
MONTHS = "январь февраль март апрель май июнь июль август сентябрь октябрь ноябрь декабрь".split()
CHAIN = {"D": "v1", "E": "v2", "F": "m1", "G": "m2", "P": "heat", "S": "hours"}  # rows 9 to 11: opening, closing, the period
SOURCES = {"estimate": "расчёт", "missing": "нет данных", "reading": None, "spread": "распределено"}
CAUSES = {"heat_off": ("отключено", "тепло было отключено"), "meter_failed": ("отказ", "отказ прибора")}
LABELS = [("heat", "Q", "Гкал"), ("v1", "V1", "м³"), ("v2", "V2", "м³"), ("m1", "М1", "т"), ("m2", "М2", "т"), ("t1", "t1", "°C"), ("t2", "t2", "°C"), ("hours", "Тш", "ч"), ("lost", "Тн", "ч")]


def word(d: Day) -> str | None:
    return "вручную" if d.typed else SOURCES[d.source]


def printed(p: Period) -> dict[str, object]:
    """What the form shows where the sample shows a date or a number. None is an empty cell."""
    out: dict[str, object] = {"B9": p.first - dt.timedelta(days=1), "B10": p.last, "U11": p.total("lost"), "T55": p.correction()}
    closing = p.closing()
    for col, q in CHAIN.items():
        out |= {f"{col}9": p.opening[q], f"{col}10": closing[q], f"{col}11": None if closing[q] is None else closing[q] - p.opening[q]}
    for row, d in enumerate(p.days, FIRST_ROW):
        out[f"B{row}"] = d.day
        out |= {f"{c}{row}": None if q == "lost" and d.by_hand() else d.value(q) for c, q in DAY_COLUMNS.items()}  # nobody knows on which day a display lost its hours (D-61)
        out |= {f"{c}{row}": f(d.reading) if d.reading and (c == "M" or d.source != "spread") else None for c, f in MEANS.items()}  # nobody read a temperature for a share
    out |= {f"{c}49": None if q == "lost" and any(d.by_hand() for d in p.days) else p.total(q) for c, q in DAY_COLUMNS.items()}
    out |= {f"{c}50": p.settlement(q) if p.settled else None for c, q in SETTLED.items()}
    return out | {"M49": p.mean(MEANS["M"])} | dict(zip(("N49", "O49", "P49"), p.mean_temperatures()))


def plain(x: Decimal) -> str:
    return format(x.normalize() + 0, "f")


def ru(x: Decimal | None) -> str:
    """1 234,50 as people write it, with a no-break space."""
    return "–" if x is None else f"{rounded(x):,.2f}".replace(",", "\u00a0").replace(".", ",")


def date(d: dt.date) -> str:
    return d.strftime("%d.%m.%Y")


def days(a: dt.date, b: dt.date) -> str:
    return date(a) if a == b else f"{a:%d.%m}–{date(b)}" if a.year == b.year else f"{date(a)}–{date(b)}"


def listed(found: tuple[dt.date, ...]) -> str:
    """19.10, 20.10 и 21.10.2026"""
    words = [date(d) if d == found[-1] or d.year != found[-1].year else f"{d:%d.%m}" for d in found]
    return " и ".join([", ".join(words[:-1]), words[-1]] if len(words) > 1 else words)


def spans(found: list[Day]) -> str:
    """08.10–10.10.2026 и 15.10.2026"""
    words = [days(r[0].day, r[-1].day) for r in runs(found, lambda d: 0)]
    return " и ".join([", ".join(words[:-1]), words[-1]] if len(words) > 1 else words)


def given(p: Period) -> Decimal | None:
    """The supplier's heat as the paper shows it: one sum."""
    return sum(p.supplier.values(), Decimal(0)) if p.supplier else None


def month(d: dt.date) -> str:
    return f"{MONTHS[d.month - 1]} {d.year}"


def signed(x: Decimal) -> str:
    return ("+" if x > 0 else "−" if x < 0 else "") + ru(abs(x))


def runs(found: list[Day], key) -> list[list[Day]]:
    """Days that follow each other and are alike, in one line."""
    out: list[list[Day]] = []
    for d in found:
        if out and (d.day - out[-1][-1].day).days == 1 and key(d) == key(out[-1][-1]):
            out[-1].append(d)
        else:
            out.append([d])
    return out


def changes(old: Period, new: Period, labels: list[tuple[str, str, str]] = LABELS) -> list[str]:
    """One line for each day, reading and total that a corrected journal prints otherwise than the last one that was sent."""
    def differ(a, b) -> str:
        return "; ".join(f"{label} {ru(a(q))} → {ru(b(q))} {unit}" for q, label, unit in labels if (a(q) is None) != (b(q) is None) or a(q) is not None and rounded(a(q)) != rounded(b(q)))
    out = [] if old.last == new.last else [f"Последний день периода: {date(old.last)} → {date(new.last)}."]  # days that left the period have no line of their own
    for a, b in zip(old.days, new.days):
        words = lambda d: word(d) or "показания"  # noqa: E731
        why = f" ({words(a)} → {words(b)})" if words(a) != words(b) else ""
        found = differ(a.value, b.value)
        if found or why:
            out.append(f"{date(a.day)}{why}: {found or 'значения те же'}.")
        if a.counting_cause() != b.counting_cause():
            out.append(f"{date(a.day)}: причина потери часов: {' → '.join(CAUSES[c][1] if c else 'нет' for c in (a.counting_cause(), b.counting_cause()))}.")
    row_11 = lambda p: lambda q: None if q in ("t1", "t2") or p.total(q) is None else p.total(q) + (0 if q == "lost" else p.settlement(q))  # noqa: E731  closing minus opening, as the paper has it
    sums = [("На начало", old.opening.get, new.opening.get), ("На конец", old.closing().get, new.closing().get), ("За период", row_11(old), row_11(new))]
    out += [f"{name}: {found}." for name, a, b in sums if (found := differ(a, b))]
    if old.settlement("heat") != new.settlement("heat"):
        out.append(f"Перерасчёт за прошлый период: {signed(old.settlement('heat'))} → {signed(new.settlement('heat'))} Гкал.")
    for name, a, b in (("Корректировка по п. 61", old.correction(), new.correction()), ("Рассчитано поставщиком", given(old), given(new)), ("Тепло за период всего", old.heat(), new.heat())):
        if a != b:
            out.append(f"{name}: {ru(a)} → {ru(b)} Гкал.")
    return out or ["Показания за период не изменились."]


def notes(p: Period, *, replaces: tuple[Period, int, dt.date] | None = None, document: str | None = None, moved: tuple[dt.date, str] | None = None, splits: tuple[tuple[dt.date, str], ...] = (), opening: str | None = None,
          labels: list[tuple[str, str, str]] = LABELS, apart: bool = False) -> list[str]:
    """The second sheet, line by line. `replaces`: the last sent journal, the number of this one, and the day the other was sent. `labels`: the quantities the form prints. `apart`: its page has no place for a settlement, nor for what is added to the measured heat (D-62)."""
    out = []
    if replaces:
        old, count, sent = replaces
        out += [f"Исправленный журнал № {count}. Заменяет журнал, переданный {date(sent)}.", *changes(old, p, labels)]
    for r in runs([d for d in p.days if d.source == "estimate"], lambda d: d.repeated or d.estimated_from):
        how = f"повторены {listed(tuple(sorted({x for d in r for x in d.estimated_from})))}" if r[0].repeated else f"среднее за {listed(r[0].estimated_from)}"
        out.append(f"{days(r[0].day, r[-1].day)}: показаний нет. Расчёт: {how}.")
    for r in runs([d for d in p.days if d.source == "spread"], lambda d: (d.span.first, d.span.last)):
        s = r[0].span
        unit_of_display = f"Q {ru(s.used['mwh'])} MWh ÷ {plain(MWH).replace('.', ',')} = {ru(s.used['heat'])} Гкал" if "mwh" in s.used else None
        used = "; ".join(unit_of_display if q == "heat" and unit_of_display else f"{label} {ru(s.used[q])} {unit}" for q, label, unit in labels if q in s.used and s.used[q] is not None and q != "mwh")
        out.append(f"{days(r[0].day, r[-1].day)}: посуточных показаний нет. Измеренный расход за {days(s.first, s.last)} ({s.count()} дн.) распределён поровну: {used}.")
    out += [f"{days(r[0].day, r[-1].day)}: прибор считал по договорному значению вместо показаний датчика (код {r[0].reading.constant})." for r in runs([d for d in p.days if d.source == "reading" and d.reading.constant], lambda d: d.reading.constant)]
    for s in p.settled:
        out.append(f"Перерасчёт за {month(s.last)}: {days(s.days[0], s.days[-1])} в журнале стоял расчёт, теперь есть показания.")
        out += [f"{label}: расчёт {ru(s.estimated[q])}, показания {ru(s.measured[q])}, разница {signed(s.difference(q))} {unit}." for q, label, unit in labels if q in s.estimated and (q != "hours" or s.difference(q))]
        out.append(f"Тепло за период с перерасчётом: {ru(p.total('heat'))} {signed(p.settlement('heat'))[0]} {ru(abs(p.settlement('heat')))} = {ru(p.total('heat') + p.settlement('heat'))} Гкал.")
        out += [f"Перерасчёт включён в показания на {date(p.last)} и в «Итого»."] if apart else []
    out += [f"{date(d.day)}: потеряно {ru(d.value('lost'))} ч. Причина: {CAUSES[d.cause][1]}." for s in p.settled for d in s.explained]
    out += [f"{days(r[0].day, r[-1].day)}: значения введены вручную. Причина: {r[0].typed}." for r in runs([d for d in p.days if d.typed], lambda d: d.typed)]
    out += [f"{days(r[0].day, r[-1].day)}: показаний нет, значения не рассчитаны." for r in runs([d for d in p.days if d.source == "missing"], lambda d: 0)]
    out += [f"{days(r[0].day, r[-1].day)}: потеряно {ru(p.total('lost', r))} ч. Причина: {CAUSES[r[0].cause][1]}." for r in runs([d for d in p.days if d.counting_cause()], lambda d: d.cause)]
    if p.failed() and "failed" not in p.supplier:
        real = [d for d in p.days if d.measured()]
        out.append(f"Корректировка по п. 61: {ru(p.total('heat', real))} Гкал ÷ {ru(p.total('hours', real))} ч × {ru(p.failed_hours())} ч = {ru(p.correction())} Гкал.")
    about = {"unread": (p.unread(), "показаний нет"), "failed": (p.failed(), "отказ прибора")}
    out += [f"Рассчитано поставщиком за {spans(about[x][0])}, {about[x][1]}: {ru(p.supplier[x])} Гкал. Документ: {document}." for x in about if x in p.supplier]
    added = [x for x in (p.correction(), given(p)) if x]
    if apart and added:
        out.append(f"Тепло за период всего: {' + '.join(map(ru, [p.total('heat') + p.settlement('heat'), *added]))} = {ru(p.heat())} Гкал.")
    count = len(p.worked())
    weighted = p.system != "closed"
    if count and (weighted or count < len(p.days)):
        out.append(f"Средние температуры{', взвешенные по массе,' if weighted else ''} — по {count} {'дню' if count % 10 == 1 and count % 100 != 11 else 'дням'} с показаниями, в которые шла вода.")
    if moved:
        out.append(f"Конец периода перенесён с {date(moved[0])} на {date(p.last)}. Причина: {moved[1]}.")
    out += [f"Месяц разделён с {date(day)}. Причина: {why}." for day, why in splits]
    if opening:
        out.append(f"Показания на начало {date(p.first - dt.timedelta(days=1))}: {opening}. {'Масса считается с 0 от этой даты.' if p.opening['m1'] == 0 and any(q == 'm1' for q, _, _ in labels) else ''}".rstrip())
    return out


def form(p: Period, made: dt.date | None = None, **about) -> dict[str, object]:
    """Every number and date of the form, rounded as printed, the mark of each day, the two lines that lead to the second sheet, and that sheet."""
    out: dict[str, object] = {c: plain(rounded(v)) if isinstance(v, Decimal) else v and v.isoformat() for c, v in printed(p).items()}
    out |= {f"G{row}": ", ".join(w for w in (word(d), CAUSES[d.counting_cause()][0] if d.counting_cause() else None) if w) or None for row, d in enumerate(p.days, FIRST_ROW)}
    lines, old = notes(p, **about), about.get("replaces")
    out["B2"] = f"Исправленный журнал № {old[1]} от {date(made)}. Заменяет журнал, переданный {date(old[2])}." if old else None
    out["B50"] = f"Перерасчёт за {month(p.settled[0].last)}:" if p.settled else None
    out["B51"] = "Есть пояснения, см. лист 2" if lines else None
    sum_given = given(p)
    return out | {"R57": "Рассчитано поставщиком, Гкал" if p.supplier else None, "T57": plain(rounded(sum_given)) if p.supplier else None, "T58": plain(rounded(p.heat())), "notes": lines}
