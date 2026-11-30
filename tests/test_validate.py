"""Tests for validate.py, the checker of a bank."""

import json
import os
import re
import shutil

from conftest import READ_SCRIPTS, REPO, SAMPLE_BANK, WRITE_SCRIPTS, run_script, validate_json

DATABASE_CODES = {"W109", "W111", "W112", "W113", "W114", "W126", "I205"}
MAP_MAX_LINES = json.loads((REPO / "plugin" / "settings.json").read_text(encoding="utf-8"))["map_max_lines"]


def codes(report: dict) -> set[str]:
    return {f["code"] for f in report["findings"]}


def write_idea(bank, name, frontmatter, body="Text.\n"):
    (bank / name).write_text(f"---\n{frontmatter}---\n\n{body}", encoding="utf-8")


def test_sample_bank_has_no_findings():
    """Prevents shipping a sample bank that breaks the rules it is meant to show.

    The sample bank is only partly converted, so its "not yet in this bank" ideas (U206, info) are expected.
    """
    report = validate_json(SAMPLE_BANK)
    assert [f for f in report["findings"] if f["code"] != "U206"] == []
    assert {f["level"] for f in report["findings"]} <= {"info"}


def test_warns_u201_when_description_has_no_use_when(bank_copy):
    """Prevents a map line that says what an idea is but not when an agent needs it."""
    write_idea(bank_copy, "no-use-when.md",
               "type: Idea\ndescription: A plain definition.\n"
               "sources:\n  - id: s\n    resource: https://example.com/s\n")
    found = [f for f in validate_json(bank_copy)["findings"] if f["code"] == "U201"]
    assert [f["path"] for f in found] == ["no-use-when.md"]
    assert found[0]["level"] == "warning"


def test_warns_u202_when_an_idea_has_no_sources(bank_copy):
    """Prevents an idea whose claims nobody can trace back to a note."""
    write_idea(bank_copy, "no-sources.md", "type: Idea\ndescription: Use when testing.\n")
    found = [f for f in validate_json(bank_copy)["findings"] if f["code"] == "U202"]
    assert [f["path"] for f in found] == ["no-sources.md"]
    assert found[0]["level"] == "warning"


def test_deprecated_idea_needs_neither_use_when_nor_sources(bank_copy):
    """Prevents false warnings on a retired idea that only points to its replacement."""
    write_idea(bank_copy, "old.md",
               "type: Idea\ndescription: Retired.\nstatus: deprecated\n"
               "superseded_by: /change-over-time/hyrums-law.md\n")
    assert not codes(validate_json(bank_copy)) & {"U201", "U202"}


def test_no_database_codes_remain(bank_copy):
    """Prevents the cut database checks from coming back and failing ideas for fields Unfold never uses."""
    write_idea(bank_copy, "query.md",
               "type: Attested Computation\ndescription: Use when testing.\n"
               "sources:\n  - id: s\n    resource: https://example.com/s\n    usage_count: 5\n"
               "parameters:\n  - { name: year }\nexecutor: plain\n",
               "# Computation\n\n```sql\nSELECT 1\n```\n\n```sql\nSELECT 2\n```\n")
    assert not codes(validate_json(bank_copy)) & DATABASE_CODES
    source = (WRITE_SCRIPTS / "validate.py").read_text(encoding="utf-8")
    assert not {c for c in DATABASE_CODES if re.search(f'"{c}"', source)}


def pad_root_map(bank, total_lines):
    """Pads the root index.md with plain lines until it has exactly total_lines lines."""
    root = bank / "index.md"
    lines = root.read_text(encoding="utf-8").splitlines()
    assert len(lines) <= total_lines
    lines += [f"* Topic line {n}" for n in range(total_lines - len(lines))]
    root.write_text("\n".join(lines) + "\n", encoding="utf-8")


def test_no_u203_when_the_root_map_is_at_the_limit(bank_copy):
    """Prevents a false alarm on a root map that is exactly as long as allowed."""
    pad_root_map(bank_copy, MAP_MAX_LINES)
    assert "U203" not in codes(validate_json(bank_copy))


def test_warns_u203_when_the_root_map_passes_the_limit(bank_copy):
    """Prevents an always-visible map that grows past its limit until agents cannot choose from it."""
    pad_root_map(bank_copy, MAP_MAX_LINES + 1)
    found = [f for f in validate_json(bank_copy)["findings"] if f["code"] == "U203"]
    assert [f["path"] for f in found] == ["index.md"]
    assert found[0]["level"] == "warning"
    assert f"{MAP_MAX_LINES + 1} lines" in found[0]["message"]
    assert f"({MAP_MAX_LINES})" in found[0]["message"]


def test_u203_limit_is_read_from_settings(tmp_path):
    """Prevents a line limit typed into code, so changing the setting would change nothing."""
    scripts = tmp_path / "plugin" / "skills" / "unfold-write" / "scripts"
    scripts.mkdir(parents=True)
    shutil.copy(WRITE_SCRIPTS / "validate.py", scripts / "validate.py")
    (tmp_path / "plugin" / "settings.json").write_text('{"map_max_lines": 5}', encoding="utf-8")
    result = run_script(scripts / "validate.py", str(SAMPLE_BANK), "--json")
    found = [f for f in json.loads(result.stdout)["findings"] if f["code"] == "U203"]
    assert len(found) == 1 and "(5)" in found[0]["message"]


