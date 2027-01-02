"""Tests of the kit's own tools. Run: python3 tools/kit/side_by_side.py"""
import atexit
import contextlib
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

KIT = Path(__file__).resolve().parents[1]
ROOT = KIT.parents[1]
sys.path.insert(0, str(KIT))

import check  # noqa: E402
import journal_check  # noqa: E402
import side_by_side  # noqa: E402
import slice_check  # noqa: E402
import spec_form  # noqa: E402
import spec_lists  # noqa: E402

SOURCES = ROOT / "docs/discovery/sources"


def write(root: Path, files: dict[str, str]) -> None:
    for name, text in files.items():
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")


def git(root: Path, *args: str) -> str:
    return subprocess.run(["git", "-C", str(root), "-c", "user.name=t", "-c", "user.email=t@t", *args],
                          capture_output=True, text=True, encoding="utf-8", check=True).stdout


def once(make):
    """Lets `make(folder)` run a single time and gives each test a copy: starting git is what makes these tests slow."""
    kept = []

    def copy(to: Path) -> None:
        if not kept:
            kept.append(tempfile.TemporaryDirectory())
            atexit.register(kept[0].cleanup)
            make(Path(kept[0].name))
        shutil.copytree(kept[0].name, to, dirs_exist_ok=True)
    return copy


def quiet(fn, *args, **kwargs):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = fn(*args, **kwargs)
    return code, out.getvalue()


class JournalCheck(unittest.TestCase):
    """The numbers here were first found with a separate openpyxl script, then written down."""

    @classmethod
    def setUpClass(cls):
        book = journal_check.read_workbook(str(SOURCES / "journal_reports_example.xlsx"))
        meter = journal_check.read_meter_csv(str(SOURCES / "one_input_example1.csv"))
        cls.found = journal_check.check(book, meter)

    def of(self, kind):
        return [f for f in self.found if f["check"] == kind]

    def test_copied_days(self):
        self.assertEqual(len(self.of("copied-day")), 19)
        self.assertEqual(len({f["sheet"] for f in self.of("copied-day")}), 10)

    def test_wrong_dates(self):
        self.assertEqual({(f["sheet"], f["cell"]) for f in self.of("opening-date")}, {("12.25", "B9"), ("08.26", "B9")})
        self.assertEqual([(f["sheet"], f["cell"]) for f in self.of("date-jump")], [("02.26", "V45")])

    def test_averages_count_empty_rows(self):
        self.assertEqual(len({f["sheet"] for f in self.of("diluted-average")}), 12)
        october = next(f for f in self.of("diluted-average") if f["sheet"] == "10.26 2" and f["cell"] == "N49")
        self.assertIn("42.70", october["finding"])
        self.assertIn("75.91", october["finding"])

    def test_june_downtime(self):
        june = next(f for f in self.of("downtime-dropped") if f["sheet"] == "06.26")
        self.assertIn("184.48 h", june["finding"])
        self.assertIn("8.82 Gcal", june["finding"])

    def test_meter_file_proves_the_copies(self):
        self.assertEqual([f["cell"] for f in self.of("differs-from-meter")], ["Y31:AC31", "Y32:AC32"])
        self.assertIn("%m/%d/%Y", self.of("meter-file")[0]["finding"])

    def test_the_density_is_that_of_the_reference(self):
        table = json.loads((ROOT / "tools/reference/expected/density.json").read_text(encoding="utf-8"))
        for row in table:
            with self.subTest(row["temperature"]):
                self.assertAlmostEqual(journal_check.water_density(float(row["temperature"])), float(row["density"]), delta=0.0051)

    def test_clean_sheet_gives_no_finding(self):
        cells = {"B9": 46000.0, "B10": 46003.0, "F49": 0.0, "S11": 72.0, "P11": 6.0, "N49": 71.0, "O49": 61.0}
        for i, r in enumerate((15, 16, 17)):
            cells |= {f"V{r}": 46001.0 + i, f"X{r}": 24.0, f"Y{r}": 2.0 + i / 10, f"Z{r}": 200.0 + i, f"AA{r}": 199.0 + i,
                      f"AB{r}": 70.0 + i, f"AC{r}": 60.0 + i, f"I{r}": 200.0 + i, f"K{r}": 195.5 + i}
        kinds = {f["check"] for f in journal_check.check([("clean", cells)]) if f["sheet"] == "clean"}
        self.assertEqual(kinds, set())


