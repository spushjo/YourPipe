"""Read the customer's files in docs/discovery/sources. Standard library only; shares no code with the product or the kit."""
from __future__ import annotations

import csv
import datetime as dt
import xml.etree.ElementTree as ET
import zipfile
from dataclasses import dataclass
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCES = ROOT / "docs/discovery/sources"
WORKBOOK = SOURCES / "journal_reports_example.xlsx"
EXPORT = SOURCES / "one_input_example1.csv"
BY_HAND = SOURCES / "journal_by_hand_example.xlsx"

MAIN = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
REL = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id"


@dataclass(frozen=True)
class Reading:
    """What the meter reported for one day."""

    day: dt.date
    status: tuple[str, ...]
    hours: Decimal
    heat: Decimal
    v1: Decimal
    v2: Decimal
    t1: Decimal | None  # None: the meter stood still and its line says nothing (D-44)
    t2: Decimal | None
    line: int = 0
    m1: Decimal | None = None  # recorded by the meter itself (D-19)
    m2: Decimal | None = None
    constant: str | None = None  # the code with which the meter says that it used a constant for a sensor
    mwh: Decimal | None = None  # the heat as a meter counts it that doesn't count in Gcal (D-60)


def number(text: str | None) -> Decimal:
    """The number a person typed. Excel stores 67.07 as 67.069999999999993; the shortest text of the float is 67.07."""
    return Decimal(repr(float(text or 0))).quantize(Decimal("0.001")).normalize() + 0


def codes(text: str | None) -> tuple[str, ...]:
    return tuple(c for c in (text or "").split(";") if c and c != "Ok")


def excel_day(text: str) -> dt.date:
    if text[:2].isdigit() and text[2:3] == ".":
        return dt.datetime.strptime(text[:10], "%d.%m.%Y").date()
    return (dt.datetime(1899, 12, 30) + dt.timedelta(days=float(text))).date()


def workbook(path: Path = WORKBOOK) -> dict[str, dict[str, str]]:
    """Every sheet as {cell: stored text}, in the workbook's order."""
    with zipfile.ZipFile(path) as z:
        strings = ["".join(t.text or "" for t in si.iter(f"{MAIN}t")) for si in ET.fromstring(z.read("xl/sharedStrings.xml"))]
        target = {r.get("Id"): r.get("Target") for r in ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))}
        sheets: dict[str, dict[str, str]] = {}
        for s in ET.fromstring(z.read("xl/workbook.xml")).iter(f"{MAIN}sheet"):
            cells = {}
            for c in ET.fromstring(z.read("xl/" + target[s.get(REL)])).iter(f"{MAIN}c"):
                v = c.find(f"{MAIN}v")
                if v is not None and v.text is not None:
                    cells[c.get("r")] = strings[int(v.text)] if c.get("t") == "s" else v.text
            sheets[s.get("name")] = cells
    return sheets


def archive(cells: dict[str, str]) -> list[Reading]:
    """The meter archive pasted beside the form, columns V to AC. A typed date may be a month off (E-04), so days count on from the first."""
    rows = [r for r in range(15, 49) if cells.get(f"V{r}") and cells.get(f"Y{r}")]
    first = excel_day(cells[f"V{rows[0]}"])
    return [Reading(first + dt.timedelta(days=i), codes(cells.get(f"W{r}")), *(number(cells.get(f"{c}{r}")) for c in ("X", "Y", "Z", "AA", "AB", "AC")), line=r)
            for i, r in enumerate(rows)]


def export() -> list[Reading]:
    """The meter's own file. Its dates are month first: only so do they follow each other day by day."""
    with open(EXPORT, encoding="utf-8-sig", newline="") as fh:
        rows = list(csv.reader(fh))
    found = [Reading(dt.datetime.strptime(r[0].split()[0], "%m/%d/%Y").date(), codes(r[1]), *(Decimal(x) for x in r[2:8]), line=n)
             for n, r in enumerate(rows, 1) if n > 2 and r]
    assert all((b.day - a.day).days == 1 for a, b in zip(found, found[1:]))
    return found
