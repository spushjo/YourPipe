#!/usr/bin/env python3
"""The kit's gates and checks. An agent can't talk its way past these.

    python3 tools/kit/check.py stage                       where the project stands
    python3 tools/kit/check.py stage --require spec        exit 3 while an earlier stage is not approved
    python3 tools/kit/check.py stage --require spec --doc all   exit 3 while a decision that a document needs is open
    python3 tools/kit/check.py spec                        links, headers, order, rule numbers, open decisions in docs/spec and docs/adr
    python3 tools/kit/check.py backlog [--against main]    the feature list, and what a branch changed in it
    python3 tools/kit/check.py protected [--against main]  files this branch may not change, and strays in the root
    python3 tools/kit/check.py base [--new]                what this branch is compared with; --new: where a feature or fix that begins now belongs
    python3 tools/kit/check.py stamp [--verify]            record, or confirm, that `make verify` passed on this commit
    python3 tools/kit/check.py ci PULL_REQUEST_LINK        whether CI passed on this commit, and what to do if it didn't
    python3 tools/kit/check.py github                      whether GitHub protects main as docs/spec/development/git-and-ci.md says

Approved means merged: a stage counts only when its output is on main, and only a person merges there.
Exit 0 when all is well, 1 on a finding or a malformed file, 3 when a gate is closed. Standard library only.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import spec_form
import spec_lists

# The documents of what the product must do, in building order, each with those built beside it, as .claude/skills/spec/documents.md
# describes them. The folder is the topic.
AREAS = {"journal/month": ["journal/corrections"], "numbers": ["journal/comparison"], "journal/printed-journal": [], "invariants": [],
         "customers/access": ["customers/signing-in", "customers/new-administrator"], "pages/working-pages": ["pages/journeys-and-pages"], "journal/hard-months": ["journal/period-days"],
         "meters/models-and-forms": ["meters/kinds-of-metering"], "journal/many-buildings": ["journal/notifications"],
         "customers/first-day": ["customers/buildings-and-meters"], "customers/subscription": ["customers/paying", "customers/leaving"],
         "pages/public-site": ["pages/public-content"], "operations/running": ["operations/recovery", "operations/installation", "operations/launch"]}
DOCUMENTS = [d for area, beside in AREAS.items() for d in (area, *beside)]
# What the product is for, and how we build it. The skills, the rules and this script name these documents.
KEPT = ["overview", *(f"system/{d}" for d in ("architecture", "data-model", "api", "frontend", "targets", "scenarios")),
        *(f"development/{d}" for d in ("repository", "testing", "test-cases", "git-and-ci"))]
SPEC = "docs/spec"
MAP = f"{SPEC}/README.md"
DESIGN = "docs/design"
DESIGN_MAP = f"{DESIGN}/README.md"
PUBLIC_PICTURES = f"{DESIGN}/screens/public-site/README.md"  # specified after the other pictures had been approved
WORDS = 3000  # a longer document is two topics, or is read by nobody
READ = 6000  # what one feature may send its session to read of the specification: two documents, or the sections it needs of several
STAGES = ["architecture", "spec", "design", "backlog", "build"]
NEEDS = {
    "architecture": [],
    "spec": [f"{SPEC}/system/architecture.md"],
    "design": [MAP, f"{SPEC}/journal/month.md", f"{SPEC}/pages/working-pages.md"],
    "backlog": [MAP, *[f"{SPEC}/{d}.md" for d in [*DOCUMENTS, *KEPT]], DESIGN_MAP],
    "build": ["docs/backlog/feature_list.json"],
}
RUN_FIRST = {"architecture": "/discover", "spec": "/architect", "design": "/spec", "backlog": "/spec and /screens", "build": "/backlog"}
DECISIONS = "docs/discovery/decisions.md"
QUESTIONS = "docs/discovery/questions.md"
FEATURES = "docs/backlog/feature_list.json"
STATUSES = {"decided", "default", "open"}
MILESTONES = "milestone/"  # the branches that collect the features of one milestone until a person merges them into main
TOPICS = [*(d.rpartition("/")[2] for d in DOCUMENTS), "system", "development"]  # what a decision can block besides a stage: a document by its name without the folder
# What `make verify` has to run, as its dry run prints it. Features add checks to the Makefile; they may not drop these.
GATE = ["check.py protected", "config_check.py", "unittest discover -s tools/kit/tests", "hooks.test.mjs", "check.py spec",
        "check.py backlog", "slice_check.py imports", "slice_check.py tables"]


class Broken(Exception):
    """A file the checks rely on can't be read as expected."""