class SliceCheck(unittest.TestCase):
    def test_boundaries(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            write(root, {
                "backend/go.mod": "module example.com/p\n\ngo 1.27\n",
                "backend/internal/modules/metering/store.sql": "CREATE TABLE IF NOT EXISTS reading (id uuid primary key);\n",
                "backend/internal/modules/metering/contract/api.go": "package contract\n",
                "backend/internal/modules/journal/good.go": 'package journal\n\nimport "example.com/p/internal/modules/metering/contract"\n\nvar _ = "the reading of a book"\n',
            })
            modules = root / "backend/internal/modules"
            self.assertEqual(slice_check.crossings(root, modules, "contract"), [])
            self.assertEqual(slice_check.table_crossings(root, modules), [])
            write(root, {
                "backend/internal/modules/journal/bad.go": 'package journal\n\nimport (\n\t"fmt"\n\tstore "example.com/p/internal/modules/metering/internal/store"\n)\n\nconst q = `SELECT id FROM reading`\n',
                "backend/internal/modules/journal/gorm.go": 'package journal\n\nfunc f(db DB) { db.Table("reading") }\n',
            })
            self.assertEqual(len(slice_check.crossings(root, modules, "contract")), 1)
            self.assertEqual(len(slice_check.table_crossings(root, modules)), 2)

    def test_only_a_table_counts_as_a_table(self):
        """A column, a value, a comment or a sentence may use the word that is another module's table."""
        for sql in ("select unit from quantity -- the unit, from unit", "select 1 where kind = 'from unit'", "update quantity set unit = $1",
                    "select 1 from quantity where a is distinct from unit", "can't read the unit from unit files"):
            with self.subTest(sql):
                self.assertNotIn("unit", slice_check.tables_in(sql) if slice_check.IS_SQL.search(sql) else set())
        for sql in ("select * from quantity q, accounts.unit u", 'delete from "unit"', "insert into unit values (1)", "update only unit set a = 1",
                    "select 1 from a left join unit on true", "id uuid references unit", "alter table unit add b int", " from unit where id = $1"):
            with self.subTest(sql):
                self.assertTrue(slice_check.IS_SQL.search(sql))
                self.assertIn("unit", slice_check.tables_in(sql))

    def test_the_environment_does_not_rename_the_contract(self):
        """Windows sets PUBLIC=C:\\Users\\Public for every program; the root Makefile may still choose another name."""
        with tempfile.TemporaryDirectory() as tmp:
            write(Path(tmp), {"tools/kit/kit.mk": (KIT / "kit.mk").read_text(encoding="utf-8"), "Makefile": MAKEFILE, "own.mk": MAKEFILE + "PUBLIC = open\n"})
            for makefile, name in (("Makefile", "contract"), ("own.mk", "open")):
                out = subprocess.run(["make", "-n", "-f", makefile, "slice-check"], cwd=tmp, env=os.environ | {"PUBLIC": r"C:\Users\Public"},
                                     capture_output=True, text=True, encoding="utf-8", check=True).stdout
                self.assertIn(f"--public {name}\n", out)


DECISIONS = """# Decisions

| ID | Decision | Status | Blocks | Source |
| --- | --- | --- | --- | --- |
| D-01 | One service for many customers | decided | - | owner |
| D-02 | Who signs a report | open | spec | - |
"""
ADR = "# ADR-0001: Modules\n\nStatus: Accepted. Date: 2027-01-05.\n"
DOC = """# Data model

Summary: the nouns.
Read this when: you name something.

Rests on D-01. See [decisions](../../discovery/decisions.md#decisions).
"""


# Not the project's own Makefile: that one grows with the product, and these tests must not mind.
MAKEFILE = """SHELL := /bin/bash
include tools/kit/kit.mk

.PHONY: verify
verify: protected-check kit-check spec-check backlog-check slice-check
\t@$(PYTHON) tools/kit/check.py stamp
"""


QUIET = "[gc]\n\tauto = 0\n[maintenance]\n\tauto = false\n"  # no housekeeping after a commit


def feature(fid, **over):
    base = {"id": fid, "title": f"Feature {fid}", "milestone": "M0", "module": "metering", "risk": "normal", "depends_on": [],
            "user_story": "As an operator, I want a thing, so that it works.",
            "acceptance": [{"given": "a", "when": "b", "then": "c", "source": "docs/spec/system/data.md#data-model"}], "covers": [], "spec_refs": ["docs/spec/system/data.md"], "passes": False}
    return base | over


def backlog(*features, left_out=()):
    return json.dumps({"$schema": "./feature_list.schema.json", "features": list(features), "left_out": list(left_out)}, indent=2)


@once
def small(root: Path) -> None:
    git(root, "init", "-q", "--template=", "-b", "main")
    with open(root / ".git/config", "a", encoding="utf-8") as config:
        config.write(QUIET)
    write(root, {"docs/discovery/decisions.md": DECISIONS, "Makefile": MAKEFILE,
                 **{f"tools/kit/{f}": (KIT / f).read_text(encoding="utf-8") for f in ("kit.mk", "protected.json")}})
    git(root, "add", "-A")
    git(root, "commit", "-q", "-m", "x")


class Repo(unittest.TestCase):
    """Runs check.py against a small repository."""

    def setUp(self):
        # In CI this names the pull request's own branch, and check.py would take it for the small repository's.
        hidden = mock.patch.dict(os.environ)
        hidden.start()
        self.addCleanup(hidden.stop)
        os.environ.pop("GITHUB_HEAD_REF", None)
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name).resolve()
        small(self.root)

    def tearDown(self):
        self.tmp.cleanup()

    def commit(self, **files):
        write(self.root, {k.replace("__", "/"): v for k, v in files.items()})
        git(self.root, "add", "-A")
        git(self.root, "commit", "-q", "--allow-empty", "-m", "x")

    def add(self, files):
        write(self.root, files)
        self.commit()

    def run_check(self, *args):
        return quiet(check.main, ["--repo", str(self.root), *args])


