"""The generated blocks of the spec documents: name -> markdown. The numbers come from the expected cases, never from a hand."""
from __future__ import annotations

from collections import Counter
from decimal import Decimal as D


def table(head: list[str], rows: list[list[str]]) -> str:
    line = lambda cells: "| " + " | ".join(str(c) for c in cells) + " |"  # noqa: E731
    return "\n".join([line(head), line(["---"] * len(head)), *map(line, rows)])


def n(x: str | None, places: int = 2) -> str:
    return "–" if x is None else f"{D(x):,.{places}f}".replace(",", " ")


def day(p: dict, iso: str) -> dict:
    return next(d for d in p["days"] if d["day"] == iso)


def estimates(p: dict) -> str:
    found = [f"{d['day'][8:]}.{d['day'][5:7]} from {d['copied_from'][8:]}.{d['copied_from'][5:7]}" for d in p["days"] if d["source"] == "estimate"]
    return ", ".join(found) or "none"


def date(iso: str) -> str:
    y, m, d = iso.split("-")
    return f"{d}.{m}.{y}"


def density(c: dict) -> str:
    return table(["Temperature, °C", "Density, kg/m³"], [[r["temperature"], n(r["density"])] for r in c["density"]])


def mass_example(c: dict) -> str:
    d = day(c["journals"]["10.26 2"], "2026-10-21")
    v = c["volume_as_mass"]
    return (f"21 October 2026: {d['supply_volume']} m³ at {d['supply_temperature']} °C is {n(d['supply_mass'])} t; {d['return_volume']} m³ at {d['return_temperature']} °C is {n(d['return_mass'])} t. "
            f"Over all 13 sheets {n(v['supply_volume'], 1)} m³ of supply is {n(v['supply_mass'])} t, {v['percent'].lstrip('-')} % less than the old journal's tonnes.")


def periods_table(c: dict) -> str:
    rows = []
    for name, p in c["journals"].items():
        t = p["totals"]
        rows.append([f"`{name}`", f"{date(p['first_day'])} to {date(p['last_day'])}", len(p["days"]), estimates(p), n(t["heat"]), n(p["closing"]["heat"], 3), n(t["supply_mass"]), n(p["means"]["supply_temperature"]), n(p["means"]["return_temperature"])])
    return table(["Sheet", "Period", "Days", "Estimated days", "Heat, Gcal", "Closing heat", "Supply, t", "Mean t1", "Mean t2"], rows)


def comparison(c: dict) -> str:
    kinds = ["E-01", "E-03", "E-04", "E-05", "E-06", "E-08", "E-10"]
    rows, sums = [], Counter()
    for name, s in c["comparison"]["sheets"].items():
        k = Counter(f for d in s["differences"] for f in d["findings"])
        rows.append([f"`{name}`", s["compared"], s["same"], len(s["differences"]), *(k[f] or "" for f in kinds)])
        sums += k + Counter({"c": s["compared"], "s": s["same"], "d": len(s["differences"])})
    rows.append(["all", sums["c"], sums["s"], sums["d"], *(sums[f] for f in kinds)])
    return table(["Sheet", "Cells", "Same", "Different", *kinds], rows)


def october(c: dict) -> str:
    first, new = c["journals"]["10.26 2"], c["october_corrected"]
    rows = []
    for iso in ("2026-10-22", "2026-10-23"):
        a, b = day(first, iso), day(new, iso)
        rows.append([date(iso), f"{a['supply_volume']} m³, {a['heat']} Gcal, estimated from {date(a['copied_from'])}", f"{b['supply_volume']} m³, {b['heat']} Gcal, read"])
    for label, key, unit in (("Supply volume, period", "supply_volume", "m³"), ("Supply mass, period", "supply_mass", "t"), ("Heat, period", "heat", "Gcal")):
        rows.append([label, f"{n(first['totals'][key])} {unit}", f"{n(new['totals'][key])} {unit}"])
    rows.append(["Closing heat reading", n(first["closing"]["heat"], 3), n(new["closing"]["heat"], 3)])
    for label, key in (("Mean t1", "supply_temperature"), ("Mean t2", "return_temperature")):
        rows.append([f"{label}, days with readings", f"{n(first['means'][key])} °C over 16 days", f"{n(new['means'][key])} °C over 18 days"])
    return table(["October 2026, 6 to 23", "First journal", "Corrected journal"], rows)