class Repo:
    def __init__(self, root: str):
        self.root = Path(root).resolve()

    def git(self, *args: str) -> str | None:
        r = subprocess.run(["git", "-C", str(self.root), *args], capture_output=True, text=True, encoding="utf-8")
        return r.stdout if r.returncode == 0 else None

    def main_ref(self) -> str:
        for ref in ("origin/main", "main"):
            if self.git("rev-parse", "--verify", "--quiet", f"{ref}^{{commit}}"):
                return ref
        raise Broken("there is no main branch yet: commit the kit to main first")

    def on(self, ref: str, path: str) -> str | None:
        return self.git("show", f"{ref}:{path}")

    def here(self, path: str) -> str | None:
        p = self.root / path
        return p.read_text(encoding="utf-8") if p.is_file() else None

    def branch(self) -> str:
        return os.environ.get("GITHUB_HEAD_REF") or (self.git("branch", "--show-current") or "").strip()


# ---------------------------------------------------------------- milestones

def under_construction(repo: Repo) -> str | None:
    """The first milestone with a feature that main doesn't have yet."""
    text = repo.on(repo.main_ref(), FEATURES)
    return next((f["milestone"] for f in load_features(text) if not f["passes"]), None) if text else None


def start_point(repo: Repo) -> str:
    """Where a feature or a fix that begins now branches from, and where its pull request goes: the branch of the milestone
    under construction, which the night runner makes, or main as long as there is none."""
    ref = f"origin/{MILESTONES}{under_construction(repo)}"
    return ref if repo.git("rev-parse", "--verify", "--quiet", f"{ref}^{{commit}}") else repo.main_ref()


def base(repo: Repo, branch: str) -> str:
    """What a branch is compared with: the milestone branch whose features it holds already, else main."""
    main = repo.main_ref()
    if branch.startswith(MILESTONES):
        return main
    for ref in (repo.git("for-each-ref", "--format=%(refname:short)", f"refs/remotes/origin/{MILESTONES}") or "").split():
        fork = (repo.git("merge-base", "HEAD", ref) or "").strip()
        if fork and repo.git("merge-base", "--is-ancestor", fork, main) is None:
            return ref
    return main


# ---------------------------------------------------------------- decisions and stages

def decisions(text: str | None) -> dict[str, dict]:
    if text is None:
        raise Broken(f"{DECISIONS} is missing")
    rows = {}
    for line in text.splitlines():
        if not re.match(r"\|\s*D-", line):
            continue
        cells = [c.strip() for c in re.split(r"(?<!\\)\|", line.strip().strip("|"))]
        if len(cells) != 5 or not re.fullmatch(r"D-\d{2}", cells[0]) or cells[2] not in STATUSES or cells[0] in rows:
            raise Broken(f"{DECISIONS}: can't read this row (ID | Decision | {', '.join(sorted(STATUSES))} | Blocks | Source): {line[:100]}")
        blocks = [] if cells[3] in ("-", "") else [b.strip() for b in cells[3].split(",")]
        for b in blocks:
            if b not in STAGES and b not in TOPICS:
                raise Broken(f"{DECISIONS}: {cells[0]} blocks '{b}', which is neither a stage nor a document of the spec")
        rows[cells[0]] = {"text": cells[1], "status": cells[2], "blocks": blocks}
    if not rows:
        raise Broken(f"{DECISIONS} has no decision rows")
    return rows


def closed_by(stage: str, found: dict[str, dict], doc: str | None = None) -> list[str]:
    """Open decisions that keep a stage shut: those of this stage, of an earlier one, or of the document at hand ("all" for every one)."""
    upto = set(STAGES[: STAGES.index(stage) + 1])
    if stage in ("backlog", "build") or doc == "all":
        upto |= set(TOPICS)
    elif doc:
        upto.add(doc)
    return [f"{i}: {d['text']}" for i, d in found.items() if d["status"] == "open" and upto & set(d["blocks"])]