class Stage(Repo):
    def test_work_on_a_branch_does_not_open_the_gate(self):
        """Each of the three conditions counts only once it is on main, so each is tried alone on a branch."""
        files = {"docs/spec/system/architecture.md": DOC, "docs/adr/0001-modules.md": ADR,
                 "docs/discovery/decisions.md": DECISIONS.replace("| open |", "| decided |")}
        words = {"docs/spec/system/architecture.md": "docs/spec/system/architecture.md is not on main", "docs/adr/0001-modules.md": "no ADR on main",
                 "docs/discovery/decisions.md": "open decision D-02"}
        self.assertEqual(self.run_check("stage", "--require", "architecture")[0], 0, "D-02 is open and blocks a later stage")
        start = git(self.root, "rev-parse", "HEAD").strip()
        for late, expected in words.items():
            with self.subTest(late):
                git(self.root, "switch", "-q", "-C", "main", start)
                self.add({k: v for k, v in files.items() if k != late})
                git(self.root, "switch", "-q", "-C", "architecture/modules")
                self.add({late: files[late]})
                code, out = self.run_check("stage", "--require", "spec")
                self.assertEqual(code, 3, out)
                self.assertIn(expected, out)
                git(self.root, "switch", "-q", "main")
                git(self.root, "merge", "-q", "--ff-only", "architecture/modules")
                self.assertEqual(self.run_check("stage", "--require", "spec")[0], 0)

    def test_the_backlog_waits_for_every_document_and_for_the_public_pictures(self):
        ready = {"docs/adr/0001-modules.md": ADR, "docs/design/README.md": "# Approved\n",
                 "docs/discovery/decisions.md": DECISIONS.replace("| open |", "| decided |"), "docs/spec/README.md": "# Map\n"}
        self.add(ready | {f"docs/spec/{d}.md": DOC for d in [*check.DOCUMENTS, *check.KEPT] if d not in ("numbers", "journal/comparison")})
        code, out = self.run_check("stage", "--require", "backlog")
        self.assertEqual(code, 3, out)
        self.assertIn("docs/spec/numbers.md is not on main", out)
        self.assertIn("docs/spec/journal/comparison.md is not on main", out)
        self.assertIn("the public pages have no pictures", out)
        self.add({"docs/design/screens/public-site/README.md": "# Pictures\n", "docs/spec/numbers.md": DOC, "docs/spec/journal/comparison.md": DOC})
        self.assertEqual(self.run_check("stage", "--require", "backlog")[0], 0)

    def test_the_pictures_wait_for_the_month_and_for_what_holds_on_every_page(self):
        files = {f"docs/spec/{d}.md": DOC for d in ("journal/month", "pages/working-pages")}
        self.add({"docs/adr/0001-modules.md": ADR, "docs/spec/README.md": "# Map\n", "docs/discovery/decisions.md": DECISIONS.replace("| open |", "| decided |")})
        for name, text in files.items():
            code, out = self.run_check("stage", "--require", "design")
            self.assertEqual(code, 3, out)
            self.assertIn(f"{name} is not on main", out)
            self.add({name: text})
        self.assertEqual(self.run_check("stage", "--require", "design")[0], 0)

    def test_a_proposed_adr_does_not_open_the_gate(self):
        self.add({"docs/spec/system/architecture.md": DOC, "docs/discovery/decisions.md": DECISIONS.replace("| open |", "| decided |"),
                  "docs/adr/0001-modules.md": ADR.replace("Accepted", "Proposed")})
        code, out = self.run_check("stage", "--require", "spec")
        self.assertEqual(code, 3, out)
        self.assertIn("no ADR on main", out)

    def test_the_whole_specification_waits_for_every_decision_a_document_needs(self):
        self.add({"docs/adr/0001-modules.md": ADR, "docs/spec/system/architecture.md": DOC,
                  "docs/discovery/decisions.md": DECISIONS.replace("| open | spec |", "| open | numbers, leaving |")})
        self.assertEqual(self.run_check("stage", "--require", "spec")[0], 0)
        self.assertEqual(self.run_check("stage", "--require", "spec", "--doc", "access")[0], 0)
        for doc in ("numbers", "leaving", "all"):
            code, out = self.run_check("stage", "--require", "spec", "--doc", doc)
            self.assertEqual(code, 3, doc)
            self.assertIn("Run /discover first", out)

    def test_the_skill_the_script_and_the_folder_name_the_same_documents(self):
        entries = re.findall(r"^\d+\. \*\*`([a-z/-]+)`.*(?:\n(?!\d+\. |#).*)*", text := (ROOT / ".claude/skills/spec/documents.md").read_text(encoding="utf-8"), re.M)
        self.assertEqual(entries, list(check.AREAS))
        for name in check.DOCUMENTS:
            self.assertIn(f"`{name}`", text)
        for name in check.KEPT:
            self.assertIn(f"`{name.rpartition('/')[2]}`", text)
        self.assertEqual(len(check.TOPICS), len(set(check.TOPICS)), "decisions.md names a document without its folder")
        self.assertEqual(set(check.spec_files(check.Repo(ROOT))), {*check.DOCUMENTS, *check.KEPT})

    def test_malformed_table_is_an_error_not_a_pass(self):
        self.add({"docs/discovery/decisions.md": DECISIONS.replace("| D-02 | Who signs a report | open |", "| D-02 | Who signs a report | maybe |")})
        self.assertEqual(self.run_check("stage", "--require", "architecture")[0], 1)


class Spec(Repo):
    def test_a_good_document_passes_and_each_fault_is_named(self):
        self.add({"docs/spec/system/data.md": DOC})
        self.assertEqual(self.run_check("spec")[0], 0)
        for fault, text in {
            "Summary": DOC.replace("Summary: the nouns.\n", ""),
            "D-99": DOC + "\nAs D-99 says.\n",
            "D-02": DOC + "\nAs D-02 says.\n",
            "missing.md": DOC + "\n[gone](missing.md)\n",
            "#nowhere": DOC + "\n[gone](../../discovery/decisions.md#nowhere)\n",
            "TBD": DOC + "\nTBD\n",
        }.items():
            with self.subTest(fault):
                write(self.root, {"docs/spec/system/data.md": text})
                code, out = self.run_check("spec")
                self.assertEqual(code, 1)
                self.assertIn(fault, out)


    def test_what_rests_on_a_default_is_listed_by_heading(self):
        self.add({"docs/discovery/decisions.md": DECISIONS.replace("| open |", "| default |"),
                  "docs/spec/system/data.md": DOC + "\n## Signing\n\nThe owner signs (D-02).\n"})
        code, out = self.run_check("spec")
        self.assertEqual(code, 0)
        self.assertIn("- D-02: system/data, Signing", out)
        self.assertNotIn("- D-01", out)


