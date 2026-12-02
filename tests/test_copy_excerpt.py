"""Tests for copy_excerpt.py, which copies existing excerpt files into a bank instead of retyping them."""

import pathlib

import yaml

from conftest import WRITE_SCRIPTS, run_script, validate_json

COPY = WRITE_SCRIPTS / "copy_excerpt.py"
ACTOR = "claude-code/test-model"
TEXT = '# Some paper\n\n**Source:** https://example.org/paper\n\n> "An exact quote, kept word for word."\n\nA table: 0.81, 0.82.\n'


def entry(source: pathlib.Path, to: str = "references/topic/paper.md") -> dict:
    """One plan entry for source."""
    return {"from": str(source), "to": to, "title": "Excerpt: Some paper (Author, 2026)",
            "description": "Use when checking what the topic ideas cite about the paper.",
            "tags": ["reference", "topic"],
            "source": {"resource": "https://example.org/paper", "title": "Some paper (Author, 2026). CC BY 4.0"}}


def plan(tmp_path: pathlib.Path, entries: list) -> pathlib.Path:
    """Writes a plan file and returns its path."""
    path = tmp_path / "plan.yaml"
    path.write_text(yaml.safe_dump(entries), encoding="utf-8")
    return path


def source(tmp_path: pathlib.Path, text: str = TEXT, name: str = "paper-excerpt.md") -> pathlib.Path:
    """Writes an existing excerpt file outside the bank."""
    path = tmp_path / "research" / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def frontmatter_and_body(path: pathlib.Path) -> tuple[dict, str]:
    """Splits a written Reference file."""
    _, front, body = path.read_text(encoding="utf-8").split("---\n", 2)
    return yaml.safe_load(front), body


def test_copies_the_text_word_for_word_with_a_reference_header(bank_copy, tmp_path):
    """Prevents a quote changing on the way into the bank, or a copy without its source and licence."""
    result = run_script(COPY, str(bank_copy), str(plan(tmp_path, [entry(source(tmp_path))])), "--by", ACTOR)
    assert result.returncode == 0, result.stderr
    header, body = frontmatter_and_body(bank_copy / "references" / "topic" / "paper.md")
    assert header["type"] == "Reference"
    assert header["generated"]["by"] == ACTOR
    assert header["sources"] == [{"id": "original", "resource": "https://example.org/paper",
                                  "title": "Some paper (Author, 2026). CC BY 4.0"}]
    assert body == "\n# Excerpt: Some paper (Author, 2026)\n" + TEXT.split("\n", 1)[1]


def test_many_excerpts_in_one_command_and_the_bank_still_validates(bank_copy, tmp_path):
    """Prevents the copy breaking the bank, and keeps it one command for many files."""
    entries = [entry(source(tmp_path, name=f"p{n}.md"), f"references/topic/p{n}.md") for n in range(3)]
    assert run_script(COPY, str(bank_copy), str(plan(tmp_path, entries)), "--by", ACTOR).returncode == 0
    assert len(list((bank_copy / "references" / "topic").glob("p*.md"))) == 3
    assert validate_json(bank_copy)["errors"] == 0


def test_the_source_files_own_frontmatter_is_left_out(bank_copy, tmp_path):
    """Prevents two frontmatter blocks in one file, which breaks the bank."""
    src = source(tmp_path, "---\ntitle: old\n---\n" + TEXT)
    assert run_script(COPY, str(bank_copy), str(plan(tmp_path, [entry(src)])), "--by", ACTOR).returncode == 0
    _, body = frontmatter_and_body(bank_copy / "references" / "topic" / "paper.md")
    assert "title: old" not in body


def test_a_private_path_is_reported_and_exits_one(bank_copy, tmp_path):
    """Prevents a path on the author's machine reaching a published bank unnoticed (rule 8)."""
    src = source(tmp_path, TEXT + "Saved from /Users/someone/notes/raw.md\n")
    result = run_script(COPY, str(bank_copy), str(plan(tmp_path, [entry(src)])), "--by", ACTOR)
    assert result.returncode == 1
    assert "/Users/someone/notes/raw.md" in result.stdout


def test_a_target_outside_references_writes_nothing(bank_copy, tmp_path):
    """Prevents an excerpt landing among the ideas or outside the bank."""
    result = run_script(COPY, str(bank_copy), str(plan(tmp_path, [entry(source(tmp_path), "../outside.md")])),
                        "--by", ACTOR)
    assert result.returncode == 2
    assert not (bank_copy.parent / "outside.md").exists()


def test_an_existing_target_is_kept_unless_overwrite(bank_copy, tmp_path):
    """Prevents a copy silently replacing an excerpt someone already cleaned by hand."""
    plan_file = plan(tmp_path, [entry(source(tmp_path))])
    assert run_script(COPY, str(bank_copy), str(plan_file), "--by", ACTOR).returncode == 0
    target = bank_copy / "references" / "topic" / "paper.md"
    target.write_text(target.read_text(encoding="utf-8") + "hand edit\n", encoding="utf-8")
    assert run_script(COPY, str(bank_copy), str(plan_file), "--by", ACTOR).returncode == 2
    assert "hand edit" in target.read_text(encoding="utf-8")
    assert run_script(COPY, str(bank_copy), str(plan_file), "--by", ACTOR, "--overwrite").returncode == 0
    assert "hand edit" not in target.read_text(encoding="utf-8")


def test_a_missing_source_or_field_writes_nothing(bank_copy, tmp_path):
    """Prevents half a plan being copied when one entry is wrong."""
    good = entry(source(tmp_path), "references/topic/good.md")
    missing = entry(tmp_path / "nope.md", "references/topic/nope.md")
    no_title = {key: value for key, value in good.items() if key != "title"}
    for entries in ([good, missing], [no_title]):
        assert run_script(COPY, str(bank_copy), str(plan(tmp_path, entries)), "--by", ACTOR).returncode == 2
    assert not (bank_copy / "references" / "topic").exists()
