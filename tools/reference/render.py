"""The generated blocks of the spec documents: name -> markdown. The numbers come from the expected cases, never from a hand."""
from __future__ import annotations

import datetime as dt
from collections import Counter
from decimal import ROUND_HALF_UP, Decimal as D


def table(head: list[str], rows: list[list[str]]) -> str:
    line = lambda cells: "| " + " | ".join(str(c) for c in cells) + " |"  # noqa: E731
    return "\n".join([line(head), line(["---"] * len(head)), *map(line, rows)])


def n(x: str | None, places: int = 2) -> str:
    return "–" if x is None else f"{D(x):,.{places}f}".replace(",", " ")


def day(p: dict, iso: str) -> dict:
    return next(d for d in p["days"] if d["day"] == iso)


def estimates(p: dict) -> str:
    found = [d for d in p["days"] if d["source"] == "estimate"]
    if not found:
        return "none"
    a, b, sources = date(found[0]["day"])[:5], date(found[-1]["day"])[:5], ", ".join(date(x)[:5] for x in found[0]["estimated_from"])
    return f"{a if a == b else f'{a} to {b}'} from {sources}"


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


def start(c: dict) -> str:
    o = c["october"]["opening"]
    return f"heat {n(o['heat'])} Gcal, supply {n(o['supply_volume'])} m³, return {n(o['return_volume'])} m³, {n(o['hours_worked'])} hours, masses 0"


def difference(x: str, places: int = 2) -> str:
    return ("+" if D(x) > 0 else "−" if D(x) < 0 else "") + n(str(abs(D(x))), places)


def october(c: dict) -> str:
    p, gap = c["october"], c["october_gap_inside"]
    rows = [[f"{date(d)[:5]} read", *(n(day(p, d)[k]) for k in ("heat", "supply_volume", "supply_mass", "supply_temperature"))] for d in day(p, "2026-10-22")["estimated_from"]]
    est = day(p, "2026-10-22")
    rows.append(["**22.10 and 23.10, each: the mean**", *(f"**{n(est[k])}**" for k in ("heat", "supply_volume", "supply_mass", "supply_temperature"))])
    inside, real = day(gap, "2026-10-12"), [day(p, f"2026-10-{x}")["heat"] for x in (12, 13)]
    apart = [D(day(p, d)["temperature_difference"]) for d in est["estimated_from"]]
    mean = (sum(apart) / len(apart)).quantize(D("0.01"), ROUND_HALF_UP)
    return (table(["October 2026", "Heat, Gcal", "Supply, m³", "Supply, t", "t1, °C"], rows)
            + f"\n\nTheir t1 − t2 is {n(est['supply_temperature'])} − {n(est['return_temperature'])} = {n(est['temperature_difference'])}, while the mean of the three days' differences is {n(str(mean))}."
            + f"\n\nSixteen days read give {n(str(D(p['totals']['heat']) - 2 * D(est['heat'])))} Gcal, the period {n(p['totals']['heat'])}. If 12 and 13 October were missing as well, each would be {n(inside['heat'])}, the mean of the 11th and the 14th; the meter read {n(real[0])} and {n(real[1])}.")


def settled(c: dict) -> str:
    s = c["november"]["settlements"][0]
    keys = [("heat", "Heat, Gcal"), ("supply_volume", "Supply, m³"), ("return_volume", "Return, m³"), ("supply_mass", "Supply, t"), ("return_mass", "Return, t")]
    p = c["november"]
    return table(["22 and 23 October 2026", *(label for _, label in keys)], [
        ["estimated, in October's journal", *(n(s["estimated"][k]) for k, _ in keys)], ["measured, from November's file", *(n(s["measured"][k]) for k, _ in keys)],
        ["difference, in November's journal", *(difference(s["difference"][k]) for k, _ in keys)], ["November's own 31 days", *(n(p["totals"][k]) for k, _ in keys)],
        ["**November in all**", *(f"**{n(str(D(p['totals'][k]) + D(s['difference'][k])))}**" for k, _ in keys)]])


def per_day(c: dict) -> str:
    each = lambda p: D(p["totals"]["heat"]) / len(p["days"])  # noqa: E731
    a, b = each(c["october"]), each(c["november"])
    return f"November {n(str(b))} Gcal a day, October {n(str(a))}: +{n(str((b / a - 1) * 100), 0)} %."


