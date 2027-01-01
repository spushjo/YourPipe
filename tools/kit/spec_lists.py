"""What the specification demands by name, read from its own tables: invariants (I-04) and journeys (a month of October).

`check.py spec` finds an invariant without a test and an area nobody tries; `check.py backlog` finds what no feature covers.
Requests, tables, events and texts are not listed: the code holds them exactly. Standard library only.
"""
from __future__ import annotations

import re

CODE = re.compile(r"^(```|~~~).*?^\1\s*$", re.M | re.S)
TESTS = "development/test-cases"
INVARIANTS = "Which test holds each invariant"  # both headings of that document hold a table; a test finds them in the real one
JOURNEYS = "The journeys"
GOOD = "Good when"
NOTHING = {"Purpose", "Out of scope", "Build order", "Open questions"}  # headings under which a document demands nothing


def sections(text: str) -> list[tuple[int, str, str]]:
    """Each heading with its level and the text below it, up to the next heading of any level."""
    parts = re.split(r"^(#{1,6}) (.+?)\s*#*$", CODE.sub("", text), flags=re.M)
    return [(len(parts[i]), parts[i + 1].strip(), parts[i + 2]) for i in range(1, len(parts), 3)]


def rows(text: str, heading: str) -> list[list[str]]:
    """The body rows of the tables directly under a heading."""
    lines = next((body for _, h, body in sections(text) if h == heading), "").splitlines()
    ruler = [bool(re.match(r"\|[\s:|-]+\|$", line)) for line in lines] + [False]
    return [[c.strip() for c in re.split(r"(?<!\\)\|", line.strip().strip("|"))]
            for i, line in enumerate(lines) if line.startswith("|") and not ruler[i] and not ruler[i + 1]]


def numbers(text: str) -> set[str]:
    return set(re.findall(r"\bI-\d{2}\b", text))


def journeys(docs: dict[str, str]) -> list[str]:
    """The journeys by the words in their first cell, without the links."""
    return [re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", r[0]) for r in rows(docs.get(TESTS, ""), JOURNEYS)]


def required(docs: dict[str, str]) -> dict[str, str]:
    """Every invariant and journey, with the document that demands it. `docs`: text by document name."""
    out = {n: d for d, text in docs.items() if not d.startswith("development/") for n in sorted(numbers(text))}
    return out | {j: TESTS for j in journeys(docs)}


def headings(docs: dict[str, str]) -> list[tuple[str, str]]:
    """Each heading that has a text of its own and may demand something, as (document, heading)."""
    return [(d, h) for d, text in docs.items() for level, h, body in sections(text) if level > 1 and body.strip() and h not in NOTHING]


def problems(docs: dict[str, str]) -> list[str]:
    """An invariant without a test, a test of none, and an area that says when it is good and stands in no list of tests."""
    if TESTS not in docs:
        return []
    tested = {n for r in rows(docs[TESTS], INVARIANTS) for n in numbers(r[0])}
    known = {n: d for n, d in required(docs).items() if n not in journeys(docs)}
    bad = [f"{TESTS}: no test is named for {n} ({known[n]})" for n in sorted(known.keys() - tested)]
    bad += [f"{TESTS}: names a test for {n}, which no document has" for n in sorted(tested - known.keys())]
    linked = set(re.findall(r"\]\(\.\./([\w/-]+)\.md(?:#[\w-]*)?\)", docs[TESTS]))
    return bad + [f"{TESTS}: says nothing of {d}, which has a heading '{GOOD}'"
                  for d, text in docs.items() if not d.startswith(("system/", "development/")) and d not in linked and any(h == GOOD for _, h, _ in sections(text))]