def gate(repo: Repo, ref: str, stage: str, doc: str | None = None) -> list[str]:
    missing = [f"{p} is not on {ref}" for p in NEEDS[stage] if repo.on(ref, p) is None]
    if stage != "architecture" and not any("Status: Accepted" in (repo.on(ref, p) or "") for p in
                                           (repo.git("ls-tree", "-r", "--name-only", ref, "docs/adr/") or "").split()):
        missing.append(f"no ADR on {ref} has the line 'Status: Accepted'")
    if stage == "backlog" and repo.on(ref, PUBLIC_PICTURES) is None:
        missing.append(f"{PUBLIC_PICTURES} is not on {ref}, so the public pages have no pictures; run /screens public pages")
    return missing + [f"open decision {x}" for x in closed_by(stage, decisions(repo.on(ref, DECISIONS)), doc)]


def stage(repo: Repo, require: str | None, doc: str | None) -> int:
    ref = repo.main_ref()
    found = decisions(repo.on(ref, DECISIONS))
    if require:
        shut = gate(repo, ref, require, doc)
        if shut:
            print(f"GATE CLOSED for {require}{f' ({doc})' if doc else ''}. Approved work is what {ref} holds, and it lacks:")
            print("\n".join(f"- {s}" for s in shut))
            first = "/discover" if all(s.startswith("open decision") for s in shut) else RUN_FIRST[require]
            print(f"Run {first} first, have a person merge its pull request, then `git fetch`.")
            return 3
        print(f"Gate open for {require}: everything it needs is on {ref}.")
        others = [f"{i}: {d['text']} (blocks {', '.join(d['blocks']) or 'nothing'})" for i, d in found.items() if d["status"] == "open"]
        print("Decisions still open, and what each one blocks:\n" + "\n".join(f"- {o}" for o in others) if others else "No decision is open.")
        return 0
    for s in STAGES:
        shut = gate(repo, ref, s)
        print(f"{'open  ' if not shut else 'closed'} {s}" + (f": {shut[0]}" + (f" (and {len(shut) - 1} more)" if len(shut) > 1 else "") if shut else ""))
    return 0


# ---------------------------------------------------------------- spec documents

def without_code(text: str) -> str:
    text = re.sub(r"^(```|~~~).*?^\1\s*$", "", text, flags=re.M | re.S)
    return re.sub(r"`[^`\n]*`", "", text)


def anchors(text: str) -> set[str]:
    seen: dict[str, int] = {}
    out = set()
    for h in re.findall(r"^#{1,6} (.+?)\s*#*$", re.sub(r"^(```|~~~).*?^\1\s*$", "", text, flags=re.M | re.S), re.M):
        slug = re.sub(r"[^\w\- ]", "", h.strip().lower()).replace(" ", "-")
        out.add(slug if slug not in seen else f"{slug}-{seen[slug]}")
        seen[slug] = seen.get(slug, 0) + 1
    return out


def broken_link(repo: Repo, base: Path, target: str) -> str | None:
    path, _, anchor = target.partition("#")
    file = (base / path).resolve() if path else None
    if file and not file.exists():
        return f"{target} does not exist"
    if anchor and file and file.suffix == ".md" and anchor not in anchors(file.read_text(encoding="utf-8")):
        return f"{target}: no such heading (#{anchor})"
    return None


def resting(name: str, text: str, found: dict[str, dict]) -> list[tuple[str, str]]:
    """Each default decision a document cites, with the heading it stands under: what to rewrite when the answer changes."""
    out, heading = [], "top"
    for line in without_code(text).splitlines():
        if m := re.match(r"#{1,6} (.+)", line):
            heading = m[1].strip()
        out += [(i, f"{name}, {heading}") for i in re.findall(r"\bD-\d{2}\b", line) if found.get(i, {}).get("status") == "default"]
    return list(dict.fromkeys(out))


def spec_files(repo: Repo) -> dict[str, Path]:
    """Each document of the specification by its name, such as `numbers` or `journal/month`. The map is none of them."""
    base = repo.root / SPEC
    return {p.relative_to(base).with_suffix("").as_posix(): p for p in sorted(base.rglob("*.md")) if p != repo.root / MAP}


def documents(repo: Repo) -> dict[str, str]:
    """The text of each document of the specification by its name."""
    return {name: p.read_text(encoding="utf-8") for name, p in spec_files(repo).items()}


