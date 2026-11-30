"""Tests for build_search.py and search.py, the word search an agent uses to find an idea."""

import json
import os
import pathlib
import re
import shutil
import sqlite3
import time

import pytest

from conftest import READ_SCRIPTS, REPO, SAMPLE_BANK, run_script

BUILD = READ_SCRIPTS / "build_search.py"
SEARCH = READ_SCRIPTS / "search.py"
SETTINGS = json.loads((REPO / "plugin" / "settings.json").read_text(encoding="utf-8"))
INDEX_NAME = SETTINGS["search_index_file"]


@pytest.fixture
def built_bank(bank_copy: pathlib.Path) -> pathlib.Path:
    """A copy of the sample bank with a fresh search index."""
    result = run_script(BUILD, str(bank_copy))
    assert result.returncode == 0, result.stderr
    return bank_copy


def search(bank: pathlib.Path, words: str, *flags: str):
    """Runs search.py and returns (exit code, the paths it printed, stderr)."""
    result = run_script(SEARCH, str(bank), words, *flags)
    paths = [line.split(" | ")[0] for line in result.stdout.splitlines() if line]
    return result.returncode, paths, result.stderr


@pytest.mark.parametrize("words, expected", [
    ("users rely on output we never promised", "change-over-time/hyrums-law.md"),
    ("reword the error message a guard prints", "change-over-time/hyrums-law.md"),
    ("README steps no longer work", "writing-it-down/docs-rot.md"),
    ("difference between formatter and linter", "rules-and-checks/automatic-checks.md"),
    ("which tool catches type errors", "rules-and-checks/automatic-checks.md"),
    ("documentation going stale", "writing-it-down/docs-rot.md"),
])
def test_the_right_sample_idea_ranks_first(built_bank, words, expected):
    """Prevents a search whose first line is not the idea the agent needs, so it opens the wrong file."""
    code, paths, _ = search(built_bank, words)
    assert code == 0
    assert paths[0] == expected


def test_index_lives_in_a_dot_file_at_the_bank_root(built_bank):
    """Prevents the index from being read as part of the bank by OKF readers, which skip dot paths."""
    assert INDEX_NAME.startswith(".")
    assert (built_bank / INDEX_NAME).is_file()


def test_lines_show_path_title_and_description(built_bank):
    """Prevents output an agent cannot act on: each line must name the file to open and say when it applies."""
    result = run_script(SEARCH, str(built_bank), "Hyrum")
    lines = result.stdout.splitlines()
    assert ("change-over-time/hyrums-law.md | Hyrum's Law | Use when changing anything users or agents can see, "
            "such as a message, an output or a format. People rely on all visible behaviour, so keep it fixed or "
            "keep it hidden.") in lines
    # Every line keeps the same three parts.
    assert all(len(line.split(" | ")) == 3 and line.split(" | ")[2].startswith("Use when") for line in lines)


@pytest.mark.parametrize("words", [
    'what\'s def f(x=[]) and why is it "dangerous"?',
    '"',
    "'",
    "NEAR(a b) AND OR NOT",
    "tool* ^start col:value -minus +plus",
    "(((",
    "!!! ??? ...",
    "",
])
def test_punctuation_and_quotes_never_crash(built_bank, words):
    """Prevents a crash, or an FTS5 syntax error, when an agent's words carry quotes or operators."""
    code, _, stderr = search(built_bank, words)
    assert code == 0, stderr
    assert "Traceback" not in stderr


def test_no_match_prints_nothing_and_exits_zero(built_bank):
    """Prevents a failed search from looking like an error, or printing a wrong idea as if it matched."""
    result = run_script(SEARCH, str(built_bank), "zzqx nonexistentword")
    assert result.returncode == 0
    assert result.stdout == ""


def test_results_stop_at_search_top_n(tmp_path):
    """Prevents a broad search from flooding the agent's context with every idea in a large bank."""
    bank = tmp_path / "bank"
    shutil.copytree(SAMPLE_BANK, bank)
    extra = SETTINGS["search_top_n"] + 5
    for number in range(extra):
        (bank / "change-over-time" / f"extra-{number:02d}.md").write_text(
            f"---\ntype: Idea\ntitle: Extra {number}\n"
            "description: Use when testing the cap on search results.\n---\n\nBody.\n",
            encoding="utf-8")
    assert run_script(BUILD, str(bank)).returncode == 0
    _, paths, _ = search(bank, "testing cap results")
    assert len(paths) == SETTINGS["search_top_n"]


def test_title_and_questions_weigh_more_than_description_and_tags():
    """Prevents a word in a long description from outranking the idea that is titled or asked about it."""
    weights = SETTINGS["search_weights"]
    assert min(weights["title"], weights["questions"]) > max(weights["description"], weights["tags"])


@pytest.mark.parametrize("flags", [(), ("--full-check",)])
def test_no_warning_right_after_a_build_or_a_rebuild(built_bank, flags):
    """Prevents a false stale warning that teaches agents to ignore the real one.

    Writing the index file changes the bank root's time, so a rebuild over an
    old index must still leave no warning.
    """
    assert search(built_bank, "docs", *flags)[2] == ""
    time.sleep(0.01)
    assert run_script(BUILD, str(built_bank)).returncode == 0
    assert search(built_bank, "docs", *flags)[2] == ""


def touch_later(path: pathlib.Path) -> None:
    """Moves a file's modification time forward, as an edit does."""
    stat = path.stat()
    os.utime(path, ns=(stat.st_atime_ns, stat.st_mtime_ns + 2_000_000_000))


