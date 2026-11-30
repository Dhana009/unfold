"""Shared paths and helpers for the Unfold tests."""

import json
import pathlib
import shutil
import subprocess
import sys

import pytest

REPO = pathlib.Path(__file__).resolve().parent.parent
WRITE_SCRIPTS = REPO / "plugin" / "skills" / "unfold-write" / "scripts"
READ_SCRIPTS = REPO / "plugin" / "skills" / "unfold-read" / "scripts"
SAMPLE_BANK = REPO / "samples" / "bank"


def pytest_configure(config):
    """Registers the slow mark, for tests that read the 1 lakh trial bank."""
    config.addinivalue_line("markers", "slow: reads the 1 lakh trial bank; deselect with -m 'not slow'")


def run_script(script: pathlib.Path, *args: str) -> subprocess.CompletedProcess:
    """Runs one of the plugin's scripts the way an agent does."""
    return subprocess.run(
        [sys.executable, str(script), *args],
        capture_output=True, text=True, check=False)


def validate_json(bank: pathlib.Path) -> dict:
    """Runs validate.py --json on a bank and returns its report."""
    result = run_script(WRITE_SCRIPTS / "validate.py", str(bank), "--json")
    return json.loads(result.stdout)


@pytest.fixture
def bank_copy(tmp_path: pathlib.Path) -> pathlib.Path:
    """A copy of the sample bank that a test may change.

    A search index left in the sample bank is not copied, so every test
    starts from a bank with no index.
    """
    index_name = json.loads((REPO / "plugin" / "settings.json").read_text(encoding="utf-8"))["search_index_file"]
    target = tmp_path / "bank"
    shutil.copytree(SAMPLE_BANK, target, ignore=shutil.ignore_patterns(index_name, index_name + ".tmp"))
    return target