def test_warns_u204_for_an_idea_in_the_bank_root(bank_copy):
    """Prevents an idea left outside every topic folder, where no topic's map lists it."""
    shutil.copy(bank_copy / "writing-it-down" / "docs-rot.md", bank_copy / "stray.md")
    found = [f for f in validate_json(bank_copy)["findings"] if f["code"] == "U204"]
    assert [f["path"] for f in found] == ["stray.md"]
    assert found[0]["level"] == "warning"


def test_no_u204_for_ideas_in_topic_folders():
    """Prevents a false alarm on ideas that sit where they belong."""
    assert not codes(validate_json(SAMPLE_BANK)) & {"U203", "U204"}


def u205(bank) -> list[dict]:
    """Returns the U205 findings of a bank."""
    return [f for f in validate_json(bank)["findings"] if f["code"] == "U205"]


def test_warns_u205_when_an_idea_was_edited_after_the_search_index_was_built(bank_copy):
    """Prevents a hand edit with no log entry from staying unnoticed: every search skips the per-file check
    (decision 0017), so validate must run it."""
    assert run_script(READ_SCRIPTS / "build_search.py", str(bank_copy)).returncode == 0
    assert u205(bank_copy) == []
    idea = bank_copy / "writing-it-down" / "docs-rot.md"
    stat = idea.stat()
    os.utime(idea, ns=(stat.st_atime_ns, stat.st_mtime_ns + 2_000_000_000))
    found = u205(bank_copy)
    assert [f["level"] for f in found] == ["warning"]
    assert "build_search.py" in found[0]["message"]


def test_no_u205_for_a_bank_without_a_search_index(bank_copy):
    """Prevents a warning on a bank that nobody searches with the index."""
    assert u205(bank_copy) == []


RELATED_NOT_YET = "## Related\n\n- **Goal, signal, metric** names the end result first. (Not yet in this\n  bank.)\n"
SOURCE = "sources:\n  - id: s\n    resource: https://example.com/s\n"


def run_complete(bank, *extra) -> tuple[int, dict]:
    """Runs validate.py --complete --json on a bank and returns its exit code and report."""
    result = run_script(WRITE_SCRIPTS / "validate.py", str(bank), "--complete", "--json", *extra)
    return result.returncode, json.loads(result.stdout)


def test_u206_info_when_a_related_idea_is_named_but_not_linked(bank_copy):
    """Prevents an idea that is named as missing from being forgotten: each one is listed until its note is written."""
    write_idea(bank_copy / "change-over-time", "named.md",
               f"type: Idea\ndescription: Use when testing.\n{SOURCE}", RELATED_NOT_YET)
    found = [f for f in validate_json(bank_copy)["findings"]
             if f["code"] == "U206" and f["path"] == "change-over-time/named.md"]
    assert [f["level"] for f in found] == ["info"]
    assert found[0]["line"] == 11  # the list item's first line; the words wrap onto the next line


def test_no_u206_when_the_named_idea_is_linked(bank_copy):
    """Prevents a false alarm on an idea that is named and linked to its note."""
    write_idea(bank_copy / "change-over-time", "linked.md",
               f"type: Idea\ndescription: Use when testing.\n{SOURCE}",
               "## Related\n\n- **[Hyrum's Law](hyrums-law.md)** is related; it was not yet in this bank last week.\n")
    assert not [f for f in validate_json(bank_copy)["findings"]
                if f["code"] == "U206" and f["path"] == "change-over-time/linked.md"]


def test_u206_does_not_block_a_bank_that_is_being_converted(bank_copy):
    """Prevents the check from stopping work on a half-converted bank, where missing ideas are allowed."""
    write_idea(bank_copy / "change-over-time", "named.md",
               f"type: Idea\ndescription: Use when testing.\n{SOURCE}", RELATED_NOT_YET)
    result = run_script(WRITE_SCRIPTS / "validate.py", str(bank_copy), "--strict")
    assert result.returncode == 0, result.stdout


def test_complete_makes_u206_an_error(bank_copy):
    """Prevents a bank called fully converted from shipping with ideas it names but never wrote."""
    code, report = run_complete(bank_copy)
    assert code == 1
    assert report["findings"] and {f["level"] for f in report["findings"] if f["code"] == "U206"} == {"error"}


def test_complete_makes_a_broken_link_an_error(bank_copy):
    """Prevents a fully converted bank from passing with a link that leads nowhere."""
    for note in bank_copy.rglob("*.md"):  # remove every U206, so only the broken link is left
        text = note.read_text(encoding="utf-8")
        note.write_text(re.sub(r"\(?[Nn]ot yet in\s+this\s+bank\.?\)?", "", text), encoding="utf-8")
    write_idea(bank_copy / "change-over-time", "broken.md",
               f"type: Idea\ndescription: Use when testing.\n{SOURCE}", "See [the missing idea](missing.md).\n")
    assert run_script(WRITE_SCRIPTS / "validate.py", str(bank_copy)).returncode == 0
    code, report = run_complete(bank_copy)
    assert code == 1
    assert [(f["path"], f["code"], f["level"]) for f in report["findings"]] == [
        ("change-over-time/broken.md", "W115", "error")]


def test_complete_passes_a_fully_linked_bank(bank_copy):
    """Prevents --complete from failing a bank that has every idea written and every link resolving."""
    for note in bank_copy.rglob("*.md"):
        text = note.read_text(encoding="utf-8")
        note.write_text(re.sub(r"\(?[Nn]ot yet in\s+this\s+bank\.?\)?", "", text), encoding="utf-8")
    code, report = run_complete(bank_copy)
    assert code == 0, report["findings"]
