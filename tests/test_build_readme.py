"""Tests for scripts/build_readme.py, especially its --check mode.

Each test copies the repo to a temp directory and runs the real CLI there, so the
checked-in README.md is never modified by the test run.
"""

import hashlib
import json
import re
import shutil
import subprocess
import sys

import pytest

from helpers import ROOT

SCRIPT = "scripts/build_readme.py"
KEEP_FILES = ["README.md", "problems.json", SCRIPT]
# problem folders: '<number>-<slug>' and the SQL50-solutions tree
PROBLEM_DIR = re.compile(r"^(\d+-|SQL50)")
IGNORE = shutil.ignore_patterns("__pycache__")


@pytest.fixture
def repo(tmp_path):
    """A throwaway copy holding only what build_readme.py reads.

    It is an allowlist, not a copy of ROOT: pytest's temp directories (which may sit
    inside the repo) and tests/ are never copied, so the copy cannot recurse into
    itself or pull in stale test modules.
    """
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


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def test_check_passes_when_readme_is_current(repo):
    before = digest(repo / "README.md")
    result = run(repo, "--check")
    assert result.returncode == 0, result.stderr
    assert digest(repo / "README.md") == before


def test_check_fails_when_readme_is_stale_and_does_not_rewrite_it(repo):
    readme = repo / "README.md"
    stale = readme.read_text(encoding="utf8") + "\nA hand edit that the generator would remove.\n"
    readme.write_text(stale, encoding="utf8", newline="\n")
    before = digest(readme)

    result = run(repo, "--check")

    assert result.returncode != 0
    assert "out of date" in result.stderr
    assert digest(readme) == before, "--check must not rewrite README.md"


def test_check_ignores_only_the_last_updated_date(repo):
    readme = repo / "README.md"
    text = readme.read_text(encoding="utf8")
    aged = re.sub(r"Last updated [\d-]+", "Last updated 2000-01-01", text, count=1)
    assert aged != text, "fixture README has no 'Last updated' line to age"
    readme.write_text(aged, encoding="utf8", newline="\n")

    assert run(repo, "--check").returncode == 0


def test_check_fails_when_readme_is_missing(repo):
    (repo / "README.md").unlink()
    result = run(repo, "--check")
    assert result.returncode != 0
    assert not (repo / "README.md").exists(), "--check must not create README.md"


def test_check_fails_and_names_the_file_when_a_linked_solution_is_missing(repo):
    probs = json.loads((repo / "problems.json").read_text(encoding="utf8"))
    folder, info = next((k, v) for k, v in probs.items() if not k.startswith("SQL50"))
    gone = repo / folder / f"{info['slug']}.py"
    gone.unlink()
    readme_before = digest(repo / "README.md")

    result = run(repo, "--check")

    assert result.returncode == 1
    assert "missing linked file" in result.stderr
    assert gone.relative_to(repo).as_posix().replace("\\", "/") in result.stderr.replace("\\", "/")
    assert "Traceback" not in result.stderr
    assert digest(repo / "README.md") == readme_before


def test_default_mode_rewrites_stale_readme_to_match_check(repo):
    readme = repo / "README.md"
    readme.write_text("stale\n", encoding="utf8", newline="\n")

    assert run(repo).returncode == 0
    assert readme.read_text(encoding="utf8") != "stale\n"
    assert run(repo, "--check").returncode == 0


def test_check_fails_when_a_folder_is_not_in_problems_json(repo):
    shutil.copytree(repo / "1-two-sum", repo / "999-brand-new")
    readme_before = digest(repo / "README.md")

    result = run(repo, "--check")

    assert result.returncode == 1
    assert "999-brand-new" in result.stderr
    assert "Traceback" not in result.stderr
    assert digest(repo / "README.md") == readme_before


def test_stray_file_named_like_a_problem_is_not_treated_as_a_folder(repo):
    # a notes file whose name matches the folder pattern must not fail --check
    (repo / "999-scratch-notes.txt").write_text("notes\n", encoding="utf8")
    readme_before = digest(repo / "README.md")

    result = run(repo, "--check")

    assert result.returncode == 0, result.stderr
    assert "999-scratch-notes.txt" not in result.stderr
    assert digest(repo / "README.md") == readme_before


