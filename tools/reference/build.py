"""Compute the expected numbers, write them to expected/*.json and into the generated blocks of docs/. With --check: fail when either is stale."""
from __future__ import annotations

import json
import re
import sys
from dataclasses import replace
from pathlib import Path

import datetime as dt

from cases import all_cases, failing, history, june, june_corrected, messy, missing, november, october, other_file, settled_with_lost_hours
from compare import codes_without_mark, compare, prove
from first import first_day
from form import form
from meters import export_second_model, meter_cases
from paying import paying
from public import site
from read import ROOT
from render import BLOCKS
from round import month_round
from second_form import second_form_cases

EXPECTED = Path(__file__).parent / "expected"
BLOCK = re.compile(r"(<!-- BEGIN GENERATED: ([a-z0-9-]+) -->\n).*?(<!-- END GENERATED -->)", re.S)


def main(check: bool) -> int:
    cases = all_cases() | {"comparison": {"sheets": compare(), "codes": codes_without_mark()}}
    first, corrected = october()[0], october(other_file())[1]
    start = {"opening": "последний журнал в Excel"}
    document = "расчёт № 7 от 30.10.2026"  # made up, like every text a person types in these forms
    split = ((dt.date(2026, 10, 6), "начало отопления"),)
    shorter = replace(first, last=dt.date(2026, 10, 20), days=first.days[:15])  # the meter turned out to have ended on the 20th
    about_june = {"moved": (dt.date(2026, 6, 23), "по просьбе поставщика"), "opening": "табло прибора"}
    cases |= {"form_october": form(first, **start), "form_october_corrected": form(corrected, dt.date(2026, 11, 24), replaces=(first, 1, dt.date(2026, 10, 24)), **start), "form_november": form(november(first)),
              "form_november_corrected": form(november(corrected, other_file()), dt.date(2026, 11, 25), replaces=(november(first), 1, dt.date(2026, 11, 24))),
              "form_october_shortened": form(shorter, dt.date(2026, 11, 24), replaces=(first, 1, dt.date(2026, 10, 24)), **start),
              "form_june": form(june("meter_failed"), **about_june),
              "form_june_corrected": form(june_corrected(), dt.date(2026, 7, 6), replaces=(june("heat_off"), 1, dt.date(2026, 6, 23)), **about_june),
              "form_supplier_heat": form(missing(dt.date(2026, 10, 8), "40.00"), document=document, splits=split),
              "form_supplier_heat_corrected": form(october()[1], dt.date(2026, 11, 24), replaces=(missing(dt.date(2026, 10, 8), "40.00"), 1, dt.date(2026, 11, 2)), splits=split),
              "form_failed_10_days": form(failing(dt.date(2026, 10, 14)), **start),
              "form_failed_10_days_supplier": form(failing(dt.date(2026, 10, 14), supplier="26.40", typed="прибор снят в ремонт"), document=document, **start),
              "form_failed_16_days": form(failing(dt.date(2026, 10, 8), supplier="41.00"), document=document, **start),
              "form_november_lost_hours": form(settled_with_lost_hours()[0]),
              "form_october_lost_hours": form(settled_with_lost_hours()[1], dt.date(2026, 11, 24), replaces=(first, 1, dt.date(2026, 10, 24)), **start),
              "form_october_last_of_meter": form(october()[1], dt.date(2026, 11, 24), replaces=(first, 1, dt.date(2026, 10, 24)), **start)}
    cases |= meter_cases() | second_form_cases() | {"month_round": month_round(), "first_day": first_day(), "money": paying(), "site": site()}
    files = {EXPECTED / f"{name}.json": json.dumps(value, ensure_ascii=False, indent=1) + "\n" for name, value in cases.items()}
    files[EXPECTED / "history.csv"] = history()
    files[EXPECTED / "export_messy.csv"] = messy()
    files[EXPECTED / "export_second_model.csv"] = export_second_model()
    problems = [f"compare.py does not notice a broken rule: {what}" for what in prove()]
    for doc in sorted((ROOT / "docs").rglob("*.md")):
        old = doc.read_text(encoding="utf-8")
        unknown = {m[2] for m in BLOCK.finditer(old)} - set(BLOCKS)
        if unknown or old.count("<!-- BEGIN GENERATED") != len(BLOCK.findall(old)):
            problems.append(f"{doc.relative_to(ROOT).as_posix()}: a generated block has no known name or no end {sorted(unknown)}")
            continue
        files[doc] = BLOCK.sub(lambda m: f"{m[1]}{BLOCKS[m[2]](cases)}\n{m[3]}", old)
    stale = [p for p, new in files.items() if not p.exists() or p.read_text(encoding="utf-8") != new]
    stray = [p for p in EXPECTED.glob("*") if p not in files]
    problems += [f"{p.relative_to(ROOT).as_posix()}: nothing computes this file" for p in stray]
    if check:
        problems += [f"{p.relative_to(ROOT).as_posix()}: stale; run make reference" for p in stale]
    elif not problems:
        EXPECTED.mkdir(exist_ok=True)
        for p in stale:
            p.write_text(files[p], encoding="utf-8", newline="\n")
            print("wrote", p.relative_to(ROOT).as_posix())
    print("\n".join(problems) or f"reference: {len(cases)} files and every generated block are current")
    return bool(problems)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main("--check" in sys.argv[1:]))