HEAD = "# {}\n\nSummary: a text.\nRead this when: you test.\nStatus: settled\n\n## Purpose\n\nIt is a test.\n"
SMALL = {name: HEAD.format(name.rpartition("/")[2]) + body for name, body in {
    "journal/month": "\n## Out of scope\n\nPaying.\n\n## Dropping files\n\nA person drops files; nothing is lost (I-04).\n\n### Two at once\n\nBoth are read.\n\n## Good when\n\nA beginner closes October.\n",
    "invariants": "\n## Data\n\n- **I-04** Readings are never overwritten.\n",
    "development/test-cases": "\n## The journeys\n\n| Journey | Kind |\n| --- | --- |\n| [October](../journal/month.md#good-when), as sent | end to end |\n"
                              "\n## Which test holds each invariant\n\n| Invariant | Test |\n| --- | --- |\n| I-04 | a property test |\n",
}.items()}


class Lists(Repo):
    """Invariants, journeys and their tests, in a specification of three small documents."""

    def put(self, changed=None):
        write(self.root, {f"docs/spec/{n}.md": text for n, text in (SMALL | (changed or {})).items()})

    def test_both_tables_are_found_in_the_real_specification(self):
        """A heading that is renamed would switch its list off without a word."""
        docs = check.documents(check.Repo(ROOT))
        for heading in (spec_lists.INVARIANTS, spec_lists.JOURNEYS):
            self.assertTrue(spec_lists.rows(docs[spec_lists.TESTS], heading), heading)
        self.assertTrue(any(h == spec_lists.GOOD for text in docs.values() for _, h, _ in spec_lists.sections(text)))

    def test_the_map_names_every_document(self):
        self.put()
        good = "# Map\n\n" + "\n".join(f"- [{n}]({n}.md)" for n in SMALL) + "\n"
        write(self.root, {"docs/spec/README.md": good})
        self.assertEqual(self.run_check("spec")[0], 0, self.run_check("spec")[1])
        write(self.root, {"docs/spec/README.md": good.replace("- [invariants](invariants.md)\n", "- [gone](system/gone.md)\n")})
        code, out = self.run_check("spec")
        self.assertEqual(code, 1)
        self.assertIn("invariants.md is not on the map", out)
        self.assertIn("system/gone.md does not exist", out)

    def test_a_document_that_became_a_dump_is_refused(self):
        self.put({"journal/month": SMALL["journal/month"] + "\nword " * (check.WORDS - 5)})
        code, out = self.run_check("spec")
        self.assertEqual(code, 1)
        self.assertIn("split it by topic", out)

    def test_every_picture_and_document_of_the_design_can_be_found(self):
        self.put()
        good = {"docs/design/README.md": "# Design\n\n- [Sizes](sizes.md)\n- [A period](screens/period/README.md)\n", "docs/design/sizes.md": "# Sizes\n",
                "docs/design/screens/period/README.md": "# Pictures\n\n[computer](period.png)\n", "docs/design/screens/period/period.png": ""}
        write(self.root, good)
        self.assertEqual(self.run_check("spec")[0], 0, self.run_check("spec")[1])
        for changed, finding in (({"docs/design/screens/period/day.png": ""}, "period/day.png: not in the README.md of its folder"),
                                 ({"docs/design/screens/loose.png": ""}, "screens/loose.png: not in the README.md of its folder"),
                                 ({"docs/design/motion.md": "# Motion\n"}, "motion.md is not on the map"),
                                 ({"docs/design/sizes.md": "[gone](gone.md)\n"}, "docs/design/sizes.md: link gone.md does not exist"),
                                 ({"docs/design/sizes.md": "word " * (check.WORDS + 1)}, "split it by topic")):
            with self.subTest(finding):
                write(self.root, changed)
                code, out = self.run_check("spec")
                self.assertEqual(code, 1)
                self.assertIn(finding, out)
                for name in changed:
                    (self.root / name).unlink()
                write(self.root, good)

    def test_each_missing_test_is_found(self):
        for doc, old, new, expected in (
            ("invariants", "overwritten.\n", "overwritten.\n- **I-05** Nobody sees another's.\n", "no test is named for I-05 (invariants)"),
            ("journal/month", "(I-04)", "(I-04, I-06)", "no test is named for I-06 (journal/month)"),
            ("development/test-cases", "| I-04 |", "| I-04, I-09 |", "names a test for I-09, which no document has"),
            ("development/test-cases", "[October](../journal/month.md#good-when)", "October", "says nothing of journal/month"),
        ):
            with self.subTest(expected):
                text = SMALL[doc].replace(old, new)
                self.assertNotEqual(text, SMALL[doc])
                self.put({doc: text})
                code, out = self.run_check("spec")
                self.assertEqual(code, 1)
                self.assertIn(expected, out)


