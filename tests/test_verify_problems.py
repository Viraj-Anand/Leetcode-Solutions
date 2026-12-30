"""Tests for scripts/verify_problems.py: the verified/failed summary line.

The script talks to the LeetCode API and writes problems.json, so these tests
point its ROOT at a temporary directory and replace fetch() with a stub.
"""

import http.client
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


def test_stray_file_named_like_a_problem_is_not_fetched(vp, monkeypatch, tmp_path, capsys):
    root = make_root(tmp_path, ["1-two-sum"])
    (root / "3-notes.txt").write_text("just a note")  # a file, not a problem folder
    fetch = stub_fetch()
    monkeypatch.setattr(vp, "ROOT", root)
    monkeypatch.setattr(vp, "fetch", fetch)

    assert vp.main() == (1, 0)

    assert fetch.calls == ["two-sum"]
    assert capsys.readouterr().out == "Verified: 1 Failed: 0\n"
    saved = json.loads((root / "problems.json").read_text())
    assert sorted(saved) == ["1-two-sum"]


def test_failed_lookups_are_reported_on_stderr(vp, monkeypatch, tmp_path, capsys):
    root = make_root(tmp_path, ["3-made-up-problem"])
    monkeypatch.setattr(vp, "ROOT", root)
    monkeypatch.setattr(vp, "fetch", stub_fetch(missing={"made-up-problem"}))

    vp.main()

    captured = capsys.readouterr()
    assert "NOT FOUND: 3-made-up-problem" in captured.err
    assert captured.out == "Verified: 0 Failed: 1\n"


def test_one_failed_request_does_not_lose_the_other_results(vp, monkeypatch, tmp_path, capsys):
    root = make_root(tmp_path, ["1-two-sum", "2-add-two-numbers", "3-timeout-problem"])
    monkeypatch.setattr(vp, "ROOT", root)
    stub = stub_fetch()

    def flaky_fetch(slug):
        if slug == "timeout-problem":
            raise TimeoutError("timed out")
        return stub(slug)

    monkeypatch.setattr(vp, "fetch", flaky_fetch)

    assert vp.main() == (2, 1)

    assert "3-timeout-problem" in capsys.readouterr().err
    saved = json.loads((root / "problems.json").read_text())
    assert sorted(saved) == ["1-two-sum", "2-add-two-numbers"]


def test_bad_response_for_one_slug_keeps_the_other_result(vp, monkeypatch, tmp_path, capsys):
    root = make_root(tmp_path, ["1-two-sum", "2-add-two-numbers"])
    monkeypatch.setattr(vp, "ROOT", root)
    stub = stub_fetch()

    def odd_fetch(slug):
        if slug == "two-sum":
            return {"questionFrontendId": None, "title": "x", "difficulty": "Easy"}
        return stub(slug)

    monkeypatch.setattr(vp, "fetch", odd_fetch)

    assert vp.main() == (1, 1)

    assert "1-two-sum" in capsys.readouterr().err
    saved = json.loads((root / "problems.json").read_text())
    assert sorted(saved) == ["2-add-two-numbers"]


@pytest.mark.parametrize("bad", [
    {"title": None, "difficulty": "Easy"},
    {"title": "Two Sum", "difficulty": "Expert"},
    {"title": "Two Sum", "difficulty": None},
])
def test_response_build_readme_would_reject_is_not_cached(vp, monkeypatch, tmp_path, capsys, bad):
    # build_readme.py rejects these entries, so caching them would break the next build.
    root = make_root(tmp_path, ["1-two-sum", "2-add-two-numbers"])
    monkeypatch.setattr(vp, "ROOT", root)
    stub = stub_fetch()

    def odd_fetch(slug):
        if slug == "two-sum":
            return {"questionFrontendId": "1", **bad}
        return stub(slug)

    monkeypatch.setattr(vp, "fetch", odd_fetch)

    assert vp.main() == (1, 1)

    assert "LOOKUP FAILED: 1-two-sum" in capsys.readouterr().err
    saved = json.loads((root / "problems.json").read_text(encoding="utf8"))
    assert sorted(saved) == ["2-add-two-numbers"]


@pytest.mark.parametrize("empty_title", ["", "   "])
def test_empty_title_is_not_cached(vp, monkeypatch, tmp_path, capsys, empty_title):
    # An empty title would render as an empty link text in README.md, so treat it as a failed lookup.
    root = make_root(tmp_path, ["1-two-sum", "2-add-two-numbers"])
    monkeypatch.setattr(vp, "ROOT", root)
    stub = stub_fetch()

    def blank_title_fetch(slug):
        if slug == "two-sum":
            return {"questionFrontendId": "1", "title": empty_title, "difficulty": "Easy"}
        return stub(slug)

    monkeypatch.setattr(vp, "fetch", blank_title_fetch)

    assert vp.main() == (1, 1)

    assert "LOOKUP FAILED: 1-two-sum" in capsys.readouterr().err
    saved = json.loads((root / "problems.json").read_text(encoding="utf8"))
    assert sorted(saved) == ["2-add-two-numbers"]


def test_cache_with_non_ascii_titles_survives_a_rewrite(vp, monkeypatch, tmp_path, capsys):
    # Windows defaults to cp1252 for read_text/write_text; the cache must be read and written as UTF-8.
    root = make_root(tmp_path, ["1-two-sum"])
    (root / "problems.json").write_bytes(json.dumps(
        {"1-two-sum": {"slug": "two-sum", "id": 1, "title": "Café 中文", "difficulty": "Easy"}},
        ensure_ascii=False).encode("utf8"))
    monkeypatch.setattr(vp, "ROOT", root)
    monkeypatch.setattr(vp, "fetch", stub_fetch())

    assert vp.main() == (0, 0)

    saved = json.loads((root / "problems.json").read_text(encoding="utf8"))
    assert saved["1-two-sum"]["title"] == "Café 中文"