def three_ways(c: dict) -> str:
    rows = []
    for label, a, b in (("October was sent with the estimate", "october", "november"), ("October was closed, not sent, and closed anew", "october_remade", "november_after_remade"), ("Made up: the file also has 2.79 instead of 2.81 on 21 October, so October is corrected", "october_corrected", "november_after_corrected")):
        o, p = c[a], c[b]
        s = p["settlements"]
        rows.append([label, n(o["period_heat"]), n(o["closing"]["heat"]), difference(s[0]["difference"]["heat"]) if s else "no line", n(p["period_heat"]), n(p["closing"]["heat"]), n(str(D(o["period_heat"]) + D(p["period_heat"])))])
    return table(["Case", "October, Gcal", "closes at", "Line in November", "November, Gcal", "closes at", "Both months"], rows)


def journey(c: dict) -> str:
    """The two months of the first journey, from what was read to what the next month opens with."""
    o, p = c["october"], c["november"]
    estimated = lambda x: [d for d in x["days"] if d["source"] == "estimate"]  # noqa: E731
    heat = lambda days: sum((D(d["heat"]) for d in days), D(0))  # noqa: E731
    lost = [d for d in p["days"] if D(d["hours_lost"] or 0) > 0]
    rows = [["Days", *(f"{date(x['first_day'])} to {date(x['last_day'])}, {len(x['days'])} days" for x in (o, p))],
            ["Read", *(f"{n(str(D(x['totals']['heat']) - heat(estimated(x))))} Gcal over {len(x['days']) - len(estimated(x))} days" for x in (o, p))],
            ["Estimated", *(f"{n(str(heat(estimated(x))))} Gcal, " + (f"{len(estimated(x))} days" if len(estimated(x)) > 1 else f"the {estimated(x)[0]['day'][8:]}rd") for x in (o, p))],
            ["Line for the month before", "none", f"{difference(p['settlements'][0]['difference']['heat'])} Gcal"],
            ["**On the journal**", *(f"**{n(x['period_heat'])} Gcal**" for x in (o, p))],
            ["The next month opens at", *(f"{n(x['closing']['heat'])} Gcal" for x in (o, p))]]
    return table(["", "October 2026", "November 2026"], rows) + f"\n\nLost hours: {', '.join(n(x['hours_lost']) + ' on ' + date(x['day']) for x in lost)}, below the hour that asks for a cause."


def what_changed(c: dict) -> str:
    """The first lines of the second sheet of November's corrected journal: only sums, because no day of November changed."""
    lines = c["form_november_corrected"]["notes"]
    last = next(i for i, line in enumerate(lines) if line.startswith("Тепло за период всего"))
    return "```text\n" + "\n".join(lines[1:last + 1]) + "\n```"


def june(c: dict) -> str:
    off, failed = c["june_heat_off"], c["june_meter_failed"]
    row = lambda label, f: [label, f(off), f(failed)]  # noqa: E731
    return table(["June 2026, 26.05 to 22.06", "`heat_off` on all 8 days", "`meter_failed` on all 8 days"], [
        row("Hours worked, hours lost", lambda p: f"{n(p['totals']['hours_worked'])}, {n(p['totals']['hours_lost'])}"),
        row("Measured heat, Gcal", lambda p: n(p["totals"]["heat"])), row("Correction, Gcal", lambda p: n(p["correction"])),
        row("Heat of the period, Gcal", lambda p: n(p["period_heat"])), row("Closing heat reading", lambda p: n(p["closing"]["heat"], 3)),
        row("Mean t1 over the 21 days the meter worked, °C", lambda p: n(p["means"]["supply_temperature"]))])


