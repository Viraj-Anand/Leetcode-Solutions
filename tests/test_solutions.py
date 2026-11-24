"""Repo-wide structural checks: every problem folder is complete and parseable."""

import ast
import re

import pytest

from helpers import ROOT

PROBLEM_DIRS = sorted(
    p for p in ROOT.iterdir() if p.is_dir() and re.match(r"^\d+-", p.name)
)


def test_problem_dirs_found():
    assert PROBLEM_DIRS


@pytest.mark.parametrize("d", PROBLEM_DIRS, ids=lambda p: p.name)
def test_problem_dir_is_complete(d):
    assert (d / "README.md").is_file(), "missing README.md"
    sources = list(d.glob("*.py"))
    assert len(sources) == 1, f"expected exactly one solution file, got {sources}"
    assert sources[0].stem == d.name.split("-", 1)[1], "file name should match slug"
    tree = ast.parse(sources[0].read_text(encoding="utf-8"))
    classes = {n.name for n in tree.body if isinstance(n, ast.ClassDef)}
    assert classes, "no class defined"
