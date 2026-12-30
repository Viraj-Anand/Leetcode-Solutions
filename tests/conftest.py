"""Keep pytest's temp directories out of the repository (and out of git)."""

import shutil
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
_cleanup = None


def _inside_repo(path):
    try:
        Path(path).resolve().relative_to(ROOT)
        return True
    except ValueError:
        return False


def pytest_configure(config):
    """Give every run its own basetemp directory.

    A fixed path shared between runs fails on Windows: a stale or concurrent
    run that still holds files open makes the next run's cleanup and setup
    raise FileExistsError / WinError 145. A fresh directory avoids that, and
    the directory we create is always removed when the run ends.
    """
    global _cleanup
    if config.option.basetemp is None:
        base = Path(tempfile.mkdtemp(prefix="leet-pytest-"))
        config.option.basetemp = base
        _cleanup = base
    else:
        base = Path(config.option.basetemp)
        # A user-supplied basetemp inside the working tree is still removed
        # at the end so `git add -A` can't stage the per-test repo copies.
        if _inside_repo(base):
            _cleanup = base


def pytest_unconfigure(config):
    if _cleanup is not None:
        shutil.rmtree(_cleanup, ignore_errors=True)