def test_cache_with_utf8_bom_is_read_and_kept(vp, monkeypatch, tmp_path, capsys):
    # Windows PowerShell 5.1 and Notepad save UTF-8 with a BOM; build_readme.py accepts it, so this must too.
    root = make_root(tmp_path, ["1-two-sum", "2-add-two-numbers"])
    cached = {"1-two-sum": {"slug": "two-sum", "id": 1, "title": "Two Sum", "difficulty": "Easy"}}
    (root / "problems.json").write_bytes(b"\xef\xbb\xbf" + json.dumps(cached).encode("utf8"))
    fetch = stub_fetch()
    monkeypatch.setattr(vp, "ROOT", root)
    monkeypatch.setattr(vp, "fetch", fetch)

    assert vp.main() == (1, 0)

    assert fetch.calls == ["add-two-numbers"]
    saved = json.loads((root / "problems.json").read_text(encoding="utf8"))
    assert saved["1-two-sum"] == cached["1-two-sum"]
    assert "2-add-two-numbers" in saved


def test_malformed_cache_is_a_clean_error_and_is_not_overwritten(vp, monkeypatch, tmp_path, capsys):
    root = make_root(tmp_path, ["1-two-sum"])
    cache = root / "problems.json"
    cache.write_text("{not json", encoding="utf8")
    fetch = stub_fetch()
    monkeypatch.setattr(vp, "ROOT", root)
    monkeypatch.setattr(vp, "fetch", fetch)

    with pytest.raises(SystemExit) as exc:
        vp.main()

    assert exc.value.code == 1
    assert "problems.json" in capsys.readouterr().err
    assert fetch.calls == []
    assert cache.read_text(encoding="utf8") == "{not json"


def test_unreadable_cache_is_a_clean_error(vp, monkeypatch, tmp_path, capsys):
    root = make_root(tmp_path, ["1-two-sum"])
    (root / "problems.json").mkdir()  # exists() is True, read_text raises OSError
    fetch = stub_fetch()
    monkeypatch.setattr(vp, "ROOT", root)
    monkeypatch.setattr(vp, "fetch", fetch)

    with pytest.raises(SystemExit) as exc:
        vp.main()

    assert exc.value.code == 1
    assert "problems.json" in capsys.readouterr().err
    assert fetch.calls == []
    assert (root / "problems.json").is_dir()


def test_unwritable_cache_after_lookups_is_a_clean_error(vp, monkeypatch, tmp_path, capsys):
    # chmod does not block writes when running as root, so fail the write itself.
    root = make_root(tmp_path, ["1-two-sum"])
    monkeypatch.setattr(vp, "ROOT", root)
    monkeypatch.setattr(vp, "fetch", stub_fetch())
    real_write_text = Path.write_text

    def refuse_cache_write(self, *args, **kwargs):
        if self.name == "problems.json":
            raise PermissionError(13, "read-only", str(self))
        return real_write_text(self, *args, **kwargs)

    monkeypatch.setattr(Path, "write_text", refuse_cache_write)

    with pytest.raises(SystemExit) as exc:
        vp.main()

    assert exc.value.code == 1
    captured = capsys.readouterr()
    assert "problems.json could not be written" in captured.err
    assert "1-two-sum ->" in captured.err  # the lookup was done before the write failed
    assert "Traceback" not in captured.err
    assert "Verified:" not in captured.out


def test_cli_exits_nonzero_when_any_lookup_failed(vp, monkeypatch, tmp_path, capsys):
    # A partial run must not look like success to a shell script or CI step.
    root = make_root(tmp_path, ["1-two-sum", "3-made-up-problem"])
    monkeypatch.setattr(vp, "ROOT", root)
    monkeypatch.setattr(vp, "fetch", stub_fetch(missing={"made-up-problem"}))

    assert vp.cli() == 1
    assert capsys.readouterr().out == "Verified: 1 Failed: 1\n"


def test_cli_exits_zero_when_every_lookup_succeeded(vp, monkeypatch, tmp_path, capsys):
    root = make_root(tmp_path, ["1-two-sum"])
    monkeypatch.setattr(vp, "ROOT", root)
    monkeypatch.setattr(vp, "fetch", stub_fetch())

    assert vp.cli() == 0
    assert capsys.readouterr().out == "Verified: 1 Failed: 0\n"


def test_dropped_connection_for_one_slug_does_not_abort_the_run(vp, monkeypatch, tmp_path, capsys):
    root = make_root(tmp_path, ["1-two-sum", "2-add-two-numbers", "3-dropped-problem"])
    monkeypatch.setattr(vp, "ROOT", root)
    stub = stub_fetch()

    def dropping_fetch(slug):
        if slug == "two-sum":
            raise http.client.IncompleteRead(b"")
        return stub(slug)

    monkeypatch.setattr(vp, "fetch", dropping_fetch)

    assert vp.main() == (2, 1)

    captured = capsys.readouterr()
    assert "LOOKUP FAILED: 1-two-sum" in captured.err
    assert captured.out == "Verified: 2 Failed: 1\n"
    saved = json.loads((root / "problems.json").read_text(encoding="utf8"))
    assert sorted(saved) == ["2-add-two-numbers", "3-dropped-problem"]
