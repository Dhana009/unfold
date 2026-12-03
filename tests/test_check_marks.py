"""Tests for check_marks.py: reading records, the spot-check sample and the 90% gate."""

import json
import pathlib

import yaml

from conftest import WRITE_SCRIPTS, run_script

MARKS = WRITE_SCRIPTS / "check_marks.py"
TOPIC = "review"


def setup(tmp_path: pathlib.Path, pieces: int = 3, known: str = "Rule number 1") -> pathlib.Path:
    """Makes a library with one source of the given number of one-sentence-per-line pieces, and a records folder."""
    library = tmp_path / "library"
    library.mkdir()
    lines = []
    for piece in range(pieces):
        lines.append(f"Rule number {piece + 1} says review in small steps.")
        lines.extend(f"Filler sentence {piece}-{n} pads this piece out." for n in range(170))
    (library / "paper.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    records = tmp_path / "records"
    (records / "forms").mkdir(parents=True)
    form = {"library": str(library), "sources": ["paper.md"],
            "questions": [{"id": "q1", "text": "What rule applies?", "vital": True},
                          {"id": "q2", "text": "Anything nice to know?", "vital": False}],
            "known_items": [{"id": "k1", "source": "paper.md", "phrase": known}]}
    (records / "forms" / f"{TOPIC}.yaml").write_text(yaml.safe_dump(form), encoding="utf-8")
    return records


def piece_ranges(records: pathlib.Path) -> list[tuple[int, int]]:
    """Returns (first, last) sentence of each piece of the source."""
    library = yaml.safe_load((records / "forms" / f"{TOPIC}.yaml").read_text())["library"]
    result = run_script(WRITE_SCRIPTS / "cut_source.py", "show", f"{library}/paper.md")
    return [(p["first"], p["last"]) for p in json.loads(result.stdout)["pieces"]]


def mark(records, reader, piece, marks):
    """Runs mark and returns the process."""
    return run_script(MARKS, "mark", str(records), TOPIC, "paper.md", "--reader", reader,
                      "--piece", str(piece), "--marks", json.dumps(marks))


def gate(records) -> tuple[int, dict]:
    """Runs gate and returns (exit code, report)."""
    result = run_script(MARKS, "gate", str(records), TOPIC)
    return result.returncode, json.loads(result.stdout) if result.stdout else {}


def read_all(records, first_piece_only=True):
    """Both readers mark the rule sentence of piece 1 and nothing elsewhere."""
    ranges = piece_ranges(records)
    for number, (first, _) in enumerate(ranges, start=1):
        marks = {"q1": [first]} if number == 1 or not first_piece_only else {}
        for reader in ("a", "b"):
            assert mark(records, reader, number, marks).returncode == 0
    return ranges


def test_a_mark_outside_its_piece_is_refused(tmp_path):
    """Prevents a reader naming a sentence it was never shown, which would put an unread sentence in the bank."""
    records = setup(tmp_path)
    last_of_piece_one = piece_ranges(records)[0][1]
    result = mark(records, "a", 1, {"q1": [last_of_piece_one + 1]})
    assert result.returncode == 2
    assert "not in piece 1" in result.stderr


def test_a_question_the_form_lacks_is_refused(tmp_path):
    """Prevents marks for an invented question, which no gate would count."""
    result = mark(setup(tmp_path), "a", 1, {"q9": [1]})
    assert result.returncode == 2


def test_the_gate_fails_while_a_piece_is_unread(tmp_path):
    """Prevents a topic passing when part of a source was never read (guard a)."""
    records = setup(tmp_path)
    assert mark(records, "a", 1, {"q1": [1]}).returncode == 0
    code, report = gate(records)
    assert code == 1
    assert any("not read by both readers" in r for r in report["reasons"])


def test_the_sample_waits_until_both_readers_read_everything(tmp_path):
    """Prevents the spot-check sample being drawn from a half-read topic."""
    records = setup(tmp_path)
    assert run_script(MARKS, "sample", str(records), TOPIC).returncode == 2


def test_the_gate_passes_when_the_spot_check_finds_nothing_missed(tmp_path):
    """Prevents a well-read topic failing: found 1, the spot-check finds nothing new, known item found, so 100% passes."""
    records = setup(tmp_path, known="Rule number 1")
    read_all(records)
    sample = json.loads(run_script(MARKS, "sample", str(records), TOPIC).stdout)["sample"]
    assert sample, "the pieces with nothing marked are sampled"
    for entry in sample:
        assert mark(records, "spot", entry["piece"], {}).returncode == 0
    code, report = gate(records)
    assert code == 0, report["reasons"]
    assert report["found_rate"] == 1.0


def test_the_gate_fails_below_90_percent_when_the_spot_check_finds_misses(tmp_path):
    """Prevents a topic passing when the spot-check shows the readers skipped vital text (guard c)."""
    records = setup(tmp_path)
    ranges = read_all(records)
    sample = json.loads(run_script(MARKS, "sample", str(records), TOPIC).stdout)["sample"]
    for entry in sample:
        first = ranges[entry["piece"] - 1][0]
        assert mark(records, "spot", entry["piece"], {"q1": [first]}).returncode == 0
    code, report = gate(records)
    assert code == 1
    assert report["estimated_missed"] >= 1
    assert report["found_rate"] < 0.9


def test_a_missing_known_item_fails_the_gate(tmp_path):
    """Prevents a topic passing when something the owner knows must turn up was not marked (guard d)."""
    records = setup(tmp_path, known="Rule number 3")
    read_all(records)
    for entry in json.loads(run_script(MARKS, "sample", str(records), TOPIC).stdout)["sample"]:
        mark(records, "spot", entry["piece"], {})
    code, report = gate(records)
    assert code == 1
    assert "known item k1 not found" in report["reasons"]


def test_a_skipped_sentence_in_a_marked_piece_counts_as_missed(tmp_path):
    """Prevents a 100% that proves nothing: readers marked every piece but skipped a vital sentence inside one
    (the flaw the first pilot found, 2026-12-03)."""
    records = setup(tmp_path, pieces=1)
    ranges = read_all(records)
    first, last = ranges[0]
    run_script(MARKS, "sample", str(records), TOPIC)
    for number in range(1, len(ranges) + 1):
        spot = {"q1": [first, last]} if number == 1 else {}
        assert mark(records, "spot", number, spot).returncode == 0
    code, report = gate(records)
    assert report["spot_missed_items"] == 1
    assert report["found_rate"] == 0.5
    assert code == 1


def test_a_spot_find_the_readers_already_had_is_not_missed(tmp_path):
    """Prevents a well-read topic failing because the spot-check found the same sentence again."""
    records = setup(tmp_path, pieces=1)
    ranges = read_all(records)
    run_script(MARKS, "sample", str(records), TOPIC)
    for number in range(1, len(ranges) + 1):
        mark(records, "spot", number, {"q1": [ranges[0][0]]} if number == 1 else {})
    code, report = gate(records)
    assert report["spot_missed_items"] == 0
    assert code == 0, report["reasons"]


def test_the_library_is_never_written(tmp_path):
    """Prevents the owner's raw sources being changed: records go only to the records folder."""
    records = setup(tmp_path)
    before = sorted(p.name for p in (tmp_path / "library").rglob("*"))
    read_all(records)
    assert sorted(p.name for p in (tmp_path / "library").rglob("*")) == before
    assert list((records / "reading").glob("*.json"))