def november(c: dict) -> str:
    p = c["november"]
    d = p["days"][-1]
    return (f"November runs from {date(p['first_day'])} to {date(p['last_day'])}. It opens with the corrected {n(p['opening']['heat'], 3)} Gcal. The file has 30 of its 31 days; {date(d['day'])} repeats {date(d['copied_from'])} "
            f"({d['heat']} Gcal, {d['supply_volume']} m³). Heat of the period {n(p['totals']['heat'])} Gcal, closing reading {n(p['closing']['heat'], 3)}, mean t1 {n(p['means']['supply_temperature'])} °C and t2 {n(p['means']['return_temperature'])} °C.")


def june(c: dict) -> str:
    off, failed = c["june_heat_off"], c["june_meter_failed"]
    row = lambda label, f: [label, f(off), f(failed)]  # noqa: E731
    return table(["June 2026, 26.05 to 22.06", "`heat_off` on all 8 days", "`meter_failed` on all 8 days"], [
        row("Hours worked, hours lost", lambda p: f"{n(p['totals']['hours_worked'])}, {n(p['totals']['hours_lost'])}"),
        row("Measured heat, Gcal", lambda p: n(p["totals"]["heat"])), row("Correction, Gcal", lambda p: n(p["correction"])),
        row("Heat of the period, Gcal", lambda p: n(p["period_heat"])), row("Closing heat reading", lambda p: n(p["closing"]["heat"], 3)),
        row("Mean t1 over the 21 days the meter worked, °C", lambda p: n(p["means"]["supply_temperature"]))])


def limit(c: dict) -> str:
    many, some = c["over_15_days"], c["exactly_15_days"]
    a, b = c["failed_15_days"], c["failed_16_days"]
    copies = [d["copied_from"] for d in some["days"] if d["source"] == "estimate"]
    lost = lambda p: n(str(sum(D(d["hours_lost"]) for d in p["days"] if d.get("cause") == "meter_failed")))  # noqa: E731
    return table(["October 2026, 6 to 23", "15 days missing (from 9 October)", "16 days missing (from 8 October)"], [
        ["Missing days", f"estimated from the {len(set(copies))} normal days there are since {date(min(copies))}; the last, {date(some['last_day'])}, starts over with {date(copies[-1])}", "left empty; none is estimated"],
        ["Heat measured and estimated, Gcal", n(some["totals"]["heat"]), n(many["totals"]["heat"])],
        ["Closing heat reading", n(some["closing"]["heat"], 3), n(many["closing"]["heat"], 3)],
        ["Heat of the period, Gcal", n(some["period_heat"]), f"{n(many['period_heat'])}, typed from the supplier's document (made-up figure)"]]) + "\n\n" + table(["Made up: every day has readings, and on the last days the meter failed for 12 of 24 hours", "15 such days", "16 such days"], [
        ["Lost hours of these days", lost(a), lost(b)], ["Correction, Gcal", n(a["correction"]), f"{n(b['correction'])}, because the supplier's heat takes its place"],
        ["Heat of the period, Gcal", n(a["period_heat"]), f"{n(b['period_heat'])}, typed from the supplier's document"]])


def estimate_error(c: dict) -> str:
    return table(["Last days hidden", "Error of repeating the last days", "Error of using the period's mean"], [[r["hidden_days"], f"{n(r['repeat_percent'], 1)} %", f"{n(r['mean_percent'], 1)} %"] for r in c["estimate_error"]])