def hard_october(c: dict) -> str:
    """October 2026 in every hard way: what was measured stays, and one figure is added to it."""
    def row(label: str, name: str) -> list[str]:
        p = c[name]
        guessed = [d for d in p["days"] if d["source"] == "estimate"]
        estimated = sum((D(d["heat"]) for d in guessed), D(0))
        waits, given = p.get("waits_for_supplier_heat"), p["supplier_heat"]
        return [label, n(str(D(p["totals"]["heat"]) - estimated)), n(str(estimated)) if guessed else "", n(p["correction"]) if D(p["correction"]) else "",
                n(str(sum(map(D, given.values())))) if given else "asked for" if waits else "", f"**{n(p['period_heat'])}**" if p["period_heat"] else "not known yet", n(p["closing"]["heat"])]
    lost = lambda name: n(c[name]["totals"]["hours_lost"], 0)  # noqa: E731
    return table(["6 to 23 October 2026", "Measured", "Estimated", "Point 61", "Supplier's figure", "Heat of the period", "Closes at"], [
        row(f"broken from the 14th, {lost('failed_10_days')} lost hours", "failed_10_days"), row("the same, with the supplier's figure", "failed_10_days_supplier"),
        row("the file ends on the 21st, and the keeper says it ran again", "failed_then_unread"),
        row(f"broken on 15 whole days, {lost('failed_15_days')} hours", "failed_15_days"), row(f"broken on 16 whole days, {lost('failed_16_days')} hours", "failed_16_days"),
        row(f"broken for half of each of 16 days, {lost('failed_16_half_days')} hours", "failed_16_half_days"),
        row("15 days not read", "exactly_15_days"), row("16 days not read", "over_15_days"), row("their readings come after all", "october_remade")])


def heat_jumps(c: dict) -> str:
    j = c["heat_jumps"]
    days = [f"{date(x['day'])}, {n(x['before'])} to {n(x['heat'])} Gcal ({difference(x['percent'], 0)} %)" for x in j["jumps"]]
    return f"Among {j['pairs']} pairs of days this happens on {len(days)}: {'; '.join(days)}."


def late_lost_hours(c: dict) -> str:
    sent, line, fixed, after = c["october"], c["november_lost_hours"], c["october_lost_hours"], c["november_after_lost_hours"]
    d = day(fixed, "2026-10-22")
    return table([f"22 October 2026: {d['hours_worked']} hours worked, {n(d['heat'])} Gcal", "The heat was off", "The meter failed"], [
        ["October", f"stays as it was sent, {n(sent['period_heat'])}", f"corrected journal, {n(fixed['period_heat'])}, of it {n(fixed['correction'])} by point 61"],
        ["Line in November", difference(line["settlements"][0]["difference"]["heat"]), "none"],
        ["Heat of November", n(line["period_heat"]), n(after["period_heat"])], ["November closes at", n(line["closing"]["heat"]), n(after["closing"]["heat"])]])


def heat_check(c: dict) -> str:
    h = c["heat_check"]
    a, b = h["largest_difference"], h["largest_percent"]
    nov = [d for d in h["days"] if d["day"] in ("2026-11-09", "2026-11-11")]
    s = h["sizes"]
    return (f"Over {len(h['days'])} days with readings and heat the largest difference is {a['difference'].lstrip('-')} Gcal ({date(a['day'])}: meter {a['meter']}, computed {a['computed']}) and the largest share {b['percent'].lstrip('-')} % ({date(b['day'])}: {b['meter']} against {b['computed']}). "
            + " ".join(f"On {date(d['day'])} it is {d['difference'].lstrip('-')} Gcal ({d['meter']} against {d['computed']})." for d in nov)
            + f"\n\nMore mass came back than went in on {s['return_above']} of {s['flowing']} days with flow, by {n(s['return_above_percent'])} % at most, and less by {n(s['supply_above_percent'])} % at most, so `mass_balance` notes {s['balance_notes']} days. Over each of the {s['balance_periods']} periods the balance lies between {difference(s['balance_lowest'])} and {difference(s['balance_highest'])} %, and it asks in {s['balance_asks']}.\n\n"
            + table(["If a profile", f"`heat_mismatch` asks on, of {s['warm']} days", "Then"], [
                ["is right", s["asks_as_it_is"], ""],
                ["takes GJ for Gcal", s["asks_gigajoules"], f"21 October 2026 would be {s['gigajoules_example']} against {s['computed_example']}"],
                ["exchanges t1 and t2", s["asks_temperatures_exchanged"], ""],
                ["exchanges V1 and V2", s["asks_volumes_exchanged"], "on the other days nothing notices, `mass_balance` neither: whoever makes a profile has to look at the titles"]]))