def design(repo: Repo) -> list[str]:
    """The approved design: a map of its documents, and pictures in folders that each have a list."""
    base, bad = repo.root / DESIGN, []
    if not (repo.root / DESIGN_MAP).is_file():
        return bad
    leads = {}
    for p in sorted(base.rglob("*.md")):
        name, text = p.relative_to(repo.root).as_posix(), p.read_text(encoding="utf-8")
        targets = re.findall(r"\]\((?!https?:|mailto:)([^)\s]+)\)", without_code(text))
        leads[p] = {(p.parent / t.partition("#")[0]).resolve() for t in targets if not t.startswith("#")}
        bad += [f"{name}: link {e}" for t in targets if (e := broken_link(repo, p.parent, p.name + t if t.startswith("#") else t))]
        if (n := len(text.split())) > WORDS:
            bad.append(f"{name}: {n} words, at most {WORDS}: split it by topic")
    on_map = leads[repo.root / DESIGN_MAP]
    bad += [f"{DESIGN_MAP}: {p.relative_to(base).as_posix()} is not on the map" for p in leads if p != repo.root / DESIGN_MAP and p.resolve() not in on_map]
    bad += [f"{p.relative_to(repo.root).as_posix()}: not in the README.md of its folder"
            for p in sorted(base.rglob("*.png")) if p.resolve() not in leads.get(p.parent / "README.md", set())]
    return bad


def spec(repo: Repo) -> int:
    bad, defaults = [], {}
    found = decisions(repo.here(DECISIONS))
    of_spec = {p: name for name, p in spec_files(repo).items()}
    files = [*of_spec, *(p for p in sorted((repo.root / "docs/adr").glob("*.md")) if p.name != "README.md")]
    adrs = {m[1] for p in files if (m := re.match(r"(\d{4})-", p.name))}
    for p in files:
        name, text = p.relative_to(repo.root).as_posix(), p.read_text(encoding="utf-8")
        plain = without_code(text)
        if p in of_spec:
            for i, where in resting(of_spec[p], text, found):
                defaults.setdefault(i, []).append(where)
            if (n := len(text.split())) > WORDS:
                bad.append(f"{name}: {n} words, at most {WORDS}: split it by topic")
            bad += [f"{name}: no line starts with '{w}'" for w in ("Summary:", "Read this when:") if not re.search(f"^{w} \\S", text, re.M)]
        elif not re.search(r"^Status: (Proposed|Accepted|Superseded by ADR-\d{4})\b", text, re.M):
            bad.append(f"{name}: needs a line 'Status: Proposed', 'Accepted' or 'Superseded by ADR-NNNN'")
        bad += [f"{name}: '{w}' left in the text" for w in sorted(set(re.findall(r"\b(TBD|TODO|FIXME)\b|\?\?\?", plain))) if w]
        for i in sorted(set(re.findall(r"\bD-\d{2}\b", plain))):
            if i not in found:
                bad.append(f"{name}: cites {i}, which decisions.md does not have")
            elif found[i]["status"] == "open":
                bad.append(f"{name}: rests on {i}, which is still open")
        bad += [f"{name}: cites ADR-{n}, which does not exist" for n in sorted(set(re.findall(r"\bADR-(\d{4})\b", plain)) - adrs)]
        for target in re.findall(r"\]\((?!https?:|mailto:)([^)\s]+)\)", plain):
            own = target.startswith("#")
            err = broken_link(repo, p.parent, p.name + target if own else target)
            if err:
                bad.append(f"{name}: link {err}")
    if (text := repo.here(MAP)) is not None:
        linked = {t.partition("#")[0] for t in re.findall(r"\]\(([^)\s]+)\)", without_code(text))}
        bad += [f"{MAP}: {name}.md is not on the map" for name in of_spec.values() if f"{name}.md" not in linked]
        bad += [f"{MAP}: link {e}" for t in sorted(set(re.findall(r"\]\((?!https?:)([^)\s]+)\)", text)))
                if (e := broken_link(repo, repo.root / SPEC, "README.md" + t if t.startswith("#") else t))]
    bad += spec_lists.problems(documents(repo)) + spec_form.problems(documents(repo), repo.here(QUESTIONS))
    bad += design(repo)
    print("\n".join(bad) if bad else f"{len(files)} documents, no findings")
    if defaults:
        print("Rests on a default, to be rewritten if the answer changes:")
        print("\n".join(f"- {i}: {'; '.join(w)}" for i, w in sorted(defaults.items())))
    return 1 if bad else 0


# ---------------------------------------------------------------- backlog