def change_bank(bank: pathlib.Path, change: str) -> None:
    """Changes a built bank the way a writer or a person does."""
    folder = bank / "writing-it-down"
    if change == "edit":
        touch_later(folder / "docs-rot.md")
    elif change == "add":
        shutil.copy(folder / "docs-rot.md", folder / "new.md")
    elif change == "remove":
        (folder / "docs-rot.md").unlink()
    elif change == "new topic":
        (bank / "new-topic").mkdir()
        (bank / "new-topic" / "idea.md").write_text("---\ntype: Idea\ntitle: New\n---\n", encoding="utf-8")
    elif change == "log entry":
        with (bank / "log.md").open("a", encoding="utf-8") as log:
            log.write("\n## 2026-12-01\n\n- Changed an idea.\n")


@pytest.mark.parametrize("change", ["add", "remove", "new topic", "log entry"])
def test_every_search_warns_when_an_idea_was_added_or_removed_or_logged(built_bank, change):
    """Prevents an agent from trusting results from an index that misses or still lists an idea.

    The cheap check (decision 0017) reads only the folders and log.md, so
    these are the changes it must still see.
    """
    change_bank(built_bank, change)
    code, _, stderr = search(built_bank, "docs")
    assert code == 0
    assert "changed since the index was built" in stderr


@pytest.mark.parametrize("change", ["edit", "add", "remove", "log entry"])
def test_full_check_warns_when_an_idea_was_edited_in_place(built_bank, change):
    """Prevents a hand edit with no log entry from going unnoticed even when the reader asks for the full check."""
    change_bank(built_bank, change)
    code, _, stderr = search(built_bank, "docs", "--full-check")
    assert code == 0
    assert "changed since the index was built" in stderr


def test_an_index_from_before_the_watch_table_counts_as_stale(built_bank):
    """Prevents an index built by the old builder from passing the cheap check silently, or crashing it."""
    connection = sqlite3.connect(built_bank / INDEX_NAME)
    connection.execute("DROP TABLE watch")
    connection.commit()
    connection.close()
    code, paths, stderr = search(built_bank, "docs")
    assert code == 0
    assert paths
    assert "changed since the index was built" in stderr


LAKH_BANK = REPO / "trials" / "banks" / "100k"


@pytest.mark.slow
@pytest.mark.skipif(not (LAKH_BANK / INDEX_NAME).is_file(), reason="the 1 lakh trial bank has no search index")
def test_every_search_stays_under_one_second_at_one_lakh():
    """Prevents the per-file change check from creeping back into every search, which took 5-8 s at 1 lakh
    and would time out the prompt hook (decision 0017)."""
    for words in ("users rely on output we never promised", "README steps no longer work",
                  "difference between formatter and linter"):
        start = time.monotonic()
        result = run_script(SEARCH, str(LAKH_BANK), words)
        elapsed = time.monotonic() - start
        assert result.returncode == 0, result.stderr
        assert elapsed < 1.0, (words, elapsed)


def test_missing_index_is_a_clear_setup_error(bank_copy):
    """Prevents a silent empty result when nobody has built the index yet."""
    code, paths, stderr = search(bank_copy, "docs")
    assert code == 2
    assert paths == []
    assert "build_search.py" in stderr


def test_rebuilding_gives_the_same_results_and_rows(built_bank):
    """Prevents results that shift between builds of the same bank, so a test or a reader cannot rely on them."""
    queries = ["change output users", "code rules docs change users", "a"]
    first = [run_script(SEARCH, str(built_bank), q).stdout for q in queries]
    rows_first = sqlite3.connect(built_bank / INDEX_NAME).execute("SELECT * FROM ideas").fetchall()
    assert run_script(BUILD, str(built_bank)).returncode == 0
    second = [run_script(SEARCH, str(built_bank), q).stdout for q in queries]
    rows_second = sqlite3.connect(built_bank / INDEX_NAME).execute("SELECT * FROM ideas").fetchall()
    assert first == second
    assert rows_first == rows_second


def test_index_and_log_files_are_not_ideas(built_bank):
    """Prevents a map file from showing up as an idea the agent should open."""
    _, paths, _ = search(built_bank, "change over time writing rules checks sample bank")
    assert all(not p.endswith(("index.md", "log.md")) for p in paths)
    assert len(paths) == 4  # the 4 sample ideas are indexed and all match; sources are not indexed (decision 0022)


def test_sources_are_left_out_of_the_index(built_bank):
    """Prevents a saved source excerpt from outranking the idea that cites it, so the agent opens the source
    instead of the idea that says what to do (decision 0022)."""
    skipped = set(SETTINGS["search_skipped_types"])
    assert "Reference" in skipped
    sources = [p.relative_to(built_bank).as_posix() for p in built_bank.rglob("*.md")
               if re.search(r"^type: Reference\s*$", p.read_text(encoding="utf-8"), re.M)]
    assert sources  # the sample bank keeps its sources, reached through footnotes
    indexed = {row[0] for row in sqlite3.connect(built_bank / INDEX_NAME).execute("SELECT path FROM ideas")}
    assert not indexed & set(sources)
    for words in ("What is Hyrum's Law?", "boiled frog", "study notes", "lines of code"):
        _, paths, _ = search(built_bank, words)
        assert not set(paths) & set(sources), (words, paths)
    assert search(built_bank, "What is Hyrum's Law?")[1][0] == "change-over-time/hyrums-law.md"


def test_scripts_use_no_model_or_network():
    """Prevents a model or a network call from slipping into search, which D10 rules out."""
    for script in (BUILD, SEARCH):
        text = script.read_text(encoding="utf-8").casefold()
        for word in ("ollama", "embedding", "openai", "anthropic", "urllib.request", "http.client", "socket"):
            assert word not in text, (script.name, word)