class Form(Repo):
    """The parts of a document in one order, its numbered rules, its status, and the page of technical targets."""

    GOOD = HEAD.format("month") + "\n## Out of scope\n\nPaying.\n\n## Closing\n\n- `MONTH-01` **It must be closed once.**\n\n`MONTH-03` A rule that stands alone.\n\n## Must never happen\n\n- `MONTH-02` Two at once.\n\n## Open questions\n\nHow long.\n"

    def found(self, text, questions="- **Q-07. Who?** One.\n", **others):
        return spec_form.problems({"journal/month": text} | {k.replace("__", "/"): v for k, v in others.items()}, questions)

    def test_a_part_out_of_its_place_is_named(self):
        self.assertIn("no heading 'Purpose'", self.found(self.GOOD.replace("## Purpose", "## Why"))[0])
        text = self.GOOD.replace("## Out of scope\n\nPaying.\n\n", "") + "\n## Out of scope\n\nPaying.\n"
        self.assertIn("'Closing' stands where 'Out of scope' belongs", self.found(text)[0])
        self.assertIn("'Open questions' stands where 'Good when' belongs", self.found(self.GOOD + "\n## Good when\n\nSoon.\n")[0])

    def test_a_rule_number_is_one_address(self):
        for changed, others, expected in (
            (self.GOOD.replace("MONTH-02", "MONTH-01"), {}, "MONTH-01 is given twice"),
            (self.GOOD.replace("`MONTH-02`", "`DAY-02`"), {}, "in two ways, DAY and MONTH"),
            (self.GOOD, {"journal__days": HEAD.format("days") + "\n## Days\n\n- `MONTH-09` A rule.\n"}, "MONTH-, which belongs to journal/month"),
            (self.GOOD, {"system__api": "# Requests\n\nAs `MONTH-08` says.\n"}, "system/api: cites MONTH-08, which no document has"),
        ):
            with self.subTest(expected):
                self.assertIn(expected, "\n".join(self.found(changed, **others)))

    def test_the_status_names_the_questions_that_are_open(self):
        waits = self.GOOD.replace("How long.", "Who signs (Q-07), and what Q-05 settled.")
        self.assertIn("needs the line 'Status: waiting for Q-07'", self.found(waits)[0])
        self.assertEqual(self.found(waits.replace("Status: settled", "Status: waiting for Q-07")), [])
        self.assertIn("needs the line 'Status: settled'", self.found(self.GOOD.replace("Status: settled", "Status: waiting for Q-07"))[0])

    def test_a_target_says_what_its_home_says(self):
        pages = HEAD.format("pages") + "\n## Speed\n\nWithin 2 seconds.\n\n### Size\n\nAt most 260 KB.\n\n## Motion\n\n150 ms.\n"
        row = "| a page | {} | [Pages](../pages/pages.md#speed) | CI |\n"
        self.assertEqual(self.found(self.GOOD, pages__pages=pages, system__targets=row.format("2 seconds, 260 KB")), [])
        self.assertIn("says 150 in 'a page', which pages/pages#speed doesn't", self.found(self.GOOD, pages__pages=pages, system__targets=row.format("150 ms"))[0])

    def test_the_check_of_the_specification_reports_it(self):
        self.put_small()
        self.assertEqual(self.run_check("spec")[0], 0, self.run_check("spec")[1])
        write(self.root, {"docs/spec/invariants.md": SMALL["invariants"].replace("## Purpose", "## Why")})
        code, out = self.run_check("spec")
        self.assertEqual(code, 1)
        self.assertIn("invariants: has no heading 'Purpose'", out)

    def test_the_real_page_of_targets_and_the_real_questions_are_read(self):
        """A table or a list that changes its form would switch its check off without a word."""
        docs = check.documents(check.Repo(ROOT))
        self.assertTrue(spec_form.questions(check.Repo(ROOT).here(check.QUESTIONS)))
        first = next(line for line in docs[spec_form.TARGETS].splitlines() if "260 KB" in line)
        self.assertTrue(spec_form.targets(docs | {spec_form.TARGETS: first.replace("260", "261")}))

    def put_small(self):
        write(self.root, {f"docs/spec/{n}.md": text for n, text in SMALL.items()})


