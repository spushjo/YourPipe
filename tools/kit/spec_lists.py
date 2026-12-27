"""What the specification lists: requests, events, addresses, tables and the rest, read from its own tables.

Two checks use it. `check.py spec` finds a name that is in no list and a list that lacks its other half, and
`check.py backlog` finds what no feature covers. A document that doesn't exist yet has no list and no findings.
Standard library only.
"""
from __future__ import annotations

import re

MODULES = ("platform", "accounts", "metering", "ingestion", "periods", "journals")
NAME = re.compile(rf"(?:{'|'.join(MODULES)})\.[a-z_]+(?:\.v\d+)?")
FILE_ENDINGS = ("md", "json", "sql", "go", "ts")


def sections(text: str) -> list[tuple[int, str, str]]:
    """Each heading with its level and the text below it, up to the next heading of any level."""
    parts = re.split(r"^(#{1,6}) (.+?)\s*#*$", re.sub(r"^(```|~~~).*?^\1\s*$", "", text, flags=re.M | re.S), flags=re.M)
    return [(len(parts[i]), parts[i + 1].strip(), parts[i + 2]) for i in range(1, len(parts), 3)]


def rows(text: str, heading: str = "") -> list[list[str]]:
    """The body rows of the tables under a heading (its lower headings included), or of the whole document."""
    if heading:
        m = re.search(rf"^(#+) {re.escape(heading)}\s*$", text, re.M)
        if not m:
            return []
        below = text[m.end():]
        end = re.search(rf"^#{{1,{len(m[1])}}} ", below, re.M)
        text = below[: end.start()] if end else below
    lines, out = text.splitlines(), []
    for i, line in enumerate(lines):
        if line.startswith("|") and not re.match(r"\|[\s:|-]+\|$", line) and not (i + 1 < len(lines) and re.match(r"\|[\s:|-]+\|$", lines[i + 1])):
            out.append([c.strip() for c in re.split(r"(?<!\\)\|", line.strip().strip("|"))])
    return out


def own(text: str, heading: str) -> list[list[str]]:
    """The rows directly under a heading, without those of its lower headings."""
    return next((rows(body) for _, h, body in sections(text) if h == heading), [])


def ticked(cell: str) -> list[str]:
    return re.findall(r"`([^`]+)`", cell)


def under(docs: dict[str, str], heading: str, only: str = "", direct: bool = False) -> dict[str, list[list[str]]]:
    """The rows under this heading in each document that has it. A list is found by its heading, so a document may be split or moved.
    `only` is the beginning of the document's name; `direct` leaves out the rows of lower headings."""
    found = {d: (own if direct else rows)(t, heading) for d, t in docs.items() if d.startswith(only)}
    return {d: r for d, r in found.items() if r}


# The headings that hold the lists. A test finds each of them in the real specification, so that none can be renamed unnoticed.
LISTS = {"Invariants": "", "Tables": "modules/", "Requests": "", "Events": "", "Consumers": "", "Operations for other modules": "", "Addresses": "interface/",
         "Pages": "public-site/", "What an error holds": "", "What an error says": "", "What is recorded": "", "Sentences": "", "Who waits for whom": ""}


def listed_under(docs: dict[str, str], heading: str, direct: bool = False) -> list[tuple[str, list[str]]]:
    return [(d, r) for d, rs in under(docs, heading, LISTS[heading], direct).items() for r in rs]


def module_of(doc: str) -> str:
    """`modules/periods/api` belongs to periods; what stands in no module's folder belongs to the platform."""
    return doc.split("/")[1] if doc.startswith("modules/") else "platform"


def required(docs: dict[str, str]) -> dict[str, str]:
    """Everything that has to be built, by name, with the document that demands it. `docs`: text by document name."""
    out: dict[str, str] = {}

    def add(names, doc):
        out.update({n: doc for n in names if n not in out})

    for d, text in docs.items():
        if d.startswith("product/"):
            add([r[0] for r in rows(text) if re.fullmatch(r"C-\d{2}", r[0])], d)
    for d, r in listed_under(docs, "Invariants"):
        add([r[0]], d)
    for d, r in listed_under(docs, "Tables", direct=True):
        add(ticked(r[0]), d)
    for d, r in listed_under(docs, "Requests"):
        add([re.sub(r"\?.*", "", t) for t in ticked(r[0]) if re.match(r"(GET|POST|PUT|PATCH|DELETE) /", t)], d)
    for d, r in listed_under(docs, "Events"):
        add(ticked(r[0]), d)
    for d, r in listed_under(docs, "Consumers", direct=True) + listed_under(docs, "Operations for other modules", direct=True):
        add([t for t in ticked(r[0]) if NAME.fullmatch(t)], d)
    for d, r in listed_under(docs, "Addresses") + listed_under(docs, "Pages"):
        add([t for t in ticked(r[0]) if t.startswith("/")], d)
    return out