def validate(value, schema: dict, root: dict, where: str = "$") -> list[str]:
    """The part of JSON Schema that feature_list.schema.json uses."""
    if "$ref" in schema:
        node = root
        for key in schema["$ref"].removeprefix("#/").split("/"):
            node = node[key]
        return validate(value, node, root, where)
    kinds = {"object": dict, "array": list, "string": str, "boolean": bool}
    if "type" in schema and not isinstance(value, kinds[schema["type"]]):
        return [f"{where}: should be {schema['type']}"]
    bad = []
    if "const" in schema and value != schema["const"]:
        bad.append(f"{where}: should be {schema['const']!r}")
    if "enum" in schema and value not in schema["enum"]:
        bad.append(f"{where}: {value!r} is not one of {schema['enum']}")
    if isinstance(value, str):
        if "pattern" in schema and not re.search(schema["pattern"], value):
            bad.append(f"{where}: {value[:60]!r} does not match {schema['pattern']}")
        if len(value) < schema.get("minLength", 0) or len(value) > schema.get("maxLength", 10**9):
            bad.append(f"{where}: length {len(value)} is out of range")
    if isinstance(value, list):
        if len(value) < schema.get("minItems", 0):
            bad.append(f"{where}: needs at least {schema['minItems']} entries")
        for i, item in enumerate(value):
            bad += validate(item, schema.get("items", {}), root, f"{where}[{i}]")
    if isinstance(value, dict):
        props = schema.get("properties", {})
        bad += [f"{where}: '{k}' is missing" for k in schema.get("required", []) if k not in value]
        if schema.get("additionalProperties") is False:
            bad += [f"{where}: '{k}' is not a known field" for k in value if k not in props]
        for k, sub in props.items():
            if k in value:
                bad += validate(value[k], sub, root, f"{where}.{k}")
    return bad


def load_features(text: str | None) -> list[dict]:
    try:
        return json.loads(text or "")["features"]
    except (ValueError, KeyError, TypeError) as e:
        raise Broken(f"{FEATURES} can't be read: {e}") from e


def ready(features: list[dict]) -> list[dict]:
    done = {f["id"] for f in features if f["passes"]}
    return [f for f in features if not f["passes"] and done.issuperset(f["depends_on"])]


def place(name: str, heading: str) -> str:
    return f"{SPEC}/{name}.md#{next(iter(anchors('# ' + heading)))}"


def uncovered(docs: dict[str, str], data: dict) -> list[str]:
    """What the specification demands and no feature delivers, and what a feature delivers and no document demands.

    An invariant or a journey needs a feature that names it in `covers`. A heading needs one that names it as the source of a
    criterion or in `spec_refs`. Either may stand in `left_out` instead, with the reason."""
    demanded, features = spec_lists.required(docs), data["features"]
    out = {x["what"] for x in data.get("left_out", [])}
    covered = {c for f in features for c in f["covers"]}
    bad = [f"{f['id']} covers {c!r}, which is no invariant and no journey of the specification" for f in features for c in f["covers"] if c not in demanded]
    bad += [f"{n} ({d}) is covered by no feature and not in left_out" for n, d in demanded.items() if n not in covered and n not in out]
    read = {r for f in features for r in named(f)}
    known = {*demanded, *(f"{SPEC}/{name}.md" for name in docs), *(place(d, h) for d, text in docs.items() for _, h, _ in spec_lists.sections(text))}
    for name, heading in spec_lists.headings(docs):
        if not {place(name, heading), f"{SPEC}/{name}.md"} & out and place(name, heading) not in read:
            bad.append(f"{place(name, heading)} is read by no feature and not in left_out")
    return bad + [f"left_out names {w!r}, which the specification doesn't have" for w in sorted(out - known)]


def named(feature: dict) -> list[str]:
    return [*feature["spec_refs"], *(a["source"] for a in feature["acceptance"])]


def to_read(docs: dict[str, str], feature: dict) -> int:
    """The words of the specification a feature names: the section where it names a heading, with those below it, else the whole document."""
    total = 0
    for name, text in docs.items():
        wanted = {r.partition("#")[2] for r in named(feature) if r.partition("#")[0] == f"{SPEC}/{name}.md"}
        inside = 0  # the level of the wanted heading we are below, 0 for none
        for level, heading, body in spec_lists.sections(text) if "" not in wanted else ():
            if not inside or level <= inside:
                inside = level if place(name, heading).partition("#")[2] in wanted else 0
            total += len(body.split()) if inside else 0
        total += len(text.split()) if "" in wanted else 0
    return total


