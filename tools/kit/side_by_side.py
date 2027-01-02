#!/usr/bin/env python3
"""Run every Python test of the kit, in several processes at once: python3 tools/kit/side_by_side.py

It finds the tests as `unittest discover` does, deals them out like cards, and counts them again at the end: a test that
was found and didn't run fails the whole. One file or test alone: `python3 -m unittest test_tools` in the folder of the
tests. Standard library only.
"""
from __future__ import annotations

import os
import re
import subprocess
import sys
import unittest
from pathlib import Path

TESTS = Path(__file__).resolve().parent / "tests"
AT_ONCE = min(os.cpu_count() or 1, 6)  # most of the time goes to git, and more than six only wait for the disk


def names(suite: unittest.TestSuite) -> list[str]:
    return [n for t in suite for n in (names(t) if isinstance(t, unittest.TestSuite) else [t.id()])]


def main(folder: Path = TESTS) -> int:
    loader = unittest.TestLoader()
    found = names(loader.discover(str(folder)))
    if loader.errors or not found:
        print("\n".join(loader.errors) or f"no tests in {folder}")
        return 1
    hands = [found[i::AT_ONCE] for i in range(min(AT_ONCE, len(found)))]
    started = [subprocess.Popen([sys.executable, "-m", "unittest", *hand], cwd=folder, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                text=True, encoding="utf-8", errors="replace", env=os.environ | {"PYTHONIOENCODING": "utf-8"}) for hand in hands]
    ran, bad = 0, 0
    for p in started:
        out = p.communicate()[0]
        ran += sum(map(int, re.findall(r"^Ran (\d+) tests? in", out, re.M)))
        if p.returncode:
            bad += 1
            print(out)
    if ran != len(found):
        print(f"{len(found)} tests were found and {ran} ran")
    if bad or ran != len(found):
        return 1
    print(f"{ran} tests passed, in {len(hands)} processes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