def elf_import(c: dict) -> str:
    rows = c["readings_export"]
    a, b = rows[0], rows[-1]
    s = lambda k: n(str(sum(D(r[k]) for r in rows)))  # noqa: E731
    return (f"Result: 34 readings, {date(a['day'])} to {date(b['day'])}, heat {s('heat')} Gcal, supply {s('supply_volume')} m³, return {s('return_volume')} m³, {s('hours_worked')} hours. "
            f"Line 3 is {date(a['day'])}: {a['heat']} Gcal, {a['supply_volume']} and {a['return_volume']} m³, {a['supply_temperature']} and {a['return_temperature']} °C, {a['hours_worked']} hours.")


def water(c: dict) -> str:
    w = c["water"]
    return "```\n" + w["file"].replace("\r\n", "\n") + "```\n\n" + table(["Day", "Total in the file, m³", "Volume of the day, m³"], [[f"{date(w['opening_day'])}, opening reading", w["opening"], ""]] + [[date(d), t, v] for d, t, v in zip(w["days"], w["cold_water_total"], w["cold_water_volume"])])


def shares(c: dict) -> str:
    """12 and 13 October 2026 without lines, estimated and, if the file has running totals, spread."""
    read, guess, share = c["october"], c["october_gap_inside"], c["october_gap_with_totals"]
    late = c["november_spread_over_end"]
    first = late["settlements"][0]["measured"]["heat"]
    whole = str(D(first) + sum(D(d["heat"]) for d in late["days"] if d["source"] == "spread"))
    row = lambda label, p: [label, *(n(day(p, f"2026-10-{x}")["heat"]) for x in (12, 13)), n(p["period_heat"])]  # noqa: E731
    return (table(["Heat, Gcal", "12 October", "13 October", "October in all"], [row("the meter read", read), row("estimated: the mean of the 11th and the 14th", guess), row("spread: the file has running totals", share)])
            + f"\n\nMade up: October was sent with {n(late['settlements'][0]['estimated']['heat'])} estimated for its last two days, and the next file has totals but begins on 27 October. The meter counted {n(whole)} Gcal from the 22nd to the 26th, {n(first)} of it for the 22nd and 23rd: November has the line {difference(late['settlements'][0]['difference']['heat'])}.")


def hand(c: dict) -> str:
    h = c["read_by_hand"]
    span = lambda p: f"{date(p['first_day'])[:5]} to {date(p['last_day'])}"  # noqa: E731
    row = lambda label, p: [label, span(p), n(p["totals"]["heat_mwh"]), n(p["opening"]["heat"]), n(p["closing"]["heat"]), f"**{n(p['period_heat'])}**"]  # noqa: E731
    days = Counter(n(d["heat"]) for d in h["whole"]["days"])
    opens, closes, read = h["whole"]["opening"]["heat_mwh"], h["whole"]["closing"]["heat_mwh"], h["first_part_read"]["closing"]["heat_mwh"]
    return (table(["Heat", "Period", "MWh counted", "Opens at, Gcal", "Closes at, Gcal", "Gcal of the period"], [
        row(f"the display shows {n(opens)}, then {n(closes)} MWh", h["whole"]), row("split, nobody read on 5 October", h["first_part"]), row("", h["second_part"]), row(f"split, {n(read)} read on 5 October", h["first_part_read"]), row("", h["second_part_read"])])
        + f"\n\nIn the first row {' and '.join(f'{k} days have {v}' for v, k in sorted(days.items()))}.")


def hand_hours(c: dict) -> str:
    """Hours that don't fit, and what the keeper's word that the meter failed adds (D-61)."""
    h = c["read_by_hand"]
    row = lambda label, p: [label, f"{n(p['totals']['hours_worked'], 0)} of {24 * len(p['days'])}", n(p["totals"]["hours_lost"], 0), n(p["correction"]), f"**{n(p['period_heat'])}**"]  # noqa: E731
    return table(["", "Hours counted", "Lost hours", "Point 61 adds, Gcal", "Gcal of the period"], [
        row("October 2025, the keeper says nothing", h["too_many_hours"]), row("January 2026, the keeper says nothing", h["too_few_hours"]),
        row("January 2026, it failed on 24 December", h["failed_one_day"]), row("January 2026, it failed from 24 to 26 December", h["failed_three_days"])])