def heat_check(c: dict) -> str:
    h = c["heat_check"]
    a, b = h["largest_difference"], h["largest_percent"]
    nov = [d for d in h["days"] if d["day"] in ("2026-11-09", "2026-11-11")]
    s = h["sizes"]
    return (f"Over {len(h['days'])} days with readings and heat the largest difference is {a['difference'].lstrip('-')} Gcal ({date(a['day'])}: meter {a['meter']}, computed {a['computed']}) and the largest share {b['percent'].lstrip('-')} % ({date(b['day'])}: {b['meter']} against {b['computed']}). "
            + " ".join(f"On {date(d['day'])} it is {d['difference'].lstrip('-')} Gcal ({d['meter']} against {d['computed']})." for d in nov)
            + f"\n\nThe return volume is above the supply volume on {s['return_above']} of {s['rows']} days, by {n(s['return_above_percent'])} % at most; the supply volume is above the return volume by {n(s['supply_above_percent'])} % at most.\n\n"
            + table(["If a profile", f"`heat_mismatch` asks on, of {s['warm']} days", "Then"], [
                ["is right", s["asks_as_it_is"], ""],
                ["takes GJ for Gcal", s["asks_gigajoules"], f"21 October 2026 would be {s['gigajoules_example']} against {s['computed_example']}"],
                ["exchanges t1 and t2", s["asks_temperatures_exchanged"], ""],
                ["exchanges V1 and V2", s["asks_volumes_exchanged"], f"`return_above_supply` asks on {s['back_volumes_exchanged']}"]]))


def elf_import(c: dict) -> str:
    rows = c["readings_export"]
    a, b = rows[0], rows[-1]
    s = lambda k: n(str(sum(D(r[k]) for r in rows)))  # noqa: E731
    return (f"Result: 34 readings, {date(a['day'])} to {date(b['day'])}, heat {s('heat')} Gcal, supply {s('supply_volume')} m³, return {s('return_volume')} m³, {s('hours_worked')} hours. "
            f"Line 3 is {date(a['day'])}: {a['heat']} Gcal, {a['supply_volume']} and {a['return_volume']} m³, {a['supply_temperature']} and {a['return_temperature']} °C, {a['hours_worked']} hours.")


def water(c: dict) -> str:
    w = c["water"]
    return "```\n" + w["file"].replace("\r\n", "\n") + "```\n\n" + table(["Day", "Total in the file, m³", "Volume of the day, m³"], [[f"{date(w['opening_day'])}, opening reading", w["opening"], ""]] + [[date(d), t, v] for d, t, v in zip(w["days"], w["cold_water_total"], w["cold_water_volume"])])


def money(c: dict) -> str:
    m = c["money"]
    return table(["Case, with made-up prices of 5 000 ₽ a year and 500 ₽ a month for a building", "Charged"], [
        ["Ten buildings for a year from 1 January 2027", f"{n(m['ten_buildings_year'])} ₽"],
        [f"An eleventh on 15 June 2027: {m['eleventh_days_left']} of {m['eleventh_term_days']} days are left, that day included", f"{n(m['eleventh_from_2027-06-15'])} ₽"],
        ["One more on 30 June 2027, the last day of a term of one month", f"{n(m['one_more_in_june_on_the_last_day'])} ₽"],
        ["Three more on the first day of that month", f"{n(m['three_more_on_the_first_day'])} ₽"]])


def codes(c: dict) -> str:
    k = c["comparison"]["codes"]
    return f"Of {k['days']} days with real readings in the 13 sheets {k['with_lost_hours']} have lost hours, and only {k['above_one_hour']} of them more than one hour."


BLOCKS = {"density": density, "mass-example": mass_example, "periods-table": periods_table, "comparison": comparison, "october": october, "november": november, "june": june,
          "limit-15-days": limit, "estimate-error": estimate_error, "heat-check": heat_check, "elf-import": elf_import, "water": water, "money": money, "lost-hours": codes}
