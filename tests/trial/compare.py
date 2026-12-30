"""Plays both months, and both ways of a correction, and compares every figure with tools/reference/expected/."""
import json
from decimal import Decimal

from client import *

failed = 0


def report(name, checked, wrong):
    global failed
    failed += bool(wrong)
    print(f"{'ok  ' if not wrong else 'BAD '} {name}: {checked} values" + "".join(f"\n       {w}" for w in wrong[:12]))


def expected(name): return json.loads((EXPECTED / f"{name}.json").read_text(encoding="utf-8"))


def same(a, b):
    if a is None or b is None:
        return a is None and b is None
    return Decimal(str(a)) == Decimal(str(b))


def statement(name, s):
    want, n, wrong = expected(name), 0, []

    def check(where, got, exp):
        nonlocal n
        n += 1
        if not (same(got, exp) if not isinstance(exp, (list, str)) or str(exp).replace("-", "", 1).replace(".", "", 1).isdigit() else got == exp):
            wrong.append(f"{where}: {got}, expected {exp}")

    for part in ("opening", "closing", "totals", "means"):
        for k, v in want[part].items():
            check(f"{part}.{k}", s["hours_lost"] if (part, k) == ("totals", "hours_lost") else s[part][k], v)
    for k in ("correction", "period_heat", "first_day", "last_day"):
        check(k, s[k], want[k])
    check("days", len(s["days"]), len(want["days"]))
    for g, w in zip(s["days"], want["days"]):
        for k, v in w.items():
            k_ours = "basis" if k == "estimated_from" else k
            if k_ours in g:
                check(f"{w['day']}.{k}", g[k_ours], v)
            else:
                check(f"{w['day']}.{k} (missing in ours)", None, v)
    check("settlements", len(s["settlements"]), len(want["settlements"]))
    for g, w in zip(s["settlements"], want["settlements"]):
        check("settled days", [d["day"] for d in g["days"]], w["days"])
        for part in ("estimated", "measured", "difference"):
            for k, v in w[part].items():
                check(f"settlement.{part}.{k}", g[part][k], v)
    report(name, n, wrong)


def form(name, journal):
    want, n, wrong = expected(name), 0, []
    book = workbook(ok("GET", f"/api/journals/{journal['id']}/xlsx", raw=True))
    sheet = book["Журнал"]
    for cell, v in want.items():
        if cell == "notes":
            continue
        n += 1
        got = sheet.get(cell)
        if v is not None and cell[0] == "B" and v[:2] == "20" and v[4] == "-":
            good = got is not None and as_date(got) == v
        elif v is not None and v.replace("-", "", 1).replace(".", "", 1).isdigit():
            good = got is not None and same(got, v)
        else:
            good = got == v
        if not good:
            wrong.append(f"{cell}: {got!r}, expected {v!r}")
    lines = [v for k, v in sorted(book.get("Пояснения", {}).items(), key=lambda x: int(x[0][1:])) if k != "A1"]
    n += len(want["notes"])
    if lines != want["notes"]:
        wrong += [f"line {i}: {a!r}, expected {b!r}" for i, (a, b) in enumerate(zip(lines + [None] * 9, want["notes"] + [None] * 9)) if a != b]
    pdf = ok("GET", f"/api/journals/{journal['id']}/pdf", raw=True)
    if not pdf.startswith(b"%PDF"):
        wrong.append("no PDF")
    report(name, n, wrong)


if __name__ == "__main__":
    # October with two estimated days, November with the line for them
    reset(); today("2026-10-24"); upload(HISTORY, "archive_oct.csv")
    statement("october", period("2026-10")["statement"])
    october = close_and_send("2026-10", "2026-10-24")
    form("form_october", october)
    today("2026-11-23"); export = upload(EXPORT, "one_input_example1.csv")
    got = {l["day"]: l for l in file(export["id"])["result"]["lines"]}
    wrong = [f"{w['day']}.{k}" for w in expected("readings_export") for k in ("heat", "supply_volume", "return_volume", "supply_temperature", "return_temperature", "hours_worked")
             if not same(got[w["day"]]["values"][k], w[k])]
    report("readings_export", len(got) * 6, wrong + ([] if len(got) == 34 else ["not 34 days"]))
    statement("november", period("2026-11")["statement"])
    form("form_november", close_and_send("2026-11", "2026-11-23"))
    statement("november", period("2026-11")["statement"])

    # Made up: the file has another value for 21 October, so October is corrected
    reset(); today("2026-10-24"); upload(HISTORY); close_and_send("2026-10", "2026-10-24")
    today("2026-11-24"); upload(edit(EXPORT, 4, 3, "2.79"))
    p = period("2026-10")
    assert p["state"] == "stale" and p["correction"]["number"] == 1, p["state"]
    corrected = close_and_send("2026-10", "2026-11-24")
    statement("october_corrected", period("2026-10")["statement"])
    form("form_october_corrected", corrected)
    p = period("2026-11")["statement"]
    # The reference stands on 23 November; on the 24th the figures of a period that ended on the 23rd are the same.
    statement("november_after_corrected", p)

    # October was closed and not handed over, and is closed anew
    reset(); today("2026-10-24"); upload(HISTORY); assert close("2026-10")[0] == 200; ready("2026-10")
    today("2026-11-23"); upload(EXPORT)
    p = period("2026-10")
    assert p["state"] == "closed" and p["correction"] and not p["correction"]["forced"]
    assert close("2026-10")[0] == 200
    assert ready("2026-10")["number"] == 0
    statement("october_remade", period("2026-10")["statement"])
    statement("november_after_remade", period("2026-11")["statement"])

    # Two days missing inside
    reset(); today("2026-10-24")
    lines = HISTORY.decode("utf-8-sig").splitlines()
    upload(("\n".join(l for l in lines if not l.startswith(("10/12/2026", "10/13/2026"))) + "\n").encode())
    s = period("2026-10")["statement"]
    print("     the gap inside:", [d["heat"] for d in s["days"] if d["day"] in ("2026-10-12", "2026-10-13")], s["period_heat"], "Gcal, expected 2.60 twice")
    statement("october_gap_inside", s)
    print("\nAll the same." if not failed else f"\n{failed} differ.")
    raise SystemExit(bool(failed))