def backlog(repo: Repo, against: str | None, branch: str | None) -> int:
    text = repo.here(FEATURES)
    if text is None:
        print("no backlog yet")
        return 0
    features = load_features(text)
    schema = json.loads(repo.here("docs/backlog/feature_list.schema.json"))
    bad = validate(json.loads(text), schema, schema)
    if not bad:
        seen: set[str] = set()
        for f in features:
            if f["id"] in seen:
                bad.append(f"{f['id']} appears twice")
            bad += [f"{f['id']} depends on {d}, which does not come before it" for d in f["depends_on"] if d not in seen]
            bad += [f"{f['id']}: {e}" for r in named(f) if (e := broken_link(repo, repo.root, r))]
            seen.add(f["id"])
        if not bad:
            docs = documents(repo)
            bad = uncovered(docs, json.loads(text))
            bad += [f"{f['id']} sends its session to {n} words of the specification, at most {READ}: name headings instead of documents, or cut it"
                    for f in features if (n := to_read(docs, f)) > READ]
    branch = branch or repo.branch()
    before = None
    if against:  # what this branch changed, not what others have finished since it began
        fork = (repo.git("merge-base", against, "HEAD") or "").strip()
        if not fork:
            raise Broken(f"can't compare with {against}; is it fetched?")
        before = repo.on(fork, FEATURES)
    if before is not None and not branch.startswith("backlog/"):
        old, new = {f["id"]: f for f in load_features(before)}, {f["id"]: f for f in features}
        if list(old) != list(new):
            bad.append("features were added, removed or reordered; that belongs on a backlog/ branch")
        flipped = []
        for i in old.keys() & new.keys():
            changed = sorted(k for k in old[i].keys() | new[i].keys() if old[i].get(k) != new[i].get(k))
            if changed == ["passes"] and new[i]["passes"] is True:
                flipped.append(i)
            elif changed:
                bad.append(f"{i}: {', '.join(changed)} changed; a feature branch may only set passes to true")
        if len(flipped) > 1 and not branch.startswith(MILESTONES):
            bad.append(f"passes was set for {', '.join(sorted(flipped))}; one pull request delivers one feature")
    print("\n".join(bad) if bad else f"{len(features)} features, {sum(f['passes'] for f in features)} pass")
    if not bad:
        start = ready(features)
        print(f"ready to start: {', '.join(f['id'] for f in start) or 'none'} ({len({f['module'] for f in start})} modules)")
    return 1 if bad else 0


# ---------------------------------------------------------------- protected files and the stamp

def rule_for(rules: list[dict], path: str) -> dict | None:
    return next((r for r in rules if path == r["path"] or (r["path"].endswith("/") and path.startswith(r["path"]))), None)


def allowed(rule: dict | None, branch: str) -> bool:
    return rule is None or "*" in rule["branches"] or any(branch.startswith(b) for b in rule["branches"])


def protected(repo: Repo, against: str, branch: str | None) -> int:
    branch = branch or repo.branch()
    table = json.loads((Path(__file__).parent / "protected.json").read_text(encoding="utf-8"))
    rules, root = table["rules"], table["root"]
    changed = repo.git("diff", "--name-only", f"{against}...HEAD")
    if changed is None:
        raise Broken(f"can't compare with {against}; is it fetched?")
    bad = [(p, r) for p in changed.splitlines() if not allowed(r := rule_for(rules, p), branch)]
    for p, r in bad:
        print(f"{p}: not on branch '{branch}', only on {', '.join(r['branches'])}: {r['why']}")
    stray = [x for x in (repo.git("ls-tree", "--name-only", "HEAD") or "").splitlines() if x not in root["entries"]]
    for x in stray:
        print(f"{x}: does not belong in the root; {root['why']}")
    print(f"{len(changed.splitlines())} changed files, {len(bad)} protected, {len(stray)} out of place")
    return 1 if bad or stray else 0


def weakened(repo: Repo) -> list[str]:
    env = {k: v for k, v in os.environ.items() if not k.startswith("MAKE") and k != "MFLAGS"}  # not the options of the make that called us
    r = subprocess.run(["make", "-n", "verify"], cwd=repo.root, env=env, capture_output=True, text=True, encoding="utf-8")
    if r.returncode or not r.stdout.strip():
        raise Broken(f"`make -n verify` shows no plan: {r.stderr.strip()[-300:]}")
    bad = [f"`make verify` no longer runs `{c}`" for c in GATE if c not in r.stdout]
    if "check.py stamp" not in r.stdout.strip().splitlines()[-1]:
        bad.append("`make verify` goes on after the record is made; `check.py stamp` has to be its last step")
    return bad