def second_form(c: dict) -> str:
    """The rows by which the journals of two months fit together."""
    def rows(label: str, name: str) -> list[list[str]]:
        f = c[name]
        end = max(int(k[1:]) for k in f if k[0] == "A" and k[1:].isdigit() and int(k[1:]) < 46)
        cells = lambda r: [n(f[f"{k}{r}"]) if f[f"{k}{r}"] else "empty" for k in "BCEI"]  # noqa: E731
        return [[f"{label}, row 10: {date(f['A10'])}", *cells(10)], [f"last day, row {end}: {date(f[f'A{end}'])}", *cells(end)], ["`Итого`, row 46", *cells(46)]]
    return table(["", "MWh", "Gcal", "V1, m³", "Hours"], rows("the sample's November in this form", "second_form_november") + rows("read by hand, 6 to 23 October", "second_form_read_by_hand"))


def open_system(c: dict) -> str:
    d, m = c["open_system"]["day"], c["open_system"]["november_means"]
    row = lambda label, x: [label, n(x["supply_temperature"]), n(x["return_temperature"]), n(x["temperature_difference"])]  # noqa: E731
    return (f"4 May 2023, a building in Vladivostok: {d['supply_mass']} t at {d['supply_temperature']} °C in, {d['return_mass']} t at {d['return_temperature']} °C back, cold water {d['cold_water_temperature']} °C. The meter says {n(d['heat'])} Gcal, the open formula {n(d['open_formula'])}, the closed one {n(d['closed_formula'])}.\n\n"
            + table(["Means of November 2026 in the sample, °C", "t1", "t2", "t1 − t2"], [row("closed: plain", m["plain"]), row("if it were open: weighted by mass", m["weighted"])]))


def second_model(c: dict) -> str:
    p = c["second_model"]["1"]
    sign = {"spread": "spread", "reading": ""}
    rows = [[date(d["day"])[:5], n(d["heat"]), n(d["supply_volume"]), n(d["supply_mass"]), n(d["hours_worked"], 0), "used a constant for a sensor" if d.get("constant") else "stood still" if d["hours_worked"] == "0" else sign[d["source"]]] for d in p["days"]]
    return table(["Input 1, October 2026", "Heat, Gcal", "Supply, m³", "Supply, t", "Hours", "The day"], rows)


def money(c: dict) -> str:
    m = c["money"]["charged"]
    one = m["one_more"]
    return table(["Case", "Charged"], [
        ["Ten buildings for a year from 01.01.2027", f"{n(m['ten_for_a_year'])} ₽"],
        [f"An eleventh on {date(one['day'])}: {one['days_left']} of {one['days']} days are left", f"{n(one['amount'])} ₽"],
        ["One more on the last day of June, in a term of that month", f"{n(m['last_day_of_june'])} ₽"]])


def returned(c: dict) -> str:
    r = c["money"]["returned"]
    early, late = r["after_100_days"], r["with_one_more"]
    return table(["Ten buildings, paid for all of 2027", "Days left", "Given back"], [
        [f"they leave after 100 days, the last one {date(early['last_day'])}", early["days_left"], f"{n(early['amount'])} ₽"],
        [f"an eleventh was added on {date(c['money']['charged']['one_more']['day'])}; the last day is {date(late['last_day'])}", late["days_left"], f"{n(late['of_the_ten'])} ₽ of the first payment, {n(late['of_the_eleventh'])} ₽ of the second"]])


def trials(c: dict) -> str:
    return table(["Began on 01.10.2026", "Last day of the trial", "Everything works until"], [[t["about"], date(t["last_day"]), date(t["works_until"])] for t in c["money"]["trials"]])


def works_until(c: dict) -> str:
    return table(["Paid until", *(date(r["paid_until"]) for r in c["money"]["works_until"])], [["Everything works until", *(date(r["works_until"]) for r in c["money"]["works_until"])]])


def terms(c: dict) -> str:
    return table(["Paid", "On", "Bought", "The term"], [[t["about"], date(t["paid_on"]), f"a {t['length']}", f"{date(t['first_day'])} to {date(t['last_day'])}"] for t in c["money"]["terms"]])


