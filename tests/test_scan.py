"""Tests for scan.py, the lister an agent uses to find ideas without opening them."""

import json

from conftest import READ_SCRIPTS, SAMPLE_BANK, run_script

SCAN = READ_SCRIPTS / "scan.py"
SAMPLE_IDEAS = [
    "change-over-time/boiled-frog",
    "change-over-time/hyrums-law",
    "rules-and-checks/automatic-checks",
    "writing-it-down/docs-rot",
]
# The cleaned study-notes excerpts the ideas cite (type Reference, decision 0019).
SAMPLE_REFERENCES = [
    "references/study-notes/doc-templates",
    "references/study-notes/goal-signal-metric",
    "references/study-notes/google-book-ch01",
    "references/study-notes/google-book-ch08",
    "references/study-notes/google-book-ch10",
    "references/study-notes/one-job-guard-build-notes",
]


def scan_json(*args):
    result = run_script(SCAN, str(SAMPLE_BANK), "--json", *args)
    assert result.returncode == 0, result.stderr
    return json.loads(result.stdout)


def test_lists_every_sample_idea_with_its_use_when_line():
    """Prevents an idea that exists in the bank but never shows up when an agent lists it."""
    report = scan_json()
    assert [c["id"] for c in report["concepts"]] == sorted(SAMPLE_IDEAS + SAMPLE_REFERENCES)
    assert all(c["description"].startswith("Use when") for c in report["concepts"])
    assert report["not_concepts"] == []


def test_grep_finds_an_idea_by_a_word_in_its_body():
    """Prevents a word search that misses the one idea the agent needs."""
    report = scan_json("--grep", "carry bag")
    # The idea, and the study-notes excerpt that holds its everyday example.
    assert [c["id"] for c in report["concepts"]] == ["change-over-time/hyrums-law", "references/study-notes/google-book-ch01"]


def test_sample_ideas_are_unverified_until_dj_confirms():
    """Prevents an agent-written idea from being shown as human-reviewed before the owner reads it."""
    assert {c["trust"] for c in scan_json()["concepts"]} == {"unverified"}


def test_output_has_no_database_field():
    """Prevents the cut database field from coming back in what agents read."""
    assert all("runtime" not in c for c in scan_json()["concepts"])