def stamp(repo: Repo, verify: bool) -> int:
    path = (repo.git("rev-parse", "--git-path", "kit-verify") or "").strip()
    tree = (repo.git("rev-parse", "HEAD^{tree}") or "").strip()
    if not path or not tree:
        raise Broken("not a git repository with a commit")
    file = repo.root / path
    dirty = bool((repo.git("status", "--porcelain") or "").strip())
    if verify:
        ok = not dirty and file.is_file() and file.read_text(encoding="utf-8").strip() == tree
        print("make verify passed on this commit" if ok else "make verify has not passed on what is committed now")
        return 0 if ok else 1
    if bad := weakened(repo):
        print("\n".join([*bad, "Put it back. If the gate itself has to change, that belongs on a kit/ or retro/ branch."]))
        return 1
    if dirty:
        print("not recorded: the checks passed, but there are uncommitted changes. Commit them and run make verify again")
        return 0
    file.write_text(tree + "\n", encoding="utf-8")
    print("recorded: make verify passed on this commit")
    return 0


# ---------------------------------------------------------------- GitHub: CI on a pull request, and the lock on main

CHECK = "verify"  # the one check main requires, whatever jobs stand behind it
UNFINISHED = "CI has not finished"
NEVER_RAN = "GitHub did not start CI"
NOT_STARTED = "was not started"  # GitHub's words when the account has no minutes or no valid payment; such a job "fails" in seconds


def gh(repo: Repo, *args: str):
    """What the GitHub CLI answers, read as JSON. Callers only read with it; what changes something stands in night_run.py."""
    exe = shutil.which("gh")
    if not exe:
        raise Broken("the GitHub CLI (gh) is not installed")
    r = subprocess.run([exe, *args], cwd=repo.root, capture_output=True, text=True, encoding="utf-8", errors="replace")
    try:
        if r.returncode == 0:
            return json.loads(r.stdout)
    except ValueError:
        pass
    raise Broken(f"GitHub did not answer `gh {' '.join(args[:2])}`: {(r.stderr or r.stdout).strip()[-300:]}")


def ci_problem(pull: dict, head: str, notes) -> str | None:
    """Why this pull request is not ready to be handed over, with the next step, or None. `notes` fetches a job's messages."""
    link, into = pull["url"], pull.get("baseRefName") or "main"
    if pull["state"] == "MERGED":
        return None
    if pull["headRefOid"] != head:
        return f"the pull request holds {pull['headRefOid'][:8]} and you are on {head[:8]}: push your last commit, then wait for CI"
    if pull["mergeable"] == "CONFLICTING":
        return (f"it conflicts with {into}, and GitHub runs no CI while it does: `git fetch origin`, `git merge origin/{into}`, "
                "settle the conflict so that both changes keep their meaning, run `make verify` and push")
    checks = [c for c in pull["statusCheckRollup"] or [] if c.get("__typename") == "CheckRun"]
    failed = [c for c in checks if c["status"] == "COMPLETED" and c["conclusion"] not in ("SUCCESS", "SKIPPED", "NEUTRAL")]
    if failed:
        job = failed[0]["detailsUrl"].rstrip("/").rsplit("/", 1)[-1]
        said = next((n for n in notes(job) if NOT_STARTED in n), None)
        if said:
            return (f"{NEVER_RAN}: \"{said}\" Only the owner can change that. Running it again won't help. "
                    "End with `Status: BLOCKED`, this message as evidence and `Needed from: owner`")
        run = re.search(r"/runs/(\d+)", failed[0]["detailsUrl"])
        return (f"CI failed in {', '.join(sorted({c['name'] for c in failed}))}: read it with `gh run view {run[1] if run else '<run>'} --log-failed`, "
                "repair the cause, run `make verify` and push")
    if not any(c["name"] == CHECK and c["status"] == "COMPLETED" for c in checks):
        return f"{UNFINISHED}: wait with `gh pr checks {link} --watch`"
    return None


def misdirected(repo: Repo, pull: dict) -> str | None:
    """A feature that goes past the branch of its milestone would reach main one by one again."""
    if pull["state"] != "OPEN" or not (pull.get("headRefName") or "").startswith("feat/"):
        return None
    belongs = start_point(repo).removeprefix("origin/")
    if pull["baseRefName"] == belongs:
        return None
    return (f"the pull request goes into {pull['baseRefName']}, and features belong into {belongs} now: `gh pr edit {pull['url']} --base {belongs}`, "
            f"`git merge origin/{belongs}`, run `make verify` and push")