def invoices(c: dict) -> str:
    i = c["money"]["invoice_from"]
    return f"At today's prices that is from {i['month']['units']} buildings by the month ({n(i['month']['amount'])} ₽) or {i['year']['units']} by the year ({n(i['year']['amount'])} ₽)."


def codes(c: dict) -> str:
    k = c["comparison"]["codes"]
    p, failed = c["september_heat_off"], c["september_meter_failed"]
    lost = [d for d in p["days"] if D(d["hours_lost"])]
    asked = [d for d in lost if D(d["hours_lost"]) > 1]
    return (f"Of {k['days']} days with real readings in the 13 sheets {k['with_lost_hours']} have lost hours, and only {k['above_one_hour']} of them more than one hour. "
            f"{date(p['first_day'])} to {date(p['last_day'])} lost {n(p['totals']['hours_lost'])} hours on {len(lost)} days. Only {', '.join(date(d['day']) for d in asked)} needs a cause, and \"the meter failed\" adds {n(failed['correction'])} Gcal to {n(p['period_heat'])}.")


def screen(c: dict) -> str:
    s = c["screen"]
    code = lambda x: f"`{x}`" if x else "nothing"  # noqa: E731
    taken = [[code(r["typed"]), n(r["value"]).replace(".", ",") if r["value"] else "asks"] for r in s["typed_numbers"]]
    taken += [[code(r["typed"]), date(r["day"]) if r["day"] else "asks"] for r in s["typed_days"]]
    written = [[r["value"] or "none", r["shown"] or "no figure but a word, for a day `нет данных`"] for r in s["shown_numbers"]]
    written += [[f"{r['first_day']} to {r['last_day']}", r["shown"]] for r in s["shown_periods"]]
    return table(["Typed", "Is"], taken) + "\n\n" + table(["Stored", "Is shown as"], written)


GROUPS = ["decide", "wait", "close", "earlier", "send", "running", "done"]


def groups(c: dict) -> str:
    """The periods whose group one gets wrong most easily, in the order of the page."""
    rows = sorted(c["month_round"]["periods"], key=lambda r: GROUPS.index(r["group"]))
    return table(["On 24 October 2026", "Group"], [[r["about"], f"`{r['group']}`"] for r in rows])


def after_upload(c: dict) -> str:
    n = c["month_round"]["after_upload"]
    return (f"{n['buildings']} buildings: for {n['nothing_read']} nothing is read, for {n['ends_early']} the archive ends too early, {n['days_missing_inside']} lacks a day in between, "
            f"{n['complete']} have every day, {n['needs_no_file']} need no file, for {n['running']} the period still runs, {n['without_period']} has no period.")


def due_mails(c: dict) -> str:
    week = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    named = lambda iso: f"{week[dt.date.fromisoformat(iso).weekday()]}, {date(iso)}"  # noqa: E731
    return table(["The period ends on", "Due day", "Due", "The mail names it on"], [[date(r["last_day"]), r["due_day"], named(r["due_date"]), "; ".join(map(named, r["mails"]))] for r in c["month_round"]["due"]])


def first_periods(c: dict) -> str:
    note = {"sheet 10.26": "", "sheet 10.26 2": "", "sheet 06.26": "; one day if the first closing day counted", "made up": ""}
    return table(["The old journal ends on", "Closing day", "First period", "Days"], [
        [date(p["opening_day"]) + (f", `{p['source'][6:]}`" if p["source"] != "made up" else ""), "the last" if p["closing_day"] == 31 else p["closing_day"],
         f"{date(p['first_day'])} to {date(p['last_day'])}", f"{p['days']}{note[p['source']]}"] for p in c["first_day"]["first_periods"]])


def typed_totals(c: dict) -> str:
    return "; ".join(f"`{t['typed']}` " + (f"is {t['value'].replace('.', ',')}" if t["value"] else "asks") for t in c["first_day"]["typed_totals"]) + "."


