#!/usr/bin/env python3
"""Find hand-made mistakes in a heat journal workbook, and compare it with a meter export.

    python3 tools/kit/journal_check.py JOURNAL.xlsx [METER.csv] [--json]

Run it on every journal a customer sends: what it finds is what the platform must prevent.
It knows the form of docs/discovery/sources/journal_reports_example.xlsx (daily rows 15 to 48,
the pasted meter archive in columns V to AF). Standard library only.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import re
import sys
import xml.etree.ElementTree as ET
import zipfile

MAIN = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
REL = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id"
FIRST, LAST = 15, 48  # daily rows of the form
READINGS = ["Y", "Z", "AA", "AB", "AC"]  # heat, volume in, volume out, temperature in, temperature out
EPOCH = dt.datetime(1899, 12, 30)


def read_workbook(path: str) -> list[tuple[str, dict[str, object]]]:
    """Every sheet as {cell: value}, in the workbook's order. Formulas give their stored result."""
    with zipfile.ZipFile(path) as z:
        strings = []
        if "xl/sharedStrings.xml" in z.namelist():
            for si in ET.fromstring(z.read("xl/sharedStrings.xml")).iter(f"{MAIN}si"):
                strings.append("".join(t.text or "" for t in si.iter(f"{MAIN}t")))
        rels = {r.get("Id"): r.get("Target") for r in ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))}
        sheets = []
        for s in ET.fromstring(z.read("xl/workbook.xml")).iter(f"{MAIN}sheet"):
            target = rels[s.get(REL)].lstrip("/")
            root = ET.fromstring(z.read(target if target.startswith("xl/") else f"xl/{target}"))
            cells: dict[str, object] = {}
            for c in root.iter(f"{MAIN}c"):
                v = c.find(f"{MAIN}v")
                if v is None or v.text is None:
                    continue
                kind = c.get("t", "n")
                cells[c.get("r")] = strings[int(v.text)] if kind == "s" else float(v.text) if kind == "n" else v.text
            sheets.append((s.get("name"), cells))
    return sheets


def as_date(value: object) -> dt.date | None:
    if isinstance(value, float) and value > 20000:
        return (EPOCH + dt.timedelta(days=value)).date()
    m = re.match(r"(\d\d)\.(\d\d)\.(\d{4})", str(value or ""))
    return dt.date(int(m[3]), int(m[2]), int(m[1])) if m else None


def read_meter_csv(path: str) -> tuple[dict[dt.date, list[float]], str]:
    """Readings by day. The order of day and month is taken from the only reading that gives consecutive days."""
    with open(path, encoding="utf-8-sig", newline="") as fh:
        rows = [r for r in csv.reader(fh) if r and re.match(r"\d", r[0])]
    fits = []
    for fmt in ("%m/%d/%Y", "%d/%m/%Y", "%d.%m.%Y"):
        try:
            days = [dt.datetime.strptime(r[0].split()[0], fmt).date() for r in rows]
        except ValueError:
            continue
        if all((b - a).days == 1 for a, b in zip(days, days[1:])):
            fits.append((fmt, days))
    if len(fits) != 1:
        sys.exit(f"{path}: {len(fits)} date orders give consecutive days; look at the dates by hand")
    fmt, days = fits[0]
    return {d: [float(x) for x in r[3:8]] for d, r in zip(days, rows)}, fmt


def water_density(t: float) -> float:
    """kg per m3 at atmospheric pressure (Kell 1975); enough to tell volume from mass."""
    top = 999.83952 + 16.945176 * t - 7.9870401e-3 * t**2 - 46.170461e-6 * t**3 + 105.56302e-9 * t**4 - 280.54253e-12 * t**5
    return top / (1 + 16.879850e-3 * t)