def verdict(repo: Repo, branch: str) -> dict | None:
    """What the acceptance-checker said last about the work on a branch, as .claude/hooks/verdict.mjs kept it on this machine:
    the verdict and the commit it looked at."""
    folder = (repo.git("rev-parse", "--path-format=absolute", "--git-common-dir") or "").strip()
    file = Path(folder) / "kit-verdicts" / f"{branch.replace('/', '__')}.json"
    return json.loads(file.read_text(encoding="utf-8")) if folder and file.is_file() else None


def ci(repo: Repo, link: str) -> int:
    head = (repo.git("rev-parse", "HEAD") or "").strip()
    pull = gh(repo, "pr", "view", link, "--json", "url,state,headRefOid,headRefName,baseRefName,mergeable,statusCheckRollup")
    place = re.search(r"github\.com/([\w.-]+/[\w.-]+)/pull/", link)
    problem = misdirected(repo, pull) or ci_problem(pull, head, lambda job: [n["message"] for n in gh(repo, "api", f"repos/{place[1] if place else '{owner}/{repo}'}/check-runs/{job}/annotations")])
    print(problem or ("merged already" if pull["state"] == "MERGED" else f"CI passed on {head[:8]}"))
    return 1 if problem else 0


def github_problems(branch: dict, rules: list[dict], settings: dict, private: bool) -> list[str]:
    """What stands between main and an agent with write access. `private`: D-15 wants the repository private."""
    classic = branch.get("protected") and branch.get("protection") or {}
    required = set((classic.get("required_status_checks") or {}).get("contexts") or [])
    required |= {c["context"] for r in rules if r["type"] == "required_status_checks" for c in r["parameters"]["required_status_checks"]}
    bad = []
    if not branch.get("protected") and not any(r["type"] == "pull_request" for r in rules):
        bad.append("main is not protected on GitHub; an unattended agent could push to it")
    if CHECK not in required:
        bad.append(f"main does not require the check `{CHECK}`; a pull request can be merged while CI is red or never ran")
    if private and settings.get("visibility") != "PRIVATE":
        bad.append(f"the repository is {str(settings.get('visibility')).lower()}, and D-15 says it is private because it holds a customer's files")
    return bad


def github(repo: Repo) -> list[str]:
    wanted = re.search(r"^\| D-15 \| The repository is private\b", repo.on(repo.main_ref(), DECISIONS) or "", re.M)
    return github_problems(gh(repo, "api", "repos/{owner}/{repo}/branches/main"), gh(repo, "api", "repos/{owner}/{repo}/rules/branches/main"),
                           gh(repo, "repo", "view", "--json", "visibility"), bool(wanted))


def main(argv: list[str] | None = None) -> int:
    for s in (sys.stdout, sys.stderr):
        if hasattr(s, "reconfigure"):
            s.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--repo", default=str(Path(__file__).resolve().parents[2]))
    sub = p.add_subparsers(dest="what", required=True)
    s = sub.add_parser("stage")
    s.add_argument("--require", choices=STAGES)
    s.add_argument("--doc", choices=[*TOPICS, "all"])
    sub.add_parser("spec")
    for name in ("backlog", "protected"):
        s = sub.add_parser(name)
        s.add_argument("--against", default=None)
        s.add_argument("--branch")
    s = sub.add_parser("stamp")
    s.add_argument("--verify", action="store_true")
    sub.add_parser("base").add_argument("--new", action="store_true")
    sub.add_parser("ci").add_argument("link")
    sub.add_parser("github")
    a = p.parse_args(argv)
    repo = Repo(a.repo)
    try:
        if a.what == "stage":
            return stage(repo, a.require, a.doc)
        if a.what == "spec":
            return spec(repo)
        if a.what == "backlog":
            return backlog(repo, a.against, a.branch)
        if a.what == "protected":
            return protected(repo, a.against or repo.main_ref(), a.branch)
        if a.what == "base":
            print(start_point(repo) if a.new else base(repo, repo.branch()))
            return 0
        if a.what == "ci":
            return ci(repo, a.link)
        if a.what == "github":
            bad = github(repo)
            print("\n".join([*bad, "How to set it: docs/spec/development/git-and-ci.md, What GitHub enforces"]) if bad else "GitHub protects main as docs/spec/development/git-and-ci.md says")
            return 1 if bad else 0
        return stamp(repo, a.verify)
    except Broken as e:
        print(f"check.py: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
