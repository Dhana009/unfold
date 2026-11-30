"""Tests for build_index.py, the code that writes a bank's maps."""

import pathlib

from conftest import WRITE_SCRIPTS, run_script, validate_json

BUILD = WRITE_SCRIPTS / "build_index.py"


def index_files(bank: pathlib.Path) -> dict[str, str]:
    return {p.relative_to(bank).as_posix(): p.read_text(encoding="utf-8")
            for p in sorted(bank.rglob("index.md"))}


def test_running_twice_gives_the_same_files(bank_copy):
    """Prevents a map that changes on every run, so a diff never shows the real change."""
    for path in bank_copy.rglob("index.md"):
        if path.parent != bank_copy:
            path.unlink()
    assert run_script(BUILD, str(bank_copy)).returncode == 0
    first = index_files(bank_copy)
    assert run_script(BUILD, str(bank_copy)).returncode == 0
    assert index_files(bank_copy) == first
    assert "0 index files changed." in run_script(BUILD, str(bank_copy)).stdout


def test_keeps_the_root_frontmatter_exactly(bank_copy):
    """Prevents the builder from rewriting the root frontmatter that agents use to choose a bank."""
    root = bank_copy / "index.md"
    block = ('---\nokf_version: "0.3"\ntitle: Test bank\n'
             "description: Use when testing.   Two  spaces stay.\nlicense: CC-BY-4.0\n"
             "x-owner: kept\n---\n")
    root.write_text(block + "\nold body that must go\n", encoding="utf-8")
    assert run_script(BUILD, str(bank_copy)).returncode == 0
    text = root.read_text(encoding="utf-8")
    assert text.startswith(block)
    assert "old body that must go" not in text
    assert "# Test bank" in text


def test_lists_a_new_idea_with_its_description(bank_copy):
    """Prevents an idea that exists on disk but is missing from the map, so no agent finds it."""
    new = bank_copy / "change-over-time" / "boiled-frog.md"
    new.write_text(
        "---\ntype: Idea\ntitle: Boiled frog\n"
        "description: Use when watching slow numbers. Slow problems give no single warning.\n"
        "sources:\n  - id: n\n    resource: https://example.com/n\n---\n\nText.[^n]\n",
        encoding="utf-8")
    assert run_script(BUILD, str(bank_copy)).returncode == 0
    index = (bank_copy / "change-over-time" / "index.md").read_text(encoding="utf-8")
    assert ("* [Boiled frog](boiled-frog.md) - Use when watching slow numbers. "
            "Slow problems give no single warning.") in index


def test_topic_purpose_comes_from_topics_yaml(bank_copy):
    """Prevents a topic folder whose purpose line drifts from the one agreed in topics.yaml."""
    (bank_copy / "topics.yaml").write_text(
        "change-over-time: A new purpose.\nrules-and-checks: R.\nwriting-it-down: W.\n",
        encoding="utf-8")
    assert run_script(BUILD, str(bank_copy)).returncode == 0
    root = (bank_copy / "index.md").read_text(encoding="utf-8")
    folder = (bank_copy / "change-over-time" / "index.md").read_text(encoding="utf-8")
    assert "* [Change over time](change-over-time/index.md) - A new purpose." in root
    assert "\nA new purpose.\n" in folder


def test_output_passes_validate_strict(bank_copy):
    """Prevents maps that the bank's own checker rejects."""
    assert run_script(BUILD, str(bank_copy)).returncode == 0
    report = validate_json(bank_copy)
    assert report["errors"] == 0 and report["warnings"] == 0, report["findings"]


def test_refuses_a_root_without_frontmatter(bank_copy):
    """Prevents a bank root that loses okf_version, title and description without anyone noticing."""
    (bank_copy / "index.md").write_text("# No frontmatter\n", encoding="utf-8")
    result = run_script(BUILD, str(bank_copy))
    assert result.returncode == 2
    assert "needs frontmatter" in result.stderr


def test_root_map_lists_topics_only(bank_copy):
    """Prevents ideas on the always-visible root map, which would grow with every idea added."""
    stray = bank_copy / "stray.md"
    stray.write_text((bank_copy / "writing-it-down" / "docs-rot.md").read_text(encoding="utf-8"),
                     encoding="utf-8")
    result = run_script(BUILD, str(bank_copy))
    assert result.returncode == 0
    assert "stray.md" in result.stderr
    root = (bank_copy / "index.md").read_text(encoding="utf-8")
    assert "stray.md" not in root
    assert root.count("\n## ") == 1 and "\n## Topics\n" in root
