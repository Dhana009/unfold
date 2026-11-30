"""Tests for roundtrip.py, the check that each idea's questions find that idea again."""

import json
import pathlib

from conftest import READ_SCRIPTS, REPO, SAMPLE_BANK, WRITE_SCRIPTS, run_script

ROUNDTRIP = WRITE_SCRIPTS / "roundtrip.py"
BUILD = READ_SCRIPTS / "build_search.py"
SETTINGS = json.loads((REPO / "plugin" / "settings.json").read_text(encoding="utf-8"))
HYRUM = pathlib.Path("change-over-time") / "hyrums-law.md"
OFF_TOPIC = "How do we keep a README from going stale and out of date?"
NO_MATCH = "zzqx qqvv wwkk?"


def plant(bank: pathlib.Path, *questions: str) -> pathlib.Path:
    """Adds questions at the top of Hyrum's Law's x-unfold-questions and returns its path."""
    path = bank / HYRUM
    text = path.read_text(encoding="utf-8")
    lines = "".join(f'  - "{question}"\n' for question in questions)
    path.write_text(text.replace("x-unfold-questions:\n", "x-unfold-questions:\n" + lines, 1), encoding="utf-8")
    return path


def snapshot(bank: pathlib.Path) -> dict[str, bytes]:
    """Returns every file of the bank with its bytes."""
    return {p.relative_to(bank).as_posix(): p.read_bytes() for p in sorted(bank.rglob("*")) if p.is_file()}


def test_top_k_setting_is_ten():
    """Prevents a silent change of how strict the round trip is."""
    assert SETTINGS["roundtrip_top_k"] == 10


def test_sample_bank_passes(bank_copy):
    """Prevents a check that fails good questions, which would push writers to drop them."""
    result = run_script(ROUNDTRIP, str(bank_copy))
    assert result.returncode == 0, result.stdout + result.stderr


def test_flags_a_question_that_finds_another_idea(bank_copy):
    """Prevents keeping a question that leads search to a different idea's file."""
    plant(bank_copy, OFF_TOPIC)
    result = run_script(ROUNDTRIP, str(bank_copy), "--top-k", "1")
    assert result.returncode == 1
    line = next(line for line in result.stdout.splitlines() if OFF_TOPIC in line)
    assert line.startswith(HYRUM.as_posix() + " | ranked ")


def test_flags_a_question_that_finds_nothing(bank_copy):
    """Prevents keeping a question whose words match no idea at all."""
    plant(bank_copy, NO_MATCH)
    result = run_script(ROUNDTRIP, str(bank_copy))
    assert result.returncode == 1
    assert f"{HYRUM.as_posix()} | not found | {NO_MATCH}" in result.stdout.splitlines()


def test_top_k_option_overrides_the_setting(bank_copy):
    """Prevents --top-k being ignored, so a stricter check could not be run."""
    plant(bank_copy, OFF_TOPIC)
    assert run_script(ROUNDTRIP, str(bank_copy)).returncode == 0
    assert run_script(ROUNDTRIP, str(bank_copy), "--top-k", "1").returncode == 1


def test_report_mode_changes_no_file(bank_copy):
    """Prevents a report that edits the bank or leaves an index behind when it was only asked to look."""
    plant(bank_copy, OFF_TOPIC, NO_MATCH)
    before = snapshot(bank_copy)
    run_script(ROUNDTRIP, str(bank_copy), "--top-k", "1")
    assert snapshot(bank_copy) == before


def test_report_mode_leaves_an_existing_index_untouched(bank_copy):
    """Prevents report mode from rewriting the index the reader searches, when it was only asked to look."""
    assert run_script(BUILD, str(bank_copy)).returncode == 0
    before = snapshot(bank_copy)
    assert run_script(ROUNDTRIP, str(bank_copy)).returncode == 0
    assert snapshot(bank_copy) == before


