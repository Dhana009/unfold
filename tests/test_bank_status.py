"""Tests for hooks/bank_status.py, which tells the plugboard hub link which banks need their index built."""

import json
import os
import pathlib
import shutil
import subprocess
import sys

import pytest

from conftest import READ_SCRIPTS, REPO, SAMPLE_BANK, run_script

STATUS = REPO / "plugin" / "hooks" / "bank_status.py"
BUILD = READ_SCRIPTS / "build_search.py"
INDEX_NAME = json.loads((REPO / "plugin" / "settings.json").read_text(encoding="utf-8"))["search_index_file"]


def make_bank(target: pathlib.Path, build: bool) -> pathlib.Path:
    """Copies the sample bank to target, without any index, and builds a fresh index when asked."""
    shutil.copytree(SAMPLE_BANK, target, ignore=shutil.ignore_patterns(INDEX_NAME, INDEX_NAME + ".tmp"))
    if build:
        assert run_script(BUILD, str(target)).returncode == 0
    return target


def status(cwd: pathlib.Path, home: pathlib.Path) -> list:
    """Runs bank_status.py with a temporary HOME and returns its needs_build list."""
    result = subprocess.run([sys.executable, str(STATUS), str(cwd)], capture_output=True, text=True, check=False,
                            env={**os.environ, "HOME": str(home)})
    assert result.returncode == 0
    return json.loads(result.stdout)["needs_build"]


@pytest.fixture
def home(tmp_path: pathlib.Path) -> pathlib.Path:
    """A temporary HOME, so no test reads the real ~/.claude/."""
    folder = tmp_path / "home"
    folder.mkdir()
    return folder


def configure(folder: pathlib.Path, banks: list) -> None:
    """Writes <folder>/.claude/unfold.json listing the given banks."""
    (folder / ".claude").mkdir(parents=True, exist_ok=True)
    (folder / ".claude" / "unfold.json").write_text(json.dumps({"banks": [str(b) for b in banks]}), encoding="utf-8")


def test_a_bank_without_an_index_is_listed(tmp_path, home):
    # Guards: the hub never warns about a bank whose search cannot work.
    bank = make_bank(tmp_path / "bank", build=False)
    configure(home, [bank])
    assert status(tmp_path, home) == [str(bank.resolve())]


def test_a_bank_with_a_fresh_index_is_not_listed(tmp_path, home):
    # Guards: a warning on every session start for a bank that is fine.
    bank = make_bank(tmp_path / "bank", build=True)
    configure(home, [bank])
    assert status(tmp_path, home) == []


def test_a_bank_changed_since_its_build_is_listed(tmp_path, home):
    # Guards: a stale index going unnoticed after notes are added.
    bank = make_bank(tmp_path / "bank", build=True)
    topic = next(p for p in sorted(bank.iterdir()) if p.is_dir())
    (topic / "new-idea.md").write_text("---\ntype: Concept\ntitle: New\n---\nNew idea.\n", encoding="utf-8")
    configure(tmp_path, [bank])
    assert status(tmp_path, home) == [str(bank.resolve())]


def test_no_configured_bank_lists_nothing(tmp_path, home):
    # Guards: a crash or a false warning for people who have no bank yet.
    assert status(tmp_path, home) == []
