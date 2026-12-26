"""Keep pytest's temp directories out of the repository (and out of git)."""

import shutil
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASETEMP_NAME = "leet-r9-pytest"
_cleanup = None


def _inside_repo(path):
    try:
        Path(path).resolve().relative_to(ROOT)
        return True
    except ValueError:
        return False


def pytest_configure(config):
    global _cleanup
    if config.option.basetemp is None:
        config.option.basetemp = Path(tempfile.gettempdir()) / BASETEMP_NAME
    base = Path(config.option.basetemp)
    # If TMP/TEMP point into the working tree, delete the per-test repo
    # copies when the run ends so `git add -A` can't stage them.
    if _inside_repo(base):
        _cleanup = base


def pytest_unconfigure(config):
    if _cleanup is not None:
        shutil.rmtree(_cleanup, ignore_errors=True)
