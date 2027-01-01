"""The form of a document of the specification: its parts in one order, its numbered rules, its status, and the page of technical targets.

`check.py spec` reports what is found here. The form itself is described in `.claude/rules/spec-writing.md`. Standard library only.
"""
from __future__ import annotations

import re

import spec_lists

FIRST = ["Purpose", "Out of scope"]  # then the topics, in the document's own words
LAST = ["Must never happen", "Pages", "Good when", "Build order", "Open questions"]
RULE = re.compile(r"^(?:- )?`([A-Z]{2,})-(\d{2,3})`", re.M)  # where a rule stands, at the start of a line
QUESTION = re.compile(r"\bQ-\d{2}\b")
TARGETS = "system/targets"


def about_the_product(docs: dict[str, str]) -> dict[str, str]:
    """The documents that say what the product must do, not how we build it. The overview has a form of its own."""
    return {d: t for d, t in docs.items() if not d.startswith(("system/", "development/")) and d != "overview"}


def order(name: str, text: str) -> list[str]:
    """The fixed parts stand first and last, in their order; a part that isn't needed is left out, except the purpose."""
    found = [h for level, h, _ in spec_lists.sections(text) if level == 2]
    topics = [h for h in found if h not in FIRST + LAST]
    right = [h for h in FIRST if h in found] + topics + [h for h in LAST if h in found]
    if "Purpose" not in found:
        return [f"{name}: has no heading 'Purpose': say which problem it solves, and whose"]
    if found != right:
        at = next(i for i, (a, b) in enumerate(zip(found, right)) if a != b)
        return [f"{name}: '{found[at]}' stands where '{right[at]}' belongs; the order is {', '.join(FIRST)}, the topics, {', '.join(LAST)}"]
    return []


def rules(docs: dict[str, str]) -> list[str]:
    """Each rule has a number of its own, each document one prefix of its own, and a number that is cited exists."""
    bad, home, prefix = [], {}, {}
    for name, text in docs.items():
        own = RULE.findall(spec_lists.CODE.sub("", text))
        for p in dict.fromkeys(p for p, _ in own):
            if prefix.setdefault(p, name) != name:
                bad.append(f"{name}: numbers its rules {p}-, which belongs to {prefix[p]}")
        if len(names := sorted({p for p, _ in own})) > 1:
            bad.append(f"{name}: numbers its rules in two ways, {' and '.join(names)}")
        for rule in (f"{p}-{n}" for p, n in own):
            if rule in home:
                bad.append(f"{name}: {rule} is given twice, also in {home[rule]}; a new rule takes the next free number")
            home.setdefault(rule, name)
    if not prefix:
        return bad
    cited = re.compile(rf"\b(?:{'|'.join(sorted(prefix))})-\d{{2,3}}\b")
    return bad + [f"{name}: cites {r}, which no document has" for name, text in docs.items() for r in sorted(set(cited.findall(text)) - home.keys())]


def status(name: str, text: str, waiting: set[str]) -> list[str]:
    """`Status:` names exactly the questions that the document cites and nobody has answered."""
    open_here = sorted(set(QUESTION.findall(re.sub(r"^Status:.*$", "", text, flags=re.M))) & waiting)
    right = f"Status: waiting for {', '.join(open_here)}" if open_here else "Status: settled"
    return [] if re.search(f"^{re.escape(right)}$", text, re.M) else [f"{name}: needs the line '{right}'"]


def questions(text: str | None) -> set[str]:
    """The questions somebody still has to answer: those that begin an entry of questions.md."""
    return set(re.findall(r"^- \*\*(Q-\d{2})\b", text or "", re.M))


def section(text: str, slug: str) -> str:
    """The text under a heading, with those below it."""
    out, inside = [], 0
    for level, heading, body in spec_lists.sections(text):
        if not inside or level <= inside:
            inside = level if re.sub(r"[^\w\- ]", "", heading.lower()).replace(" ", "-") == slug else 0
        out += [body] if inside else []
    return "\n".join(out)


def targets(docs: dict[str, str]) -> list[str]:
    """Every number on the page of technical targets stands also under the heading that is its home."""
    bad, number = [], re.compile(r"\d+(?:[ .,]\d+)*")
    for line in docs.get(TARGETS, "").splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) != 4 or not (home := re.search(r"\]\(([^)#]+)\.md#([^)]+)\)", cells[2])):
            continue
        name = home[1].removeprefix("../") if home[1].startswith("../") else f"system/{home[1]}"
        there = set(number.findall(section(docs.get(name, ""), home[2])))
        bad += [f"{TARGETS}: says {n} in '{cells[0]}', which {name}#{home[2]} doesn't" for n in number.findall(cells[1]) if n not in there]
    return bad


def problems(docs: dict[str, str], questions_text: str | None) -> list[str]:
    product, waiting = about_the_product(docs), questions(questions_text)
    return [*(p for name, text in product.items() for p in [*order(name, text), *status(name, text, waiting)]), *rules(docs), *targets(docs)]
