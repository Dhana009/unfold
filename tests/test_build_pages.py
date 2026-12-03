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
    assert "## What to do\n\n<!-- quote paper.md #2,3 words:" in body
    assert "-->\n> Keep each change small. Small changes are reviewed faster.[^paper]" in body
    assert "## Limits\n\n<!-- quote paper.md #4 words:" in body
    assert "-->\n> A limit applies to huge diffs.[^paper]" in body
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


def test_a_rebuild_stops_when_the_source_shifted_and_names_the_new_numbers(bank_copy, tmp_path):
    """Prevents a rebuild silently quoting a different sentence after the source was edited and its numbers moved."""
    path = page(bank_copy, QUOTES)
    lib = library(tmp_path)
    run_script(BUILD, str(bank_copy), "--library", str(lib))
    built = path.read_text(encoding="utf-8")
    (lib / "paper.md").write_text("A new opening line.\n" + SOURCE, encoding="utf-8")
    result = run_script(BUILD, str(bank_copy), "--library", str(lib))
    assert result.returncode == 2
    assert "now sentences 3-4" in result.stdout
    assert path.read_text(encoding="utf-8") == built


def test_a_rebuild_stops_when_the_quoted_text_left_the_source(bank_copy, tmp_path):
    """Prevents a page keeping a quote whose words are gone from its source, or swapping in other words."""
    path = page(bank_copy, QUOTES)
    lib = library(tmp_path)
    run_script(BUILD, str(bank_copy), "--library", str(lib))
    built = path.read_text(encoding="utf-8")
    (lib / "paper.md").write_text(SOURCE.replace("huge diffs", "large changes"), encoding="utf-8")
    result = run_script(BUILD, str(bank_copy), "--library", str(lib))
    assert result.returncode == 2
    assert "no longer in it" in result.stdout
    assert path.read_text(encoding="utf-8") == built


def test_accept_takes_new_text_after_a_deliberate_change(bank_copy, tmp_path):
    """Prevents the guard blocking a person who changed a source or a quote on purpose."""
    path = page(bank_copy, QUOTES)
    lib = library(tmp_path)
    run_script(BUILD, str(bank_copy), "--library", str(lib))
    (lib / "paper.md").write_text(SOURCE.replace("huge diffs", "large changes"), encoding="utf-8")
    result = run_script(BUILD, str(bank_copy), "--library", str(lib), "--accept", "change-over-time/small-changes.md")
    assert result.returncode == 0, result.stdout
    assert "A limit applies to large changes.[^paper]" in path.read_text(encoding="utf-8")


def test_table_rows_are_quoted_as_a_table(bank_copy, tmp_path):
    """Prevents a quoted table row being run together into one unreadable line of pipes."""
    lib = tmp_path / "library"
    lib.mkdir()
    (lib / "paper.md").write_text("Results follow.\n| Round | Found |\n| 1 | 29 |\n| 2 | 23 |\n", encoding="utf-8")
    path = page(bank_copy, [{"source": "paper", "file": "paper.md", "sentences": [1, 2, 4], "section": "evidence"}])
    result = run_script(BUILD, str(bank_copy), "--library", str(lib))
    assert result.returncode == 0, result.stdout
    body = path.read_text(encoding="utf-8")
    assert "> Results follow.\n>\n> | Round | Found |\n> | --- | --- |\n> | 2 | 23 |\n>\n> [^paper]" in body
    again = run_script(BUILD, str(bank_copy), "--library", str(lib))
    assert again.returncode == 0 and json.loads(again.stdout)["pages"] == []


def test_an_added_quote_beside_a_shifted_one_blames_only_the_shifted_one(bank_copy, tmp_path):
    """Prevents the guard blaming a quote added on purpose, or missing a shift, when both happen on one page."""
    path = page(bank_copy, QUOTES)
    lib = library(tmp_path)
    run_script(BUILD, str(bank_copy), "--library", str(lib))
    (lib / "paper.md").write_text("A new opening line.\n" + SOURCE, encoding="utf-8")
    added = [{"source": "paper", "file": "paper.md", "sentences": [1], "section": "what-to-do"}] + QUOTES
    meta_text = path.read_text(encoding="utf-8")
    top, body = meta_text.split("\n---\n", 1)[0], meta_text.split("\n---\n", 1)[1]
    meta = yaml.safe_load(top[4:])
    meta["x-unfold-quotes"] = added
    path.write_text("---\n" + yaml.safe_dump(meta, sort_keys=False) + "---\n" + body, encoding="utf-8")
    result = run_script(BUILD, str(bank_copy), "--library", str(lib))
    assert result.returncode == 2
    errors = json.loads(result.stdout)["errors"]
    assert len(errors) == 1 and "quote 1:" not in errors[0]
    assert "quote 2:" in errors[0] and "now sentences 3-4" in errors[0]
    assert "quote 3:" in errors[0] and "now sentences 5-5" in errors[0]


def test_new_numbers_set_on_purpose_are_built_without_a_stop(bank_copy, tmp_path):
    """Prevents the guard blocking a person who points a quote at other sentences on purpose."""
    path = page(bank_copy, QUOTES)
    lib = library(tmp_path)
    run_script(BUILD, str(bank_copy), "--library", str(lib))
    text = path.read_text(encoding="utf-8").replace("- 2\n  - 3\n", "- 2\n", 1)
    path.write_text(text, encoding="utf-8")
    result = run_script(BUILD, str(bank_copy), "--library", str(lib))
    assert result.returncode == 0, result.stdout
    assert "> Keep each change small.[^paper]" in path.read_text(encoding="utf-8")