def check(sheets, meter=None) -> list[dict]:
    found: list[dict] = []

    def add(kind, sheet, cell, text):
        found.append({"check": kind, "sheet": sheet, "cell": cell, "finding": text})

    previous = None
    by_day: dict[dt.date, tuple[str, int, list[float]]] = {}
    volume = mass = 0.0
    for name, c in sheets:
        rows = [r for r in range(FIRST, LAST + 1) if as_date(c.get(f"V{r}"))]
        if not rows:
            add("unknown-form", name, "V15", "no daily rows where the form has them; sheet skipped")
            continue
        days = [as_date(c[f"V{r}"]) for r in rows]
        num = lambda ref: float(c.get(ref) or 0)  # noqa: E731

        seen: dict[tuple, int] = {}
        for r in rows:
            key = tuple(num(f"{col}{r}") for col in READINGS)
            if any(key[:3]) and key in seen:
                add("copied-day", name, f"Y{r}:AC{r}", f"{as_date(c[f'V{r}'])} repeats {as_date(c[f'V{seen[key]}'])} exactly")
            seen.setdefault(key, r)

        for a, b, r in zip(days, days[1:], rows[1:]):
            if (b - a).days != 1:
                add("date-jump", name, f"V{r}", f"{b} follows {a}")
        if as_date(c.get("B9")) != days[0] - dt.timedelta(days=1):
            add("opening-date", name, "B9", f"{as_date(c.get('B9'))}, but the first day is {days[0]}")

        if previous:
            pname, pc, plast = previous
            for col, what in (("F", "supply, t"), ("G", "return, t"), ("P", "heat, Gcal"), ("S", "hours")):
                diff = num(f"{col}9") - float(pc.get(f"{col}10") or 0)
                if abs(diff) > 1e-6:
                    kind = "rounded-carry" if abs(diff) < 1 else "chain-break"
                    add(kind, name, f"{col}9", f"{what}: opens at {num(f'{col}9'):.10g}, sheet {pname} closed at {float(pc[f'{col}10']):.10g}")
            missing = (days[0] - plast).days - 1
            if missing:
                add("days-missing" if missing > 0 else "days-overlap", name, "V15", f"{abs(missing)} days {'missing' if missing > 0 else 'counted twice'}: sheet {pname} ends {plast}, this one starts {days[0]}")
        previous = (name, c, days[-1])

        for col, src, what in (("N", "AB", "supply temperature"), ("O", "AC", "return temperature")):
            real = sum(num(f"{src}{r}") for r in rows) / len(rows)
            if abs(num(f"{col}49") - real) > 0.005:
                add("diluted-average", name, f"{col}49", f"{what} shows {num(f'{col}49'):.2f}; the {len(rows)} filled days average {real:.2f}")

        lost = 24 * len(rows) - sum(num(f"X{r}") for r in rows)
        if lost > 1e-6 and num("F49") == 0:
            by_form = num("P11") / num("S11") * lost if num("S11") else 0
            add("downtime-dropped", name, "F49", f"the meter lost {lost:.2f} h; the form shows 0 h and correction {num('T55'):g} (its own formula gives {by_form:.2f} Gcal)")

        if all(num(f"K{r}") == num(f"I{r}") for r in rows):
            add("volume-as-mass", name, f"K{rows[0]}:K{rows[-1]}", "tonnes are the cubic metres unchanged")
        for r, d in zip(rows, days):
            by_day[d] = (name, r, [num(f"{col}{r}") for col in READINGS])
            volume += num(f"Z{r}")
            mass += num(f"Z{r}") * water_density(num(f"AB{r}")) / 1000

    if volume:
        add("volume-as-mass", "all", "-", f"{volume:.0f} m3 written as tonnes; by density {mass:.0f} t ({mass / volume - 1:+.1%})")
    if meter:
        readings, fmt = meter
        both = [d for d in readings if d in by_day]
        wrong = [d for d in both if readings[d] != by_day[d][2]]
        for d in wrong:
            name, r, have = by_day[d]
            add("differs-from-meter", name, f"Y{r}:AC{r}", f"{d}: journal {have}, meter {readings[d]}")
        add("meter-file", "all", "-", f"{len(readings)} days, dates read as {fmt}; {len(both)} also in the journal, {len(wrong)} of them differ")
    return found


def main() -> int:
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("journal")
    p.add_argument("meter", nargs="?")
    p.add_argument("--json", action="store_true", help="print the findings as JSON")
    a = p.parse_args()
    found = check(read_workbook(a.journal), read_meter_csv(a.meter) if a.meter else None)
    if a.json:
        print(json.dumps(found, ensure_ascii=False, indent=1))
        return 0
    counts: dict[str, int] = {}
    for f in found:
        counts[f["check"]] = counts.get(f["check"], 0) + 1
        print(f"{f['check']:<19} {f['sheet']:<8} {f['cell']:<10} {f['finding']}")
    print("\n" + ", ".join(f"{k} {n}" for k, n in sorted(counts.items(), key=lambda x: -x[1])))
    return 0


if __name__ == "__main__":
    sys.exit(main())