class Coverage(Repo):
    """A backlog may neither forget what the specification demands nor add what it doesn't, nor send a session to read too much."""

    LEFT_OUT = [{"what": f"docs/spec/{n}.md", "why": "demands nothing here"} for n in ("invariants", "development/test-cases")]
    COVERS = ["I-04", "October, as sent"]
    REFS = [f"docs/spec/journal/month.md#{h}" for h in ("dropping-files", "two-at-once")]
    SOURCE = "docs/spec/journal/month.md#good-when"

    def setUp(self):
        super().setUp()
        self.add({**{f"docs/spec/{n}.md": t for n, t in SMALL.items()},
                  "docs/backlog/feature_list.schema.json": (ROOT / "docs/backlog/feature_list.schema.json").read_text(encoding="utf-8")})

    def of(self, left_out=None, source=SOURCE, **over):
        entry = feature("F-001", **{"covers": self.COVERS, "spec_refs": self.REFS,
                                    "acceptance": [{"given": "a", "when": "b", "then": "c", "source": source}]} | over)
        write(self.root, {"docs/backlog/feature_list.json": backlog(entry, left_out=self.LEFT_OUT if left_out is None else left_out)})
        return self.run_check("backlog")

    def test_what_is_covered_or_left_out_with_a_reason_passes(self):
        """Also `Purpose` and `Out of scope`, which demand nothing and stands in no feature."""
        self.assertEqual(self.of()[0], 0, self.of()[1])
        self.assertEqual(self.of(covers=self.COVERS[1:], left_out=[*self.LEFT_OUT, {"what": "I-04", "why": "in the next version"}])[0], 0)

    def test_what_is_forgotten_is_named(self):
        for name in self.COVERS:
            with self.subTest(name):
                code, out = self.of(covers=[c for c in self.COVERS if c != name])
                self.assertEqual(code, 1)
                self.assertIn(f"{name} (", out)
        self.assertIn("docs/spec/journal/month.md#two-at-once is read by no feature", self.of(spec_refs=self.REFS[:1])[1])
        self.assertIn("docs/spec/development/test-cases.md#the-journeys is read by no feature", self.of(left_out=self.LEFT_OUT[:1])[1])

    def test_what_is_invented_is_refused(self):
        self.assertIn("covers 'C-01'", self.of(covers=[*self.COVERS, "C-01"])[1])
        self.assertIn("#nowhere", self.of(source="docs/spec/journal/month.md#nowhere")[1])
        self.assertIn("source", self.of(acceptance=[{"given": "a", "when": "b", "then": "c"}])[1])
        self.assertIn("left_out names 'I-99'", self.of(left_out=[*self.LEFT_OUT, {"what": "I-99", "why": "never heard of it"}])[1])

    def test_a_feature_names_no_more_than_a_session_reads_with_care(self):
        """The section it names counts with those below it, once, and a document named without a heading counts whole."""
        docs = {"journal/month": "# M\n\none\n\n## A\n\ntwo words\n\n### B\n\nthree more words\n\n## C\n\nfour\n"}
        for refs, words in ((["#a"], 5), (["#b"], 3), (["#a", "#b"], 5), (["#c"], 1), (["", "#a"], len(docs["journal/month"].split()))):
            with self.subTest(refs):
                self.assertEqual(check.to_read(docs, {"spec_refs": [f"docs/spec/journal/month.md{r}" for r in refs], "acceptance": []}), words)
        for n in ("a", "b"):
            write(self.root, {f"docs/spec/{n}.md": HEAD.format(n) + "word " * (check.READ // 2)})
        code, out = self.of(spec_refs=[*self.REFS, "docs/spec/a.md", "docs/spec/b.md"])
        self.assertEqual(code, 1)
        self.assertIn("F-001 sends its session to", out)
        self.assertEqual(self.of(spec_refs=[*self.REFS, "docs/spec/a.md"])[0], 0)


class Backlog(Repo):
    def setUp(self):
        super().setUp()
        self.add({"docs/spec/system/data.md": DOC, "docs/backlog/feature_list.schema.json": (ROOT / "docs/backlog/feature_list.schema.json").read_text(encoding="utf-8")})

    def put(self, *features):
        write(self.root, {"docs/backlog/feature_list.json": backlog(*features)})

    def test_order_and_references(self):
        self.put(feature("F-001"), feature("F-002", depends_on=["F-001"]))
        self.assertEqual(self.run_check("backlog")[0], 0)
        self.put(feature("F-001", depends_on=["F-002"]), feature("F-002"))
        self.assertIn("F-002", self.run_check("backlog")[1])
        self.put(feature("F-001", spec_refs=["docs/spec/gone.md"]))
        self.assertEqual(self.run_check("backlog")[0], 1)
        self.put(feature("F-001", risk="huge"))
        self.assertEqual(self.run_check("backlog")[0], 1)

    def test_only_passes_may_change_on_a_feature_branch(self):
        self.put(feature("F-001"), feature("F-002"))
        self.commit()
        git(self.root, "switch", "-q", "-c", "feat/F-001-x")
        self.put(feature("F-001", passes=True), feature("F-002"))
        self.assertEqual(self.run_check("backlog", "--against", "main")[0], 0)
        self.put(feature("F-001", passes=True, acceptance=[{"given": "a", "when": "b", "then": "easier", "source": "docs/spec/system/data.md#data-model"}]), feature("F-002"))
        self.assertIn("acceptance", self.run_check("backlog", "--against", "main")[1])
        self.put(feature("F-001", passes=True), feature("F-002", passes=True))
        self.assertIn("one feature", self.run_check("backlog", "--against", "main")[1])
        git(self.root, "switch", "-q", "-c", "milestone/M0")
        self.assertEqual(self.run_check("backlog", "--against", "main")[0], 0, "a milestone brings many")
        self.put(feature("F-001", passes=True, risk="high"), feature("F-002", passes=True))
        self.assertIn("F-001: passes, risk changed", self.run_check("backlog", "--against", "main")[1])
        self.put(feature("F-001", passes=True), feature("F-002", passes=True))
        git(self.root, "switch", "-q", "-c", "backlog/reorder")
        self.assertEqual(self.run_check("backlog", "--against", "main")[0], 0)


    def test_what_others_finished_meanwhile_is_not_this_branchs_change(self):
        self.put(feature("F-001"), feature("F-002"))
        self.commit()
        git(self.root, "branch", "feat/F-001-x")
        self.put(feature("F-001"), feature("F-002", passes=True))
        self.commit()
        git(self.root, "switch", "-q", "feat/F-001-x")
        self.put(feature("F-001", passes=True), feature("F-002"))
        self.commit()
        code, out = self.run_check("backlog", "--against", "main")
        self.assertEqual(code, 0, out)
        code, out = self.run_check("backlog", "--against", "origin/gone")
        self.assertEqual(code, 1)
        self.assertIn("is it fetched?", out)


class Milestones(Repo):
    """Where a piece of work begins, and what it is compared with."""

    def setUp(self):
        super().setUp()
        self.add({"docs/backlog/feature_list.json": backlog(feature("F-001"), feature("F-101", milestone="M1"))})
        self.remote("main")

    def remote(self, branch, commit="HEAD"):
        git(self.root, "update-ref", f"refs/remotes/origin/{branch}", commit)

    def base(self, *args):
        code, out = self.run_check("base", *args)
        self.assertEqual(code, 0, out)
        return out.strip()

    def test_work_belongs_to_the_open_milestone(self):
        self.assertEqual(self.base("--new"), "origin/main", "nobody has begun M0")
        self.remote("milestone/M0")
        self.remote("milestone/M1")
        self.assertEqual(self.base("--new"), "origin/milestone/M0")
        self.add({"docs/backlog/feature_list.json": backlog(feature("F-001", passes=True), feature("F-101", milestone="M1"))})
        self.remote("main")
        self.assertEqual(self.base("--new"), "origin/milestone/M1", "M0 is on main, its branch counts no more")

    def test_a_branch_is_compared_with_the_milestone_it_holds(self):
        git(self.root, "switch", "-q", "-c", "milestone/M0")
        self.add({"a.txt": "finished in M0"})
        self.remote("milestone/M0")
        self.assertEqual(self.base(), "origin/main", "the milestone itself goes into main")
        git(self.root, "switch", "-q", "-c", "feat/F-002-x")
        self.add({"b.txt": "x"})
        self.assertEqual(self.base(), "origin/milestone/M0")
        git(self.root, "switch", "-q", "main")
        git(self.root, "switch", "-q", "-c", "kit/x")
        self.add({"c.txt": "x"})
        self.assertEqual(self.base(), "origin/main", "work from main doesn't answer for the milestone")

    def test_a_feature_that_goes_past_its_milestone_is_sent_back(self):
        self.remote("milestone/M0")
        repo = check.Repo(str(self.root))
        pull = {"url": "https://github.com/o/r/pull/9", "state": "OPEN", "headRefName": "feat/F-001-x", "baseRefName": "main"}
        self.assertIn("gh pr edit https://github.com/o/r/pull/9 --base milestone/M0", check.misdirected(repo, pull))
        for fine in ({"baseRefName": "milestone/M0"}, {"headRefName": "kit/x"}, {"headRefName": "fix/x"}, {"state": "MERGED"}):
            self.assertIsNone(check.misdirected(repo, pull | fine))


class Protected(Repo):
    def test_a_feature_branch_may_not_touch_the_rules(self):
        git(self.root, "switch", "-q", "-c", "feat/F-001-x")
        self.add({"backend/internal/modules/metering/a.go": "package metering\n"})
        self.assertEqual(self.run_check("protected", "--against", "main")[0], 0)
        self.add({".claude/settings.json": "{}"})
        code, out = self.run_check("protected", "--against", "main")
        self.assertEqual(code, 1)
        self.assertIn(".claude/settings.json", out)
        self.assertEqual(self.run_check("protected", "--against", "main", "--branch", "retro/2027-02")[0], 0)

    def test_a_name_is_settled_where_it_is_written_and_a_decision_is_not(self):
        git(self.root, "switch", "-q", "-c", "spec/data-model")
        self.add({"docs/discovery/glossary.md": "| x | y | z |\n"})
        self.assertEqual(self.run_check("protected", "--against", "main")[0], 0)
        self.assertEqual(self.run_check("protected", "--against", "main", "--branch", "feat/F-001-x")[0], 1)
        self.add({"docs/discovery/decisions.md": DECISIONS + "\n"})
        self.add({"docs/discovery/evidence.md": "| E-01 | x |\n"})
        out = self.run_check("protected", "--against", "main")[1]
        self.assertIn("docs/discovery/decisions.md", out)
        self.assertNotIn("docs/discovery/evidence.md", out)

    def test_the_root_takes_nothing_new(self):
        git(self.root, "switch", "-q", "-c", "feat/F-001-x")
        self.add({"deploy/compose.yml": "services: {}\n"})
        self.assertEqual(self.run_check("protected", "--against", "main")[0], 0)
        self.add({"NOTES.md": "x\n", "scripts/a.sh": "x\n"})
        code, out = self.run_check("protected", "--against", "main")
        self.assertEqual(code, 1)
        self.assertIn("NOTES.md: does not belong in the root", out)
        self.assertIn("scripts: does not belong in the root", out)


class Stamp(Repo):
    def test_the_stamp_belongs_to_one_clean_tree(self):
        self.assertEqual(self.run_check("stamp")[0], 0)
        self.assertEqual(self.run_check("stamp", "--verify")[0], 0)
        write(self.root, {"late.txt": "changed after the check"})
        self.assertEqual(self.run_check("stamp", "--verify")[0], 1)
        self.add({"a.txt": "1"})
        self.assertEqual(self.run_check("stamp", "--verify")[0], 1)
        write(self.root, {"b.txt": "2"})
        self.assertIn("not recorded", self.run_check("stamp")[1])
        self.commit()
        self.assertEqual(self.run_check("stamp", "--verify")[0], 1)

    def test_a_weaker_gate_gets_no_record(self):
        last = "\t@$(PYTHON) tools/kit/check.py stamp"
        self.add({"Makefile": MAKEFILE.replace("verify: ", "verify: lint ") + "\nlint:\n\t@echo lint\n"})
        self.assertEqual(self.run_check("stamp")[0], 0, "a feature may add its own checks")
        for text, words in {
            MAKEFILE.replace(" slice-check", ""): "no longer runs `slice_check.py imports`",
            MAKEFILE + "\nkit-tests:\n\t@echo fine\n": "no longer runs `side_by_side.py`",
            MAKEFILE + "\nkit-check:\n\t@echo fine\n": "no longer runs `config_check.py`",
            MAKEFILE.replace(last, f"{last}\n\t@echo one more check"): "goes on after the record",
            MAKEFILE.replace(last, ""): "goes on after the record",
        }.items():
            with self.subTest(words):
                self.add({"Makefile": text})
                code, out = self.run_check("stamp")
                self.assertEqual(code, 1, out)
                self.assertIn(words, out)
                self.assertEqual(self.run_check("stamp", "--verify")[0], 1)


class SideBySide(unittest.TestCase):
    def test_a_test_that_fails_breaks_or_does_not_run_fails_the_whole(self):
        good = "import unittest\nclass A(unittest.TestCase):\n    def test_a(self): pass\n    def test_b(self): pass\n"
        for name, text, code, words in (("good", good, 0, "2 tests passed"), ("fails", good.replace("b(self): pass", "b(self): self.fail('red')"), 1, "red"),
                                        ("broken", "import nothing_of_that_name\n", 1, "nothing_of_that_name"), ("empty", "", 1, "no tests"),
                                        ("lost", good + "import os\nif os.path.samefile('.', os.path.dirname(__file__)): os._exit(0)  # only in the process that should run it\n", 1, "2 tests were found and 0 ran")):
            with self.subTest(name), tempfile.TemporaryDirectory() as tmp:
                write(Path(tmp), {f"test_side_{name}.py": text})
                got, out = quiet(side_by_side.main, Path(tmp))
                self.assertEqual(got, code, out)
                self.assertIn(words, out)


class Ci(unittest.TestCase):
    """What a session is told about its pull request. The shapes are GitHub's, copied from pull requests 3 and 9."""
    HEAD = "b5f7b715e1e9fa985385b48490253bf5a36035fa"
    # Word for word what GitHub wrote on pull request 3, and on 231 jobs of WTrain.
    NO_MONEY = "The job was not started because recent account payments have failed or your spending limit needs to be increased."

    def job(self, name="verify", conclusion="SUCCESS", status="COMPLETED"):
        return {"__typename": "CheckRun", "name": name, "status": status, "conclusion": conclusion, "detailsUrl": "https://github.com/o/r/actions/runs/51/job/160"}

    def problem(self, *jobs, notes=(), **over):
        pull = {"url": "https://github.com/o/r/pull/9", "state": "OPEN", "headRefOid": self.HEAD, "mergeable": "MERGEABLE", "statusCheckRollup": list(jobs)}
        return check.ci_problem(pull | over, self.HEAD, lambda job: list(notes))

    def test_green_on_this_commit_passes(self):
        self.assertIsNone(self.problem(self.job("e2e", "SKIPPED"), self.job()))
        self.assertIsNone(self.problem(self.job(conclusion="FAILURE"), state="MERGED"))

    def test_each_fault_names_the_next_step(self):
        for words, why in {
            "push your last commit": self.problem(self.job(), headRefOid="0" * 40),
            "git merge origin/main": self.problem(self.job(), mergeable="CONFLICTING"),
            "git merge origin/milestone/M0": self.problem(self.job(), mergeable="CONFLICTING", baseRefName="milestone/M0"),
            "gh run view 51 --log-failed": self.problem(self.job("backend", "FAILURE"), self.job(conclusion="FAILURE"), notes=["Process completed with exit code 2."]),
            "failed in backend": self.problem(self.job("backend", "CANCELLED"), self.job(conclusion=None, status="IN_PROGRESS")),
            "--watch": self.problem(self.job("kit"), self.job(conclusion=None, status="IN_PROGRESS")),
            "has not finished": self.problem(),
        }.items():
            with self.subTest(words):
                self.assertIn(words, why or "")

    def test_a_job_that_never_started_is_the_owners_to_solve(self):
        why = self.problem(self.job(conclusion="FAILURE"), notes=[self.NO_MONEY])
        self.assertIn("Needed from: owner", why)
        self.assertNotIn("--log-failed", why)


class GitHub(unittest.TestCase):
    RULES = json.loads((ROOT / ".github/main-ruleset.json").read_text(encoding="utf-8"))["rules"]
    OPEN = {"protected": False, "protection": {"enabled": False, "required_status_checks": {"checks": [], "contexts": []}}}  # this repository on 27 December 2026
    PRIVATE = {"visibility": "PRIVATE"}

    def test_the_ruleset_we_ship_is_enough(self):
        self.assertEqual(check.github_problems(self.OPEN, self.RULES, self.PRIVATE, True), [])

    def test_the_older_protection_counts_too(self):
        old = {"protected": True, "protection": {"required_status_checks": {"contexts": ["verify"]}}}
        self.assertEqual(check.github_problems(old, [], self.PRIVATE, True), [])

    def test_each_gap_is_named(self):
        self.assertEqual(len(check.github_problems(self.OPEN, [], self.PRIVATE, True)), 2)
        only_pulls = [r for r in self.RULES if r["type"] != "required_status_checks"]
        self.assertIn("does not require the check", check.github_problems(self.OPEN, only_pulls, self.PRIVATE, True)[0])
        self.assertIn("D-15", check.github_problems(self.OPEN, self.RULES, {"visibility": "PUBLIC"}, True)[0])
        self.assertEqual(check.github_problems(self.OPEN, self.RULES, {"visibility": "PUBLIC"}, False), [])


if __name__ == "__main__":
    unittest.main()
