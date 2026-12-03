"""Tests for cut_source.py, which cuts a source into numbered sentences and pieces."""

import json
import pathlib

from conftest import WRITE_SCRIPTS, run_script

CUT = WRITE_SCRIPTS / "cut_source.py"
TEXT = "# A paper\n\nFirst claim here. Second claim follows! Is a third one here? Yes, 4 tests run.\n- a list item\n"


def source(tmp_path: pathlib.Path, text: str = TEXT, name: str = "paper.md") -> pathlib.Path:
    """Writes a source file."""
    path = tmp_path / name
    path.write_text(text, encoding="utf-8")
    return path


def show(path: pathlib.Path, *args: str) -> dict:
    """Runs show and returns its JSON."""
    result = run_script(CUT, "show", str(path), *args)
    assert result.returncode == 0, result.stderr
    return json.loads(result.stdout)


def test_the_same_source_cuts_the_same_way_every_time(tmp_path):
    """Prevents a sentence number naming a different sentence in a later run, which would break every reading record."""
    path = source(tmp_path)
    assert show(path) == show(path)


def test_sentences_are_numbered_and_lines_never_join(tmp_path):
    """Prevents a heading or list item merging into a sentence, so a quote copies exactly what the reader marked."""
    text = show(source(tmp_path))["pieces"][0]["text"].splitlines()
    assert text == ["[1] # A paper", "[2] First claim here.", "[3] Second claim follows!",
                    "[4] Is a third one here?", "[5] Yes, 4 tests run.", "[6] - a list item"]


def test_pieces_stay_near_the_word_limit_and_never_split_a_sentence(tmp_path):
    """Prevents a reader getting a whole long document at once, where it misses text in the middle."""
    long_text = "\n".join(f"Sentence number {n} has exactly seven words." for n in range(1, 401))
    pieces = show(source(tmp_path, long_text))["pieces"]
    assert len(pieces) > 1
    assert all(p["words"] <= 1000 for p in pieces)
    assert [p["first"] for p in pieces[1:]] == [p["last"] + 1 for p in pieces[:-1]]


def test_count_stops_above_the_ceiling_until_the_owner_confirms(tmp_path):
    """Prevents a large topic spending model reads before the owner has seen the cost."""
    big = source(tmp_path, "\n".join(f"Line {n} is a short sentence here." for n in range(30000)))
    over = run_script(CUT, "count", str(big))
    assert over.returncode == 1
    assert json.loads(over.stdout)["over_ceiling"] is True
    assert run_script(CUT, "count", str(big), "--confirmed").returncode == 0


def test_a_pdf_is_refused_with_a_hint(tmp_path):
    """Prevents binary PDF bytes being cut into nonsense sentences that readers would mark."""
    pdf = tmp_path / "paper.pdf"
    pdf.write_bytes(b"%PDF-1.4")
    result = run_script(CUT, "show", str(pdf))
    assert result.returncode == 2
    assert ".txt" in result.stderr


def test_a_numbered_list_item_stays_one_sentence(tmp_path):
    """Prevents "8." being cut off its item, which would make a quote of that item lose its words."""
    text = show(source(tmp_path, "8. Ask the person to step back.\n10) Stop here.\n"))["pieces"][0]["text"].splitlines()
    assert text == ["[1] 8. Ask the person to step back.", "[2] 10) Stop here."]

