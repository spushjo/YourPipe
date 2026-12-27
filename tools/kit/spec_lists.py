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


def required(docs: dict[str, str]) -> dict[str, str]:
    """Everything that has to be built, by name, with the document that demands it. `docs`: text by document name."""
    out: dict[str, str] = {}

    def add(names, doc):
        out.update({n: doc for n in names if n not in out})

    add([r[0] for r in rows(docs.get("product", "")) if re.fullmatch(r"C-\d{2}", r[0])], "product")
    model = docs.get("data-model", "")
    add([r[0] for r in rows(model, "Invariants")], "data-model")
    for _, heading, _ in sections(model):
        if heading.startswith("Entities of "):
            add([t for r in own(model, heading) for t in ticked(r[0])], "data-model")
    add([re.sub(r"\?.*", "", t) for r in rows(docs.get("api", "")) for t in ticked(r[0]) if re.match(r"(GET|POST|PUT|PATCH|DELETE) /", t)], "api")
    contracts = docs.get("contracts", "")
    add([t for r in rows(contracts, "Events") for t in ticked(r[0])], "contracts")
    add([t for r in own(contracts, "Consumers") for t in ticked(r[0]) if NAME.fullmatch(t)], "contracts")
    for _, heading, _ in sections(contracts):
        if heading.startswith("Operations of "):
            add([t for r in rows(contracts, heading) for t in ticked(r[0])], "contracts")
    add([t for r in rows(docs.get("frontend", ""), "Addresses") for t in ticked(r[0]) if t.startswith("/")], "frontend")
    add([t for r in rows(docs.get("public-site", ""), "Pages") for t in ticked(r[0]) if t.startswith("/")], "public-site")
    return out


def headings(docs: dict[str, str]) -> list[tuple[str, str]]:
    """Each heading that has a text of its own, as (document, heading)."""
    return [(d, h) for d, text in docs.items() for level, h, body in sections(text) if level > 1 and body.strip()]


def codes(docs: dict[str, str]) -> set[str]:
    """Error codes, blockers and reasons that have a Russian text. In a list, a short one belongs to the module before it."""
    out = set()
    for r in rows(docs.get("screens-texts", "")):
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
    if not {"contracts", "api", "screens-texts", "accounts"} <= docs.keys():
        return []
    bad, listed, told = [], required(docs), codes(docs)
    events = {n for n in listed if re.search(r"\.v\d+$", n)}

    contracts = docs["contracts"]
    for r in rows(contracts, "Events"):
        for c in ticked(r[3]) if len(r) > 3 else []:
            if c not in listed:
                bad.append(f"contracts: {ticked(r[0])[0]} goes to {c}, which is no consumer in the table")
    for r in own(contracts, "Consumers"):
        for c in ticked(r[0]):
            if NAME.fullmatch(c) and not any(c in ticked(e[3]) for e in rows(contracts, "Events")):
                bad.append(f"contracts: no event goes to {c}")

    module = "platform"
    for line in docs["api"].splitlines():
        if m := re.match(r"## (\w+)$", line):
            module = m[1]
        elif re.match(r"\| `(GET|POST|PUT|PATCH|DELETE) /", line):
            for t in (t for t in ticked(rows(line)[0][-1]) if t not in MODULES):
                code = t if "." in t else f"{module}.{t}"
                if NAME.fullmatch(code) and code not in told:
                    bad.append(f"api: {code} has no Russian text in screens-texts")

    actions = {f"{r[0].strip('`')}.{t}" for r in rows(docs["accounts"], "Record of changes") for t in ticked(r[1])}
    timers = {t for r in rows(docs.get("adr-0008", "")) for t in ticked(r[0])}
    locks = {t for r in rows(docs.get("data-model-storage", ""), "Who waits for whom") for t in ticked(r[0])}
    known = listed.keys() | told | actions | timers | locks | {"platform.protect", "platform.append_only"}
    for doc, text in docs.items():
        for t in dict.fromkeys(ticked(re.sub(r"^```.*?^```", "", text, flags=re.M | re.S))):
            if NAME.fullmatch(t) and t.rsplit(".", 1)[1] not in FILE_ENDINGS and t not in known:
                bad.append(f"{doc}: {t} is in no list: no {'event' if re.search(r'[.]v[0-9]+$', t) else 'operation, consumer, error code, action or lock'} has this name")
    for n in sorted(events):
        if not n.endswith(".v1"):
            bad.append(f"contracts: {n}: the first version has only .v1")

    sentences = codes({"screens-texts": "\n".join("|" + "|".join(r) + "|" for r in rows(docs.get("screens-messages", ""), "The record of changes"))})
    bad += [f"screens-messages: no sentence for the recorded action {a}" for a in sorted(actions - sentences) if "screens-messages" in docs]

    holds = {}
    for r in rows(docs.get("api-errors", "")):
        for c in (c for c in ticked(r[0]) if NAME.fullmatch(c)):
            holds.setdefault(c, set()).update(re.findall(r"[a-z_]+", " ".join(ticked(" ".join(r[1:])))))
    for r in rows(docs["screens-texts"]) if holds else []:
        names = ticked(r[0])
        for n in re.findall(r"\{([a-z_]+)\}", r[1]) if len(r) == 2 and names and NAME.fullmatch(names[0]) else []:
            if n not in {"request_id"} | set().union(*(holds.get(c, set()) for c in names)):
                bad.append(f"api-errors: the text of {names[0]} needs {{{n}}}, which its data lacks")

    testing = docs.get("testing", "")
    for n in (n for n in listed if testing and re.fullmatch(r"[CI]-\d{2}", n)):
        if not re.search(rf"^\|[^|]*\b{n}\b", testing, re.M):
            bad.append(f"testing: no test is named for {n}")
    return bad
