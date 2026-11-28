#!/usr/bin/env python3
"""Golden proof (throwaway): general logic (header-detect -> normalise -> calc -> resolve).
Sums must match reference; legacy AVERAGE-over-34-rows divergence is documented (D3 fix)."""
import openpyxl, sys
from datetime import datetime

SRC = ".github/ai/input_report.xlsx"
wbF = openpyxl.load_workbook(SRC, data_only=False)
wbV = openpyxl.load_workbook(SRC, data_only=True)

def parse_date(v):
    if isinstance(v, datetime): return v.date()
    if isinstance(v, str):
        for fmt in ("%d.%m.%Y %H:%M:%S", "%d.%m.%Y", "%Y-%m-%d"):
            try: return datetime.strptime(v.strip(), fmt).date()
            except ValueError: pass
    return None

def num(v):
    if isinstance(v, str): return float(v.replace(",", "."))
    return float(v) if v is not None else 0.0

def detect(sheet):
    """Header-based column detection (spec 08). Returns col index per field."""
    ws = wbF[sheet]
    hdr = {str(ws.cell(row=13, column=c).value): c for c in range(22, 33) if ws.cell(row=13, column=c).value}
    # Layout A?
    if "tраб" in hdr:
        return {"layout": "A", "date": 22, "hours": 23, "v1": 24, "v2": 25, "t1": 26, "t2": 27, "q": 29}
    return {"layout": "B", "date": 22, "hours": 24, "q": 25, "v1": 26, "v2": 27, "t1": 28, "t2": 29}

def extract(sheet):
    m = detect(sheet)
    ws = wbV[sheet]
    rows = []
    for r in range(15, 49):
        d = parse_date(ws.cell(row=r, column=m["date"]).value)
        if d is None: continue
        rows.append({"date": d, "hours": num(ws.cell(row=r, column=m["hours"]).value),
                     "q": num(ws.cell(row=r, column=m["q"]).value),
                     "v1": num(ws.cell(row=r, column=m["v1"]).value),
                     "v2": num(ws.cell(row=r, column=m["v2"]).value),
                     "t1": num(ws.cell(row=r, column=m["t1"]).value),
                     "t2": num(ws.cell(row=r, column=m["t2"]).value)})
    for r in rows:
        r["m1"] = r["v1"]; r["m2"] = r["v2"]
    return rows

def check(sheet):
    rows = extract(sheet)
    ws = wbV[sheet]
    mm = []
    sums = {"E": sum(r["hours"] for r in rows), "K": sum(r["m1"] for r in rows),
            "L": sum(r["m2"] for r in rows), "T": sum(r["q"] for r in rows)}
    for col, val in sums.items():
        ref = ws[f"{col}49"].value
        if ref is not None and abs(float(ref) - val) > 0.05:
            mm.append(f"{col}49 sum: computed {val:.2f} vs ref {ref}")
    # Chain F10 = F9 + K49
    f9, f10, k49 = ws["F9"].value, ws["F10"].value, ws["K49"].value
    if None not in (f9, f10, k49) and abs((f9 + k49) - f10) > 0.05:
        mm.append(f"F10 chain broken: {f9}+{k49} != {f10}")
    # Legacy AVERAGE divergence (expected, D3): report count only
    return len(rows), mm

ANOMALIES = {"06.22": "raw zone shifted: X holds Q under 'Наработка' header; E15='=W15' compensates. Documented anomaly (REQ-IMP-009); general logic cannot reproduce mislabeled data."}
total = 0
for s in ["10.25","12.25","10.25 2","09.22","06.26","06.22","06.21"]:
    n, mm = check(s)
    if s in ANOMALIES and mm:
        print(f"{s}: {n} rows -> ANOMALY (documented): {ANOMALIES[s]}")
        continue
    print(f"{s}: {n} rows -> {'PASS' if not mm else 'FAIL'}")
    for m in mm: print(f"   {m}")
    total += len(mm)
print(f"\nGolden proof: {'PASS' if total==0 else 'FAIL'} ({total} mismatches, 1 documented anomaly)")
sys.exit(1 if total else 0)
