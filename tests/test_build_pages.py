"""Tests for build_pages.py, which builds v2 page bodies from quotes, and validate.py's U207 and U208."""

import json
import pathlib

import yaml

from conftest import WRITE_SCRIPTS, run_script, validate_json

BUILD = WRITE_SCRIPTS / "build_pages.py"
SOURCE = "Reviews end.\nKeep each change small. Small changes are reviewed faster.\nA limit applies to huge diffs.\n"


def page(bank: pathlib.Path, quotes: list, claim: str = "Small changes get reviewed faster.") -> pathlib.Path:
    """Writes a v2 page into the bank and returns its path."""
    meta = {"type": "Idea", "title": "Small changes", "tags": ["review"],
            "description": "Use when splitting work for review. Keep each change small.",
            "generated": {"by": "claude-code/test-model", "at": "2026-12-03T10:00:00Z"},
            "sources": [{"id": "paper", "resource": "https://example.org/paper", "title": "A paper (2026)"}],
            "x-unfold-claim": claim, "x-unfold-quotes": quotes}
    path = bank / "change-over-time" / "small-changes.md"
    path.write_text("---\n" + yaml.safe_dump(meta, sort_keys=False) + "---\n", encoding="utf-8")
    return path


def library(tmp_path: pathlib.Path) -> pathlib.Path:
    """Writes the library with one source."""
    root = tmp_path / "library"
    root.mkdir()
    (root / "paper.md").write_text(SOURCE, encoding="utf-8")
    return root


QUOTES = [{"source": "paper", "file": "paper.md", "sentences": [2, 3], "section": "what-to-do"},
          {"source": "paper", "file": "paper.md", "sentences": "4-4", "section": "limits"}]


def test_quotes_are_copied_word_for_word_into_fixed_sections(bank_copy, tmp_path):
    """Prevents a page saying more or less than its source: the body holds the source's exact sentences."""
    path = page(bank_copy, QUOTES)
    result = run_script(BUILD, str(bank_copy), "--library", str(library(tmp_path)))
    assert result.returncode == 0, result.stdout + result.stderr
    body = path.read_text(encoding="utf-8").split("---\n", 2)[2]
    assert "**Claim:** Small changes get reviewed faster." in body
    assert "## What to do\n\n> Keep each change small. Small changes are reviewed faster.[^paper]" in body
    assert "## Limits\n\n> A limit applies to huge diffs.[^paper]" in body
    assert body.index("## What to do") < body.index("## Limits")
    assert "[^paper]: A paper (2026), https://example.org/paper" in body


def test_the_top_block_is_kept_byte_for_byte_and_a_second_run_changes_nothing(bank_copy, tmp_path):
    """Prevents the build rewriting the card (claim, questions) the model and owner agreed."""
    path = page(bank_copy, QUOTES)
    top = path.read_text(encoding="utf-8")
    lib = library(tmp_path)
    run_script(BUILD, str(bank_copy), "--library", str(lib))
    first = path.read_text(encoding="utf-8")
    assert first.startswith(top)
    again = run_script(BUILD, str(bank_copy), "--library", str(lib))
    assert json.loads(again.stdout)["pages"] == []
    assert path.read_text(encoding="utf-8") == first


def test_a_sentence_the_source_lacks_stops_the_build(bank_copy, tmp_path):
    """Prevents a page quoting text that does not exist in its source."""
    page(bank_copy, [{"source": "paper", "file": "paper.md", "sentences": [99], "section": "evidence"}])
    result = run_script(BUILD, str(bank_copy), "--library", str(library(tmp_path)))
    assert result.returncode == 2
    assert "no sentence 99" in result.stdout


def test_check_mode_lists_pages_to_rebuild_and_writes_nothing(bank_copy, tmp_path):
    """Prevents a stale page body going unnoticed, and a check that changes files."""
    path = page(bank_copy, QUOTES)
    before = path.read_text(encoding="utf-8")
    result = run_script(BUILD, str(bank_copy), "--library", str(library(tmp_path)), "--check")
    assert result.returncode == 1
    assert path.read_text(encoding="utf-8") == before


def test_a_built_page_validates_and_a_hand_edit_is_caught(bank_copy, tmp_path):
    """Prevents someone retyping a built body by hand (U208), and a built page failing the validator."""
    path = page(bank_copy, QUOTES)
    run_script(BUILD, str(bank_copy), "--library", str(library(tmp_path)))
    report = validate_json(bank_copy)
    codes = [f["code"] for f in report["findings"] if "small-changes" in f["path"]]
    assert "U207" not in codes and "U208" not in codes
    path.write_text(path.read_text(encoding="utf-8").replace("huge diffs", "all diffs"), encoding="utf-8")
    codes = [f["code"] for f in validate_json(bank_copy)["findings"] if "small-changes" in f["path"]]
    assert "U208" in codes


def test_a_malformed_quote_is_reported(bank_copy):
    """Prevents a quote with no known source or section reaching the build unnoticed (U207)."""
    page(bank_copy, [{"source": "nobody", "file": "paper.md", "sentences": "x", "section": "story"}])
    codes = [f["code"] for f in validate_json(bank_copy)["findings"] if "small-changes" in f["path"]]
    assert codes.count("U207") == 3


def test_old_pages_without_quotes_are_not_checked(bank_copy):
    """Prevents the 51 existing pages failing the new v2 checks (decision 10 of design-v2)."""
    codes = [f["code"] for f in validate_json(bank_copy)["findings"]]
    assert "U207" not in codes and "U208" not in codes


def test_leading_markdown_marks_are_stripped_but_words_kept(bank_copy, tmp_path):
    """Prevents pages full of nested '> >' and stray bullets from Markdown sources, without changing a word."""
    root = tmp_path / "library"
    root.mkdir()
    (root / "notes.md").write_text('> - **Cap the loop.** Stop at round 3.\n8. Ask the person to step back.\n', encoding="utf-8")
    path = page(bank_copy, [{"source": "paper", "file": "notes.md", "sentences": "1-2", "section": "what-to-do"}])
    assert run_script(BUILD, str(bank_copy), "--library", str(root)).returncode == 0
    body = path.read_text(encoding="utf-8").split("---\n", 2)[2]
    assert "> **Cap the loop.** Stop at round 3. Ask the person to step back.[^paper]" in body


def test_a_library_link_for_a_private_source_is_accepted(bank_copy):
    """Prevents a warning on every page that quotes the owner's own research, which has no public link."""
    path = page(bank_copy, QUOTES)
    path.write_text(path.read_text(encoding="utf-8").replace("https://example.org/paper", "library:notes/report.md"),
                    encoding="utf-8")
    codes = [f["code"] for f in validate_json(bank_copy)["findings"] if "small-changes" in f["path"]]
    assert "W116" not in codes and "W106" not in codes

