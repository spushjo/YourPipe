"""What real people do, and what may never happen. Uses nothing but requests, as the pages do. The app's data are reset."""
import threading
from client import *
from compare import expected, same

bad = 0
def check(what, good, more=""):
    global bad
    bad += not good
    print(("ok   " if good else "BAD  ") + what + (f"  ({more})" if more != "" and not good else ""))


def files(j): return [ok("GET", f"/api/journals/{j}/{k}", raw=True) for k in ("pdf", "xlsx")]


# the same file twice, also under another name and at the same time
reset()
a = upload(HISTORY, "a.csv"); before = period("2026-10")
b = upload(HISTORY, "b.csv")
check("the same file again leads to the first one and changes nothing", b["repeat"] and b["id"] == a["id"] and period("2026-10") == before and len(ok("GET", "/api/files")) == 1)
reset(); got = []
def twice(f, n=6):
    out = []; ts = [threading.Thread(target=lambda: out.append(f())) for _ in range(n)]
    [t.start() for t in ts]; [t.join() for t in ts]; return out
got = twice(lambda: upload(HISTORY, "a.csv")["id"])
check("six uploads of one file at once make one file", len(set(got)) == 1 and len(ok("GET", "/api/files")) == 1, got)

# a file of another meter
f = file(upload(EXPORT.replace(b"19503113", b"20017742"), "19503113.csv")["id"])
check("a file of another meter waits, whatever its name says", f["state"] == "waiting" and f["waits"] == "unknown_meter" and period("2026-10") == before)
f = file(upload(b"\x00\x01\x02 no table", "scan.pdf")["id"])
check("no table: waits as unreadable", f["waits"] == "unreadable", f["waits"])

# broken lines
today("2026-11-23")
x = edit(edit(edit(EXPORT, 8, 4, "####"), 17, 7, ""), 29, 6, "793.9")
f = file(upload(x, "broken.csv")["id"])
check("three broken lines are named, 31 are taken", [(b["line"], b["day"], b["reason"]) for b in f["bad"]] == [(8, "2026-10-25", "no_number"), (17, "2026-11-03", "empty"), (29, "2026-11-15", "temperature_range")] and f["days"] == 31, f["bad"])
check("their days are estimated, not empty and not guessed from the line", [d["source"] for d in period("2026-11")["statement"]["days"] if d["day"] in ("2026-10-25", "2026-11-03", "2026-11-15")] == ["estimate"] * 3)
f = file(upload(EXPORT, "whole.csv")["id"])
check("the whole file afterwards brings the three days", f["result"]["new"] == 3 and f["result"]["same"] == 31 and period("2026-11")["statement"]["estimated_days"] == 1, f["result"]["new"])
most = EXPORT
for n in range(3, 22): most = edit(most, n, 3, "x")
f = file(upload(most, "most.csv")["id"]); check("more than half broken: nothing is taken", f["waits"] == "mostly_bad")

# day or month
one = EXPORT.decode("utf-8-sig").splitlines()
f = file(upload(("\n".join(one[:2] + [l for l in one if l.startswith("11/5/2026")]) + "\n").encode(), "one.csv")["id"])
check("one date alone: the keeper is asked", f["waits"] == "date_order" and f["result"]["choices"] == ["2026-05-11", "2026-11-05"], f["result"])
ok("POST", f"/api/files/{f['id']}/read", {"order": "month_first"}); f = file(f["id"])
check("and the answer is used", f["state"] == "accepted" and f["first"] == "2026-11-05" and f["result"]["same"] == 1)

# a typed day a file contradicts later
reset(); upload(HISTORY)
v = ["24", "271,9", "272,4", "74,88", "64,43", "2,80"]
s, out = typed("2026-10-22", v, reason=" "); check("no reason, no typed day", s == 422 and "reason" in out["fields"], out)
s, out = typed("2026-10-22", ["24", "271,9", "272,4", "74,88", "64,43", "28,0"]); check("ten times the heat is asked about, and not saved", s == 422 and out["asks"][0]["check"] == "heat_mismatch" and get_day("2026-10-22")["now"]["source"] == "estimate", out)
s, out = typed("2026-10-22", v); check("a typed day counts", s == 200 and get_day("2026-10-22")["now"]["heat"] == "2.8", out)
today("2026-11-23"); f = file(upload(EXPORT)["id"])
check("the file differs: the typed value counts, the period waits", f["choose"] == ["2026-10-22"] and get_day("2026-10-22")["now"]["heat"] == "2.8" and close("2026-10")[0] == 422)
d = get_day("2026-10-22")
check("an old page can't choose", call("POST", "/api/days/2026-10-22/choose", {"token": "old", "what": "file"})[0] == 409)
ok("POST", "/api/days/2026-10-22/choose", {"token": d["token"], "what": "file"}); d = get_day("2026-10-22")
check("taken from the file, and the typed one is still in the record", d["now"]["heat"] == "2.78" and d["now"]["source"] == "reading" and any(e["values"] and e["values"]["heat"] == "2.8" for e in d["entries"]), d["entries"])