def headings(docs: dict[str, str]) -> list[tuple[str, str]]:
    """Each heading that has a text of its own, as (document, heading)."""
    return [(d, h) for d, text in docs.items() for level, h, body in sections(text) if level > 1 and body.strip()]


def codes(found: list[list[str]]) -> set[str]:
    """Error codes, blockers and reasons in the first cells of these rows. A short one belongs to the module before it."""
    out = set()
    for r in found:
        module = None
        for t in ticked(r[0]):
            if NAME.fullmatch(t):
                module = t.split(".")[0]
                out.add(t)
            elif module and re.fullmatch(r"[a-z_]+", t):
                out.add(f"{module}.{t}")
    return out


def problems(docs: dict[str, str]) -> list[str]:
    """Names that stand in one list and are missing in the one they belong to."""
    if not all(listed_under(docs, h) for h in ("Events", "Requests", "What an error says", "What is recorded")):
        return []
    says = listed_under(docs, "What an error says")
    bad, listed, told = [], required(docs), codes([r for _, r in says])
    events = {n for n in listed if re.search(r"\.v\d+$", n)}
    published = listed_under(docs, "Events")

    for d, r in published:
        for c in ticked(r[3]) if len(r) > 3 else []:
            if c not in listed:
                bad.append(f"{d}: {ticked(r[0])[0]} goes to {c}, which is no consumer in the table")
    for d, r in listed_under(docs, "Consumers", direct=True):
        for c in ticked(r[0]):
            if NAME.fullmatch(c) and not any(c in ticked(e[3]) for _, e in published):
                bad.append(f"{d}: no event goes to {c}")

    for d, r in listed_under(docs, "Requests"):
        for t in (t for t in ticked(r[-1]) if t not in MODULES):
            code = t if "." in t else f"{module_of(d)}.{t}"
            if NAME.fullmatch(code) and code not in told:
                bad.append(f"{d}: {code} has no Russian text under 'What an error says'")

    actions = {f"{r[0].strip('`')}.{t}" for _, r in listed_under(docs, "What is recorded") for t in ticked(r[1])}
    timers = {t for r in rows(docs.get("adr-0008", "")) for t in ticked(r[0])}
    locks = {t for _, r in listed_under(docs, "Who waits for whom") for t in ticked(r[0])}
    known = listed.keys() | told | actions | timers | locks | {"platform.protect", "platform.append_only"}
    for doc, text in docs.items():
        for t in dict.fromkeys(ticked(re.sub(r"^```.*?^```", "", text, flags=re.M | re.S))):
            if NAME.fullmatch(t) and t.rsplit(".", 1)[1] not in FILE_ENDINGS and t not in known:
                bad.append(f"{doc}: {t} is in no list: no {'event' if re.search(r'[.]v[0-9]+$', t) else 'operation, consumer, error code, action or lock'} has this name")
    for n in sorted(events):
        if not n.endswith(".v1"):
            bad.append(f"{listed[n]}: {n}: the first version has only .v1")

    sentences = listed_under(docs, "Sentences")
    bad += [f"{sentences[0][0]}: no sentence for the recorded action {a}" for a in sorted(actions - codes([r for _, r in sentences])) if sentences]

    holds = {}
    for _, r in listed_under(docs, "What an error holds"):
        for c in (c for c in ticked(r[0]) if NAME.fullmatch(c)):
            holds.setdefault(c, set()).update(re.findall(r"[a-z_]+", " ".join(ticked(" ".join(r[1:])))))
    for d, r in says if holds else []:
        names = ticked(r[0])
        for n in re.findall(r"\{([a-z_]+)\}", r[1]) if len(r) == 2 and names and NAME.fullmatch(names[0]) else []:
            if n not in {"request_id"} | set().union(*(holds.get(c, set()) for c in names)):
                bad.append(f"{d}: the text of {names[0]} needs {{{n}}}, which its data lacks")

    tests = "\n".join(t for d, t in docs.items() if d.startswith("development/"))
    for n in (n for n in listed if tests and re.fullmatch(r"[CI]-\d{2}", n)):
        if not re.search(rf"^\|[^|]*\b{n}\b", tests, re.M):
            bad.append(f"development: no test is named for {n}")
    return bad
