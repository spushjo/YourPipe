"""What the trial's scripts share: requests to the running program, and reading a journal's cells with nothing but the standard library."""
import io, json, re, sys, time, urllib.error, urllib.parse, urllib.request, uuid, zipfile
import xml.etree.ElementTree as ET
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
EXPECTED = ROOT / "tools/reference/expected"
HISTORY = (EXPECTED / "history.csv").read_bytes()
EXPORT = (ROOT / "docs/discovery/sources/one_input_example1.csv").read_bytes()
BASE = "http://127.0.0.1:8090"
sys.stdout.reconfigure(encoding="utf-8")


def call(method, path, body=None, raw=False, base=None):
    data = body if isinstance(body, bytes) else None if body is None else json.dumps(body).encode()
    req = urllib.request.Request((base or BASE) + path, data=data, method=method)
    try:
        with urllib.request.urlopen(req) as r:
            out = r.read()
            return r.status, out if raw else json.loads(out)
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read())


def ok(method, path, body=None, raw=False):
    status, out = call(method, path, body, raw)
    assert status == 200, (method, path, status, out)
    return out


def reset(): ok("POST", "/api/trial/reset", {})
def today(d): ok("PUT", "/api/trial/day", {"day": d})
def period(m): return ok("GET", f"/api/periods/{m}")
def get_day(d): return ok("GET", f"/api/days/{d}")


def upload(data, name="archive.csv", id=None):
    return ok("POST", f"/api/files?id={id or uuid.uuid4()}&name={urllib.parse.quote(name)}", data)


def file(id): return ok("GET", f"/api/files/{id}")


def close(m, seen=None, id=None):
    return call("POST", f"/api/periods/{m}/close", {"id": id or str(uuid.uuid4()), "fingerprint": seen or period(m)["fingerprint"]})


def ready(m):
    for _ in range(150):
        j = period(m)["journals"][0]
        if j["state"] != "making":
            assert j["state"] != "failed", j
            return j
        time.sleep(0.2)
    raise AssertionError("the journal was not made")


def mark(journal, kind, day, reason=""):
    return call("POST", f"/api/journals/{journal}/marks", {"id": str(uuid.uuid4()), "kind": kind, "day": day, "reason": reason})


def close_and_send(m, sent_on):
    status, out = close(m)
    assert status == 200, out
    j = ready(m)
    status, out = mark(j["id"], "sent", sent_on)
    assert status == 200, out
    return j


def typed(day, values, reason="по табло прибора", token=None, **more):
    names = ["hours_worked", "supply_volume", "return_volume", "supply_temperature", "return_temperature", "heat"]
    return call("POST", f"/api/days/{day}", {"fields": dict(zip(names, values)), "reason": reason, "token": token or get_day(day)["token"], **more})


def edit(data, line, column, value):
    lines = data.decode("utf-8-sig").splitlines()
    cells = lines[line - 1].split(",")
    cells[column] = value
    lines[line - 1] = ",".join(cells)
    return ("\n".join(lines) + "\n").encode()


NS = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}


def workbook(data):
    """All sheets as {name: {cell: text}}."""
    z = zipfile.ZipFile(io.BytesIO(data))
    shared = ["".join(t.text or "" for t in si.iter("{%s}t" % NS["m"])) for si in ET.fromstring(z.read("xl/sharedStrings.xml"))]
    names = [s.get("name") for s in ET.fromstring(z.read("xl/workbook.xml")).find("m:sheets", NS)]
    out = {}
    for i, name in enumerate(names, 1):
        cells = {}
        for c in ET.fromstring(z.read(f"xl/worksheets/sheet{i}.xml")).iter("{%s}c" % NS["m"]):
            assert c.find("m:f", NS) is None, "a formula"
            v = c.find("m:v", NS)
            if v is not None and v.text is not None:
                cells[c.get("r")] = shared[int(v.text)] if c.get("t") == "s" else v.text
        out[name] = cells
    return out


def as_date(n): return (date(1899, 12, 30) + timedelta(days=int(float(n)))).isoformat()
