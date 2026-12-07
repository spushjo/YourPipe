#!/usr/bin/env python3
"""Spec consistency checker and traceability-matrix generator.

Usage:
  python3 -I spec/_evidence/check_spec.py            # check only, exit 1 on failure
  python3 -I spec/_evidence/check_spec.py --matrix   # also rewrite the matrices in 00 and 07

Checks (see 07 §7.8):
  1. every FR/NFR/VR has >= 1 TC
  2. every FR/NFR has >= 1 Given/When/Then
  3. every referenced TC is defined in 07; every defined TC is referenced
  4. every TC appears under "Red" in exactly one slice of 08
  5. every INC in 01 cites an FR or VR
  6. 04 and 05 contain no A1 cell addresses (allow-listed channel/rule names excepted)
"""
import re
import sys
from pathlib import Path

SPEC = Path(__file__).resolve().parent.parent
TC_RE = re.compile(r"TC-\d{3}")
ALLOW = {"V1", "V2", "V3", "M1", "M2", "M3", "T1", "T2", "T3", "Q1", "C1", "C2",
         "R1", "R2", "R3", "R4", "R5", "R6", "R7", "R8"}  # channel names and formula rules R1..R8 (03 §3.5)
CELL_RE = re.compile(r"(?<![\w\-#])([A-Z]{1,3}[0-9]{1,5})(?![\w\-])")


def read(name):
    return (SPEC / name).read_text(encoding="utf-8")


def parse_requirements():
    reqs = {}  # id -> dict(title, phase, tcs:set, gwt:bool, doc)
    text = read("04-requirements.md")
    cur = None
    for line in text.splitlines():
        m = re.match(r"^### ((?:FR|NFR)-\d{3}) (.+?)(?: — (MVP|Later).*)?$", line)
        if m:
            cur = m.group(1)
            reqs[cur] = {"title": m.group(2).strip(), "phase": m.group(3) or "", "tcs": set(),
                         "gwt": False, "doc": "04"}
            continue
        if cur is None:
            continue
        if line.startswith("## "):
            cur = None
            continue
        if "**Tests:**" in line:
            reqs[cur]["tcs"].update(TC_RE.findall(line))
        if re.search(r"\bGiven\b.*\bThen\b", line) or re.search(r"\bSee AC-", line):
            reqs[cur]["gwt"] = True
    for line in read("05-validation-rules.md").splitlines():
        m = re.match(r"^\| (VR-\d{3}) \| (\w+) \| ([^|]+)\|", line)
        if m:
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            reqs[m.group(1)] = {"title": m.group(2), "phase": "MVP", "tcs": set(TC_RE.findall(cells[-1])),
                                "gwt": True, "doc": "05", "sev": m.group(3).strip()}
    return reqs


def defined_tcs():
    tcs = {}
    for line in read("07-test-strategy-and-traceability.md").splitlines():
        m = re.match(r"^\| (TC-\d{3}) \| (.+)$", line)
        if m:
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            tcs[m.group(1)] = cells[1:]
    return tcs


def slice_reds():
    out = {}
    slice_id = None
    for line in read("08-tdd-implementation-plan.md").splitlines():
        m = re.match(r"^### (SL-\d{2})", line)
        if m:
            slice_id = m.group(1)
        if line.startswith("**Red:**") and slice_id:
            for tc in TC_RE.findall(line):
                out.setdefault(tc, []).append(slice_id)
    return out


def check():
    errors = []
    reqs = parse_requirements()
    tcs = defined_tcs()
    reds = slice_reds()
    referenced = set()
    for rid, r in reqs.items():
        if not r["tcs"]:
            errors.append(f"{rid}: no test case")
        if rid.startswith(("FR", "NFR")) and not r["gwt"]:
            errors.append(f"{rid}: no Given/When/Then acceptance criterion")
        for tc in r["tcs"]:
            referenced.add(tc)
            if tc not in tcs:
                errors.append(f"{rid}: references undefined {tc}")
    # TCs referenced only from other places (strategy invariants) still need a requirement owner
    for tc in sorted(tcs):
        if tc not in referenced:
            errors.append(f"{tc}: defined but not referenced by any FR/NFR/VR")
        slices = reds.get(tc, [])
        if len(slices) != 1:
            errors.append(f"{tc}: appears in Red of {len(slices)} slices {slices}")
    for tc in reds:
        if tc not in tcs:
            errors.append(f"08 references undefined {tc}")
    for line in read("01-findings.md").splitlines():
        m = re.match(r"^\| (INC-\d{2}) \|", line)
        if m:
            res = line.strip().strip("|").split("|")[-1]
            if not re.search(r"(FR|VR)-\d{3}", res):
                errors.append(f"{m.group(1)}: resolution cites no FR/VR")
    for doc in ("04-requirements.md", "05-validation-rules.md"):
        for n, line in enumerate(read(doc).splitlines(), 1):
            for tok in CELL_RE.findall(line):
                if tok not in ALLOW:
                    errors.append(f"{doc}:{n}: looks like a cell address: {tok}")
    return reqs, tcs, errors


def level(tc, tcs):
    """Level from the catalogue's Lvl column where present, else from the TC number range (07 §7.3)."""
    lvl = tcs[tc][0] if tcs[tc] else ""
    if re.fullmatch(r"[UPGRIEN](\+[UPGRIEN])?", lvl):
        return lvl
    n = int(tc[3:])
    return {5: "G", 6: "P", 7: "R", 8: "E", 9: "N"}.get(n // 100, "U")


def matrix(reqs, tcs):
    rows = ["| Requirement | Title | Phase / severity | Test cases | Levels |", "|---|---|---|---|---|"]

    def key(rid):
        p, n = rid.split("-")
        return ({"FR": 0, "NFR": 1, "VR": 2}[p], int(n))

    for rid in sorted(reqs, key=key):
        r = reqs[rid]
        lv = sorted({level(t, tcs) for t in r["tcs"] if t in tcs})
        ph = r.get("sev", r["phase"]) if rid.startswith("VR") else r["phase"]
        rows.append(f"| {rid} | {r['title']} | {ph} | {', '.join(sorted(r['tcs']))} | {' '.join(lv)} |")
    return "\n".join(rows)


def write_matrix(text):
    for doc in ("00-overview.md", "07-test-strategy-and-traceability.md"):
        p = SPEC / doc
        s = p.read_text(encoding="utf-8")
        s2 = re.sub(r"(<!-- MATRIX:BEGIN -->\n).*?(<!-- MATRIX:END -->)",
                    lambda m: m.group(1) + text + "\n" + m.group(2), s, flags=re.S)
        p.write_text(s2, encoding="utf-8")


if __name__ == "__main__":
    reqs, tcs, errors = check()
    if "--matrix" in sys.argv:
        write_matrix(matrix(reqs, tcs))
    n_fr = sum(r.startswith("FR") for r in reqs)
    n_nfr = sum(r.startswith("NFR") for r in reqs)
    n_vr = sum(r.startswith("VR") for r in reqs)
    print(f"FR={n_fr} NFR={n_nfr} VR={n_vr} TC={len(tcs)} errors={len(errors)}")
    for e in errors:
        print("ERROR", e)
    sys.exit(1 if errors else 0)