# the page left while closing; closing twice, at once; an old page
p = period("2026-10"); ids = [str(uuid.uuid4()) for _ in range(5)]; out = []
ts = [threading.Thread(target=lambda i=i: out.append(close("2026-10", p["fingerprint"], i)[0])) for i in ids]
[t.start() for t in ts]; [t.join() for t in ts]
check("five closings at once make one journal", out == [200] * 5 and len(period("2026-10")["journals"]) == 1, out)
check("closing with old figures is refused", close("2026-11", "0" * 24)[0] == 409)
j = ready("2026-10")
check("sent before the period's end or tomorrow is refused", mark(j["id"], "sent", "2026-10-22")[0] == 422 and mark(j["id"], "sent", "2026-11-24")[0] == 422)
import http.client
reset(); upload(HISTORY); p = period("2026-10")
c = http.client.HTTPConnection("127.0.0.1", 8090); c.request("POST", "/api/periods/2026-10/close", json.dumps({"id": str(uuid.uuid4()), "fingerprint": p["fingerprint"]})); c.close()
time.sleep(.5); check("the page left right after pressing: the period is closed and the journal gets made", period("2026-10")["state"] == "closed" and ready("2026-10")["state"] == "ready")

# what was sent never changes
j = ready("2026-10"); old = files(j["id"]); assert mark(j["id"], "sent", "2026-10-24")[0] == 200
today("2026-11-24"); upload(edit(EXPORT, 4, 3, "2.79")); assert close("2026-10")[0] == 200; n = ready("2026-10")
check("the sent files are the same bytes after a correction", files(j["id"]) == old and n["number"] == 1 and n["id"] != j["id"])
p = period("2026-11"); check("November waits for the corrected journal to be sent", [b["kind"] for b in p["blockers"]] == ["previous"], p["blockers"])
s, out = mark(n["id"], "sent", "2026-11-24"); check("no day stands both in a line and in a corrected journal", period("2026-11")["statement"]["settlements"] == [])
mark(n["id"], "returned", "2026-11-24", "нет номера договора")
check("a returned October holds November up", period("2026-11")["blockers"][0]["kind"] == "previous")
ok("PUT", "/api/contract", {"contract": "Т-15"}); ok("POST", "/api/periods/2026-10/journal", {"id": str(uuid.uuid4())}); m = ready("2026-10")
cells = list(workbook(files(m["id"])[1]).values())[0]
check("the new journal is No 2 and has the contract's number", m["number"] == 2 and any("Т-15" in v for v in cells.values()), m["number"])

# an earlier end
reset(); upload(HISTORY)
check("an end without a reason is refused", call("POST", "/api/periods/2026-10/end", {"last": "2026-10-21", "reason": ""})[0] == 422)
check("nor one that makes November too long for the form", call("POST", "/api/periods/2026-10/end", {"last": "2026-10-19", "reason": "x"})[0] == 422)
ok("POST", "/api/periods/2026-10/end", {"last": "2026-10-21", "reason": "архив снят 21.10"}); s = period("2026-10")["statement"]
check("October to the 21st has 16 days and no estimate, November begins on the 22nd", len(s["days"]) == 16 and s["estimated_days"] == 0 and period("2026-11")["statement"]["first_day"] == "2026-10-22", s["period_heat"])

# the heat check over the sample
h = expected("heat_check"); print("     heat_check.json:", {k: v for k, v in h.items() if not isinstance(v, (list, dict))})
print("\nAll good." if not bad else f"\n{bad} bad."); raise SystemExit(bool(bad))
