"""Tests for scripts/verify_problems.py: the verified/failed summary line.

The script talks to the LeetCode API and writes problems.json, so these tests
point its ROOT at a temporary directory and replace fetch() with a stub.
"""

import importlib.util
import json
import time
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "verify_problems.py"


@pytest.fixture
def vp(monkeypatch):
    spec = importlib.util.spec_from_file_location("verify_problems", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)  # safe: main() only runs under __main__
    monkeypatch.setattr(time, "sleep", lambda _seconds: None)
    return module


def make_root(tmp_path, folders):
    root = tmp_path / "repo"
    root.mkdir()
    for name in folders:
        (root / name).mkdir()
    return root


def stub_fetch(missing=()):
    """Return a fake LeetCode question, or None for slugs listed in `missing`."""
    calls = []

    def fetch(slug):
        calls.append(slug)
        if slug in missing:
            return None
        return {"questionFrontendId": "1", "title": slug, "difficulty": "Easy"}

    fetch.calls = calls
    return fetch


def test_summary_line_counts_verified_and_failed(vp, monkeypatch, tmp_path, capsys):
    root = make_root(tmp_path, ["1-two-sum", "2-add-two-numbers", "3-made-up-problem"])
    monkeypatch.setattr(vp, "ROOT", root)
    monkeypatch.setattr(vp, "fetch", stub_fetch(missing={"made-up-problem"}))

    assert vp.main() == (2, 1)

    # Progress lines go to stderr, so stdout is exactly the one-line summary.
    assert capsys.readouterr().out == "Verified: 2 Failed: 1\n"
    saved = json.loads((root / "problems.json").read_text())
    assert sorted(saved) == ["1-two-sum", "2-add-two-numbers"]


def test_already_cached_problems_are_not_counted(vp, monkeypatch, tmp_path, capsys):
    root = make_root(tmp_path, ["1-two-sum", "2-add-two-numbers"])
    (root / "problems.json").write_text(json.dumps(
        {"1-two-sum": {"slug": "two-sum", "id": 1, "title": "Two Sum", "difficulty": "Easy"}}))
    fetch = stub_fetch()
    monkeypatch.setattr(vp, "ROOT", root)
    monkeypatch.setattr(vp, "fetch", fetch)

    assert vp.main() == (1, 0)

    assert fetch.calls == ["add-two-numbers"]
    assert capsys.readouterr().out == "Verified: 1 Failed: 0\n"


def test_no_problems_prints_zero_summary(vp, monkeypatch, tmp_path, capsys):
    root = make_root(tmp_path, [])
    monkeypatch.setattr(vp, "ROOT", root)
    monkeypatch.setattr(vp, "fetch", stub_fetch())

    assert vp.main() == (0, 0)

    assert capsys.readouterr().out == "Verified: 0 Failed: 0\n"


def test_failed_lookups_are_reported_on_stderr(vp, monkeypatch, tmp_path, capsys):
    root = make_root(tmp_path, ["3-made-up-problem"])
    monkeypatch.setattr(vp, "ROOT", root)
    monkeypatch.setattr(vp, "fetch", stub_fetch(missing={"made-up-problem"}))

    vp.main()

    captured = capsys.readouterr()
    assert "NOT FOUND: 3-made-up-problem" in captured.err
    assert captured.out == "Verified: 0 Failed: 1\n"