def old_journal(c: dict) -> str:
    o = c["first_day"]["old_journals"]
    early, late, last = o["opening_day_one_early"], o["opening_day_one_late"], o["last_sheet"]
    return table(["If the opening day is typed", "Then", "Of what residents pay for"], [
        ["04.10.2026 for 05.10.2026", f"{date(early['day'])} is in the old journal and in ours", f"{n(early['heat_in_two_journals'])} Gcal twice"],
        ["06.10.2026 for 05.10.2026", f"{date(late['day'])} is in no journal", f"{n(late['heat_in_no_journal'])} Gcal never"],
        ["right, but an opening reading is wrong", "both totals on the paper are off by the same", "nothing, if the days come from a file"]])


def verification(c: dict) -> str:
    v = c["first_day"]["verification"]
    span = lambda d: f"{date(d[0])[:5]} to {date(d[-1])}, {len(d)} days" if d else "none"  # noqa: E731
    dates = lambda x: "; ".join(f"{date(a)} to {date(b)}" for a, b in x["verifications"]) or "not entered"  # noqa: E731
    return table(["Verified", "Warned on", f"Days without, in the period {date(v['first_day'])[:5]} to {date(v['last_day'])}"], [
        [dates(x), ", ".join(map(date, x["warned_on"])) or "never", span(x["days_without"])] for x in v["cases"]])


def site(c: dict) -> str:
    s = c["site"]
    nov, line, t, p61, new = s["november"], s["line_in_december"], s["mean_supply_temperature"], s["point_61"], s["replacement"]
    guess, failed = [d for d in nov["days"] if d["source"] == "estimate"], p61["meter_failed"]
    check, rows = s["window"]["to_check"], s["window"]["buildings"]
    return table(["Page", "What the example says"], [
        ["`/`", f"six buildings with {', '.join(n(r['heat']) for r in rows)} Gcal; on {date(check['day'])} the file of the first has {n(check['heat_in_file'])}, and {n(check['computed_heat'])} follow from volume and temperatures: {n(check['period_heat_before'])} before the day is corrected"],
        ["`/spravka/net-pokazaniy/`", f"November is {n(nov['period_heat'])} Gcal, of it {n(line['estimated']['heat'])} for {estimates(nov)}, {n(guess[0]['heat'])} each; the meter later says {n(line['measured']['heat'])}; the line in December is {difference(line['difference']['heat'])}"],
        ["`/spravka/punkt-61/`", f"{n(failed['totals']['hours_lost'], 0)} hours lost on two days, {n(failed['totals']['heat'])} Gcal measured: {n(p61['heat_off']['period_heat'])} if the heat was off, {n(failed['period_heat'])} if the meter failed, of it {n(failed['correction'])} by the formula"],
        ["`/spravka/kuby-i-tonny/`", f"on 21 November {n(nov['days'][28]['supply_volume'], 1)} m³ at {nov['days'][28]['supply_temperature']} °C are {n(nov['days'][28]['supply_mass'])} t"],
        ["`/spravka/srednyaya-temperatura/`", f"{n(t['right'])} °C in the supply; {n(t['empty_rows_as_zero'])} if the two empty rows count as 0"],
        ["`/spravka/zamena-pribora/`", f"replaced on {date(new['gap'][0])}: the old meter closes at {n(new['old']['closing']['heat'])} on {date(new['old']['last_day'])}, the new one opens at {n(new['new']['opening']['heat'])} and begins on {date(new['new']['first_day'])}; the day between is in neither journal"]])


BLOCKS = {"density": density, "mass-example": mass_example, "periods-table": periods_table, "comparison": comparison, "start": start, "october": october, "settled": settled, "three-ways": three_ways, "per-day": per_day, "journey": journey, "what-changed": what_changed, "june": june,
          "hard-october": hard_october, "late-lost-hours": late_lost_hours, "heat-jumps": heat_jumps, "heat-check": heat_check, "elf-import": elf_import, "water": water, "money": money, "returned": returned, "trials": trials, "works-until": works_until, "terms": terms, "invoices": invoices, "lost-hours": codes, "shares": shares, "hand": hand, "hand-hours": hand_hours, "second-form": second_form, "open-system": open_system, "second-model": second_model, "screen": screen, "groups": groups, "after-upload": after_upload, "due-mails": due_mails,
          "first-periods": first_periods, "typed-totals": typed_totals, "old-journal": old_journal, "verification": verification, "site": site}