def test_check_fails_when_two_folders_share_a_slug(repo):
    probs = json.loads((repo / "problems.json").read_text(encoding="utf8"))
    shutil.copytree(repo / "1-two-sum", repo / "999-two-sum")
    probs["999-two-sum"] = probs["1-two-sum"]
    (repo / "problems.json").write_text(json.dumps(probs), encoding="utf8")

    result = run(repo, "--check")

    assert result.returncode == 1
    assert "duplicate slug" in result.stderr
    assert "Traceback" not in result.stderr


def test_malformed_problems_json_is_a_clean_error(repo):
    (repo / "problems.json").write_text("{not json", encoding="utf8")

    result = run(repo, "--check")

    assert result.returncode == 1
    assert "problems.json" in result.stderr
    assert "Traceback" not in result.stderr


def test_unreadable_problems_json_is_a_clean_error(repo):
    (repo / "problems.json").unlink()
    (repo / "problems.json").mkdir()  # a directory cannot be read as a file
    readme_before = digest(repo / "README.md")

    result = run(repo, "--check")

    assert result.returncode == 1
    assert "problems.json" in result.stderr
    assert "Traceback" not in result.stderr
    assert digest(repo / "README.md") == readme_before


def test_problems_json_with_utf8_bom_is_accepted(repo):
    # Windows PowerShell 5.1 and Notepad often save UTF-8 with a byte-order mark
    raw = (repo / "problems.json").read_bytes()
    (repo / "problems.json").write_bytes(b"\xef\xbb\xbf" + raw)

    result = run(repo, "--check")

    assert result.returncode == 0, result.stderr
    assert "Traceback" not in result.stderr


def test_problems_json_entry_with_bad_difficulty_is_a_clean_error(repo):
    (repo / "problems.json").write_text(json.dumps(
        {"1-two-sum": {"slug": "two-sum", "id": 1, "title": "Two Sum", "difficulty": "Med"}}), encoding="utf8")

    result = run(repo, "--check")

    assert result.returncode == 1
    assert "1-two-sum" in result.stderr
    assert "difficulty" in result.stderr
    assert "Traceback" not in result.stderr


@pytest.mark.parametrize("blank", ["", "   "])
def test_problems_json_entry_with_blank_title_is_a_clean_error(repo, blank):
    # verify_problems.py refuses blank titles; build_readme.py must too, or the README gets an empty link text
    path = repo / "problems.json"
    probs = json.loads(path.read_text(encoding="utf8"))
    probs["1-two-sum"]["title"] = blank
    path.write_text(json.dumps(probs), encoding="utf8")

    result = run(repo, "--check")

    assert result.returncode == 1
    assert "1-two-sum" in result.stderr
    assert "title" in result.stderr
    assert "Traceback" not in result.stderr


def test_unreadable_readme_is_a_clean_error_in_check_mode(repo):
    (repo / "README.md").write_bytes(b"\xff\xfe not utf-8 \x80")

    result = run(repo, "--check")

    assert result.returncode == 1
    assert "README.md" in result.stderr
    assert "Traceback" not in result.stderr


def test_unwritable_readme_is_a_clean_error_in_default_mode(repo):
    readme = repo / "README.md"
    readme.unlink()
    readme.mkdir()  # a directory cannot be overwritten with a file

    result = run(repo)

    assert result.returncode == 1
    assert "cannot use README.md" in result.stderr
    assert "Traceback" not in result.stderr


@pytest.mark.parametrize("bad_probs, expected", [
    ([["1-two-sum"]], "JSON object"),                                                                   # top level is a list
    ({"1-two-sum": {"id": 1, "title": "Two Sum", "difficulty": "Easy"}}, "missing 'slug'"),              # entry has no slug
    ({"1-two-sum": {"slug": "two-sum", "id": "1", "title": "Two Sum", "difficulty": "Easy"}}, "'id' must be int"),  # id is a string
])
def test_other_malformed_problems_json_shapes_are_clean_errors(repo, bad_probs, expected):
    (repo / "problems.json").write_text(json.dumps(bad_probs), encoding="utf8")

    result = run(repo, "--check")

    assert result.returncode == 1
    assert expected in result.stderr
    assert "Traceback" not in result.stderr
