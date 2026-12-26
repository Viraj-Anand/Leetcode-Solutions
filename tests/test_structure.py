"""Tests for the multi-source layout: <source>/<problem-folder>/meta.json, counted and indexed by build_readme.py.

Like test_build_readme.py, each test runs the real CLI in a throwaway copy of the repo.
"""

import json

import pytest
import tomllib
from helpers import ROOT
from test_build_readme import repo, run  # noqa: F401  (repo is a pytest fixture)


def add_problem(repo, source, folder, meta=None, files=("solution.py",), raw=None):
    d = repo / source / folder
    d.mkdir(parents=True)
    for f in files:
        (d / f).write_text("pass\n", encoding="utf8")
    if raw is not None:
        (d / "meta.json").write_text(raw, encoding="utf8")
    elif meta is not None:
        (d / "meta.json").write_text(json.dumps(meta), encoding="utf8")
    return d


def readme(repo):
    return (repo / "README.md").read_text(encoding="utf8")


def test_pyproject_has_project_metadata_and_ruff_config():
    cfg = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf8"))
    assert cfg["project"]["name"]
    assert cfg["tool"]["ruff"]["line-length"] > 0
    assert cfg["tool"]["ruff"]["lint"]["select"]


def test_readme_documents_other_platforms():
    text = (ROOT / "README.md").read_text(encoding="utf8")
    assert "## Other platforms" in text
    for name in ("NeetCode", "HackerRank", "Codeforces", "AtCoder"):
        assert f"| {name} |" in text


def test_no_source_folders_gives_zero_counts_and_check_passes(repo):
    assert run(repo, "--check").returncode == 0
    assert "No problems from other platforms yet." in readme(repo)
    assert "| HackerRank | `hackerrank/` | 0 |" in readme(repo)


def test_source_problems_are_counted_and_indexed(repo):
    add_problem(repo, "hackerrank", "solve-me-first",
                {"title": "Solve Me First", "solution": "solution.py", "url": "https://example.com/x", "difficulty": "Easy"})
    add_problem(repo, "hackerrank", "simple-array-sum", {"title": "Simple Array Sum", "solution": "solution.py"})
    add_problem(repo, "atcoder", "abc001-a", {"title": "Heights", "solution": "main.py"}, files=("main.py",))

    result = run(repo)
    assert result.returncode == 0, result.stderr
    text = readme(repo)
    assert "| HackerRank | `hackerrank/` | 2 |" in text
    assert "| AtCoder | `atcoder/` | 1 |" in text
    assert "| Codeforces | `codeforces/` | 0 |" in text
    assert "| [Solve Me First](https://example.com/x) | Easy | [solution.py](hackerrank/solve-me-first/solution.py) |" in text
    assert "| Simple Array Sum |  | [solution.py](hackerrank/simple-array-sum/solution.py) |" in text
    assert "#### AtCoder" in text and "#### Codeforces" not in text
    assert run(repo, "--check").returncode == 0


def test_leetcode_counts_are_unchanged_by_sources(repo):
    before = readme(repo)
    add_problem(repo, "neetcode", "p", {"title": "P", "solution": "solution.py"})
    run(repo)
    assert "| **All** |" in readme(repo)
    head = lambda t: t.split("## Other platforms")[0].split("*Last updated")[0]  # noqa: E731
    assert head(readme(repo)) == head(before)


def test_adding_a_source_problem_makes_check_fail_until_rebuilt(repo):
    add_problem(repo, "codeforces", "4a", {"title": "Watermelon", "solution": "solution.py"})
    assert run(repo, "--check").returncode == 1
    assert run(repo).returncode == 0
    assert run(repo, "--check").returncode == 0


@pytest.mark.parametrize("meta, raw, message", [
    (None, None, "has no meta.json"),
    (None, "{not json", "not valid JSON"),
    (None, "[]", "must be a JSON object"),
    ({"solution": "solution.py"}, None, "missing 'title'"),
    ({"title": "T"}, None, "missing 'solution'"),
    ({"title": "", "solution": "solution.py"}, None, "non-empty string"),
    ({"title": "T", "solution": "solution.py", "difficulty": 3}, None, "non-empty string"),
    ({"title": "T", "solution": "solution.py", "extra": "x"}, None, "unknown keys: extra"),
    ({"title": "T", "solution": "missing.py"}, None, "missing linked file: neetcode/bad/missing.py"),
    ({"title": "T", "solution": "../x.py"}, None, "file name inside the folder"),
])
def test_bad_source_metadata_is_rejected_and_nothing_is_written(repo, meta, raw, message):
    add_problem(repo, "neetcode", "bad", meta, raw=raw)
    before = readme(repo)
    result = run(repo)
    assert result.returncode == 1
    assert message in result.stderr
    assert readme(repo) == before


def test_hidden_and_underscore_folders_are_ignored(repo):
    (repo / "neetcode" / "_template").mkdir(parents=True)
    (repo / "neetcode" / ".cache").mkdir()
    assert run(repo).returncode == 0


def test_no_pytest_temp_folders_tracked():
    import shutil
    import subprocess
    from pathlib import Path

    import pytest

    if shutil.which("git") is None:
        pytest.skip("git not available")
    root = Path(__file__).resolve().parent.parent
    out = subprocess.run(
        ["git", "ls-files", "leet-r9-pytest", "pytest-of-*"],
        cwd=root, capture_output=True, text=True,
    )
    if out.returncode != 0:
        pytest.skip("not a git repository")
    assert out.stdout.strip() == ""