def test_drop_keeps_the_rest_of_the_file_byte_for_byte(bank_copy):
    """Prevents --drop from reformatting the frontmatter or touching text a person wrote."""
    plant(bank_copy, OFF_TOPIC, NO_MATCH)
    result = run_script(ROUNDTRIP, str(bank_copy), "--top-k", "1", "--drop")
    assert result.returncode == 0, result.stderr
    assert (bank_copy / HYRUM).read_bytes() == (SAMPLE_BANK / HYRUM).read_bytes()


def test_drop_removes_a_question_that_spans_lines(bank_copy):
    """Prevents --drop leaving half of a long question behind as a broken YAML line."""
    path = bank_copy / HYRUM
    text = path.read_text(encoding="utf-8")
    path.write_text(text.replace("x-unfold-questions:\n", 'x-unfold-questions:\n  - "zzqx qqvv\n    wwkk?"\n', 1),
                    encoding="utf-8")
    run_script(ROUNDTRIP, str(bank_copy), "--drop")
    assert path.read_bytes() == (SAMPLE_BANK / HYRUM).read_bytes()


def test_drop_rebuilds_the_index_and_then_the_bank_passes(bank_copy):
    """Prevents a drop that leaves the search index describing the old questions."""
    plant(bank_copy, OFF_TOPIC, NO_MATCH)
    run_script(ROUNDTRIP, str(bank_copy), "--top-k", "1", "--drop")
    assert (bank_copy / SETTINGS["search_index_file"]).is_file()
    assert run_script(ROUNDTRIP, str(bank_copy), "--top-k", "1").returncode == 0


def test_drop_warns_when_an_idea_falls_below_eight_questions(bank_copy):
    """Prevents an idea quietly losing most of its routes into search."""
    path = bank_copy / HYRUM
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines(keepends=True)
    start = lines.index("x-unfold-questions:\n")
    # Keep two real questions and turn the other nine into questions that match nothing.
    for offset in range(3, 12):
        lines[start + offset] = f'  - "zzqx{offset} qqvv{offset}?"\n'
    path.write_text("".join(lines), encoding="utf-8")
    result = run_script(ROUNDTRIP, str(bank_copy), "--drop")
    assert "now has 2 questions" in result.stderr


def test_a_question_passes_only_with_its_own_words_left_out(bank_copy):
    """Prevents a question passing because its own words are indexed on its idea, which would pass any question."""
    plant(bank_copy, NO_MATCH)
    result = run_script(ROUNDTRIP, str(bank_copy), "--top-k", "3")
    assert NO_MATCH in result.stdout


def test_drop_keeps_good_questions_a_bad_one_pulled_away(bank_copy):
    """Prevents --drop deleting another idea's good question that only failed because of the planted bad one."""
    plant(bank_copy, OFF_TOPIC, NO_MATCH)
    docs_rot = pathlib.Path("writing-it-down") / "docs-rot.md"
    report = run_script(ROUNDTRIP, str(bank_copy), "--top-k", "1")
    assert docs_rot.as_posix() in report.stdout
    pulled = "How do we keep documentation from going stale or out of date?"
    assert f"{docs_rot.as_posix()} | ranked 2 | {pulled}" in report.stdout.splitlines()
    run_script(ROUNDTRIP, str(bank_copy), "--top-k", "1", "--drop")
    assert f'  - "{pulled}"\n' in (bank_copy / docs_rot).read_text(encoding="utf-8")


def test_top_k_below_one_is_a_usage_error(bank_copy):
    """Prevents a check that no question can pass from being run by mistake."""
    assert run_script(ROUNDTRIP, str(bank_copy), "--top-k", "0").returncode == 2


def test_missing_bank_is_a_usage_error(tmp_path):
    """Prevents a typo in the bank path from looking like a passing bank."""
    result = run_script(ROUNDTRIP, str(tmp_path / "nowhere"))
    assert result.returncode == 2
