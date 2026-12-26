"""Tests for per-source folders (<source>/<problem-folder>/meta.json) in scripts/build_readme.py.

Each test copies the repo to a temp directory and runs the real CLI there.
"""

import json
import re
import shutil
import subprocess
import sys

import pytest

from helpers import ROOT

SCRIPT = "scripts/build_readme.py"
KEEP_FILES = ["README.md", "problems.json", SCRIPT]
PROBLEM_DIR = re.compile(r"^(\d+-|SQL50)")
IGNORE = shutil.ignore_patterns("__pycache__")


@pytest.fixture
def repo(tmp_path):
    dest = tmp_path / "repo"
    dest.mkdir()
    for rel in KEEP_FILES:
        (dest / rel).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(ROOT / rel, dest / rel)
    for d in ROOT.iterdir():
        if d.is_dir() and PROBLEM_DIR.match(d.name):
            shutil.copytree(d, dest / d.name, ignore=IGNORE)
    return dest


def run(repo, *args):
    return subprocess.run([sys.executable, str(repo / SCRIPT), *args],
                          cwd=repo, capture_output=True, text=True, encoding="utf8")


def add(repo, source, folder, meta, solution_name="solution.py", write_solution=True, write_meta=True):
    d = repo / source / folder
    d.mkdir(parents=True)
    if write_solution:
        (d / solution_name).write_text("pass\n", encoding="utf8")
    if write_meta:
        (d / "meta.json").write_text(meta if isinstance(meta, str) else json.dumps(meta), encoding="utf8")
    return d


def readme(repo):
    return (repo / "README.md").read_text(encoding="utf8")


def test_no_source_folders_shows_zero_counts(repo):
    r = run(repo)
    assert r.returncode == 0, r.stderr
    text = readme(repo)
    assert "## Other platforms" in text
    assert "| NeetCode | `neetcode/` | 0 |" in text
    assert "No problems from other platforms yet." in text


def test_source_problem_is_counted_and_indexed(repo):
    add(repo, "neetcode", "two-sum",
        {"title": "Two Sum", "solution": "solution.py", "url": "https://neetcode.io/problems/two-integer-sum",
         "difficulty": "Easy"})
    r = run(repo)
    assert r.returncode == 0, r.stderr
    text = readme(repo)
    assert "| NeetCode | `neetcode/` | 1 |" in text
    assert "| HackerRank | `hackerrank/` | 0 |" in text
    assert "[Two Sum](https://neetcode.io/problems/two-integer-sum)" in text
    assert "[solution.py](neetcode/two-sum/solution.py)" in text
    assert "No problems from other platforms yet." not in text


def test_leetcode_total_is_unchanged_by_source_folders(repo):
    before = re.search(r"\| LeetCode \| repo root, `SQL50-solutions/` \| (\d+) \|", (run(repo), readme(repo))[1])
    add(repo, "hackerrank", "a", {"title": "A", "solution": "a.py"}, solution_name="a.py")
    assert run(repo).returncode == 0
    after = re.search(r"\| LeetCode \| repo root, `SQL50-solutions/` \| (\d+) \|", readme(repo))
    assert before and after and before.group(1) == after.group(1)


def test_check_passes_after_build_with_sources(repo):
    add(repo, "atcoder", "abc001", {"title": "ABC 001", "solution": "main.py"}, solution_name="main.py")
    assert run(repo).returncode == 0
    assert run(repo, "--check").returncode == 0


def test_folder_without_meta_json_fails_cleanly(repo):
    add(repo, "codeforces", "1a", {}, write_meta=False)
    r = run(repo)
    assert r.returncode == 1
    assert "meta.json" in r.stderr
    assert "Traceback" not in r.stderr


@pytest.mark.parametrize("meta, needle", [
    ("{not json", "not valid JSON"),
    ("[]", "must be a JSON object"),
    ({"title": "T"}, "missing 'solution'"),
    ({"solution": "solution.py"}, "missing 'title'"),
    ({"title": "", "solution": "solution.py"}, "non-empty string"),
    ({"title": "T", "solution": "solution.py", "extra": "x"}, "unknown keys"),
    ({"title": "T", "solution": "../solution.py"}, "file name inside the folder"),
])
def test_invalid_meta_fails_cleanly(repo, meta, needle):
    add(repo, "neetcode", "bad", meta)
    r = run(repo)
    assert r.returncode == 1
    assert needle in r.stderr
    assert "Traceback" not in r.stderr


def test_missing_solution_file_fails_cleanly(repo):
    add(repo, "neetcode", "x", {"title": "X", "solution": "x.py"}, write_solution=False)
    r = run(repo)
    assert r.returncode == 1
    assert "missing linked file: neetcode/x/x.py" in r.stderr


def test_hidden_and_underscore_folders_are_ignored(repo):
    (repo / "neetcode" / "_template").mkdir(parents=True)
    (repo / "neetcode" / ".cache").mkdir()
    r = run(repo)
    assert r.returncode == 0, r.stderr
    assert "| NeetCode | `neetcode/` | 0 |" in readme(repo)


def test_unknown_source_folder_is_not_scanned(repo):
    (repo / "leetfoo" / "x").mkdir(parents=True)
    assert run(repo).returncode == 0
