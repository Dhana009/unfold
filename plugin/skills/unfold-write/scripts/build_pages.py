#!/usr/bin/env python3
"""Build the body of each v2 idea page from its quotes, copied word for word from the library.

Step 9 of the v2 writing side (docs/design/design-v2.md, decision 0027): the
model never types knowledge. A v2 page's top block holds its card: the OKF
fields, the claim (`x-unfold-claim`, 1-2 lines) and its quotes
(`x-unfold-quotes`). This script writes everything below the top block:

    python3 build_pages.py <bank-root> --library <library-root> [--check]

Each entry of `x-unfold-quotes` is a mapping:

    - source: <a sources[].id of the page>       # the footnote label
      file: <path of the source inside the library>
      sentences: [12, 13]                         # or "12-14"
      section: evidence                           # one of body_sections in plugin/settings.json

The body is a marker line, the claim, then one heading per section that has
quotes (in body_sections order), each quote as a block quote ending with its
footnote, then one footnote line per source used. The marker carries a sha256
of the rest of the body, so validate.py can tell a hand-edited body (U208)
without the library. The top block is kept byte for byte. Running it twice
gives the same files.

A quote's numbers name sentences of the source as cut_source.py cuts it today, so an
edited source (or a change to the cut) can shift them. Each quote is written after
a hidden line with its file, its sentence numbers and a fingerprint of its words. On a
rebuild, a quote with the same file and numbers but other words stops the build for that
page: the source changed under it. The error names that quote, and the old words' new
numbers when the source still holds them. A quote with new numbers was changed on purpose
and is built as written. A body with text the script did not write (no marker,
or a sha256 that differs) is never overwritten. --accept <page> (once per page) takes the new text of
that page only, after a person changed its quotes on purpose or kept a hand edit elsewhere. Rows of a table quote stay one row per line.

With --check nothing is written; it lists each page whose body differs from
what it would build. Exit codes: 0 done (or all up to date), 1 --check found
pages to rebuild, 2 a bad quote, file or sentence number, or a quote whose
source changed (nothing written).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import re
import sys

import yaml

from cut_source import SourceError, load_settings, read_source, sentence_text, sentences

MARKER = "<!-- unfold: built by build_pages.py from x-unfold-quotes; do not edit by hand; sha256:{} -->"
MARKER_PATTERN = re.compile(r"^<!-- unfold: built by build_pages\.py from x-unfold-quotes; do not edit by hand; sha256:([0-9a-f]{64}) -->$")
RESERVED = ("index.md", "log.md")
# Leading Markdown marks of a source line: block quotes, list bullets, numbered items. Stripped from a quote so the page
# shows one clean block quote; the words are never touched (first pilot, 2026-12-03).
LEADING_MARKS = re.compile(r"^(?:>\s*|[-*+]\s+|\d+[.)]\s+)+")
# A table's divider row (|---|:--:|); added when a quote takes a header row without it, and ignored when quotes are compared.
DIVIDER = re.compile(r"\|(?:\s*:?-{3,}:?\s*\|)+")
# The hidden line before each quote: its file, its sentence numbers and a fingerprint of its words (decision 0032).
PRINT = "<!-- quote {} #{} words:{} -->"
PRINT_PATTERN = re.compile(r"^<!-- quote (.+) #([0-9,]+) words:([0-9a-f]{12}) -->$")
FOOTNOTE = re.compile(r"\[\^[^\]]+\]")


class BuildError(Exception):
    """A page whose quotes cannot be built; nothing is written."""


def split_page(text: str) -> tuple[str, dict, str]:
    """Returns (the top block with its --- lines, its parsed fields, the body)."""
    if not text.startswith("---\n"):
        return "", {}, text
    end = text.find("\n---\n", 4)
    if end == -1:
        return "", {}, text
    top = text[:end + 5]
    meta = yaml.safe_load(text[4:end]) or {}
    return top, meta if isinstance(meta, dict) else {}, text[end + 5:]


def numbers_of(value: object) -> list[int]:
    """Returns the sentence numbers of a quote: a list of whole numbers, or "a-b"."""
    if isinstance(value, list) and value and all(isinstance(n, int) and n > 0 for n in value):
        return sorted(set(value))
    if isinstance(value, str) and re.fullmatch(r"\d+-\d+", value.strip()):
        first, last = (int(n) for n in value.split("-"))
        if 0 < first <= last:
            return list(range(first, last + 1))
    raise BuildError(f"sentences {value!r} is not a list of numbers or 'first-last'")


def clean(sentence: str) -> str:
    """Returns a source sentence without its leading Markdown marks (>, -, *, 1.), words unchanged."""
    return LEADING_MARKS.sub("", sentence).strip()


def render(quote_sentences: list[str]) -> list[str]:
    """Returns the lines of one quote: prose sentences joined, table rows one per line under a divider."""
    lines: list[str] = []
    prose: list[str] = []
    table: list[str] = []

    def flush() -> None:
        if prose:
            lines.extend(([""] if lines else []) + [" ".join(prose)])
            prose.clear()
        if table:
            rows = list(table)
            if len(rows) > 1 and not DIVIDER.fullmatch(rows[1]):
                rows.insert(1, "|" + " --- |" * max(rows[0].count("|") - 1, 1))
            lines.extend(([""] if lines else []) + rows)
            table.clear()

    for sentence in quote_sentences:
        if sentence.startswith("|"):
            if prose:
                flush()
            table.append(sentence)
        else:
            if table:
                flush()
            prose.append(sentence)
    flush()
    return lines


def plain(text: str) -> str:
    """Returns a quote's words for comparing: no > marks, footnotes, divider rows or extra spaces."""
    text = " ".join(line.lstrip(">").strip() for line in text.splitlines())
    return " ".join(DIVIDER.sub(" ", FOOTNOTE.sub(" ", text)).split())


def block(lines: list[str], source: str) -> str:
    """Returns one quote as a block quote with its footnote (on its own line after a table)."""
    if lines[-1].startswith("|"):
        lines = lines + ["", f"[^{source}]"]
    else:
        lines = lines[:-1] + [lines[-1] + f"[^{source}]"]
    return "\n".join(f"> {line}" if line else ">" for line in lines)


def words_print(words: str) -> str:
    """Returns the short fingerprint of a quote's words (the first 12 hex digits of their sha256)."""
    return hashlib.sha256(words.encode("utf-8")).hexdigest()[:12]


def old_prints(body: str) -> dict[tuple[str, str], tuple[str, str]] | None:
    """Returns the fingerprints of a built body's quotes, {(file, numbers): (fingerprint, words)}.

    None when the page has no built body (a first build); {} for a body built before fingerprints.
    """
    lines = body.strip().splitlines()
    if not lines or not MARKER_PATTERN.match(lines[0]):
        return None
    found: dict[tuple[str, str], tuple[str, str]] = {}
    for index, line in enumerate(lines):
        match = PRINT_PATTERN.match(line)
        if not match:
            continue
        quote_lines = []
        for following in lines[index + 1:]:
            if not following.startswith(">"):
                break
            quote_lines.append(following)
        found[(match.group(1), match.group(2))] = (match.group(3), plain("\n".join(quote_lines)))
    return found


def body_hash(rest: str) -> str:
    """Returns the sha256 of the body below the marker line, outer blank lines left out (as validate.py reads it)."""
    return hashlib.sha256((rest.strip() + "\n").encode("utf-8")).hexdigest()


def section_title(name: str) -> str:
    """Returns the heading of a body section: what-to-do -> What to do."""
    return name.replace("-", " ").capitalize()


def build_body(meta: dict, library: pathlib.Path, sections: list[str],
               old: dict[tuple[str, str], tuple[str, str]] | None = None) -> str:
    """Returns the body a v2 page should have; raises BuildError for a bad quote or one whose source changed.

    Each quote is written after a hidden line naming its file, its sentence numbers and a fingerprint of its words.
    old is the page's current fingerprints (old_prints); when given, a quote with the same file and numbers as
    before but other words stops the build (check_unchanged).
    """
    sources = {s.get("id"): s for s in meta.get("sources") or [] if isinstance(s, dict)}
    by_section: dict[str, list[str]] = {name: [] for name in sections}
    used: list[str] = []
    quoted: list[tuple[int, str, str, pathlib.Path, str]] = []
    for number, quote in enumerate(meta["x-unfold-quotes"], start=1):
        if not isinstance(quote, dict):
            raise BuildError(f"quote {number} is not a mapping")
        source, section = quote.get("source"), quote.get("section")
        if source not in sources:
            raise BuildError(f"quote {number}: source {source!r} is not a sources[].id of the page")
        if section not in by_section:
            names = ", ".join(sections)
            raise BuildError(f"quote {number}: section {section!r} is not one of {names}")
        if not quote.get("file"):
            raise BuildError(f"quote {number}: no file")
        numbers = numbers_of(quote.get("sentences"))
        try:
            cleaned = [clean(s) for s in sentence_text(library / str(quote["file"]), numbers)]
        except SourceError as error:
            raise BuildError(f"quote {number}: {error}") from error
        words = plain(" ".join(cleaned))
        key = ",".join(str(n) for n in numbers)
        by_section[section].append(PRINT.format(quote["file"], key, words_print(words)) + "\n" + block(render(cleaned), source))
        quoted.append((number, str(quote["file"]), key, library / str(quote["file"]), words))
        if source not in used:
            used.append(source)
    if old == {}:
        raise BuildError("the body was built before quote fingerprints, so a changed source cannot be detected; "
                         "check its quotes against the sources, then rebuild with --accept <page>")
    if old:
        check_unchanged(quoted, old)
    parts = []
    claim = str(meta.get("x-unfold-claim") or "").strip()
    if claim:
        parts.append(f"**Claim:** {claim}")
    for name in sections:
        if by_section[name]:
            parts.append(f"## {section_title(name)}\n\n" + "\n\n".join(by_section[name]))
    notes = []
    for label in used:
        entry = sources[label]
        title, resource = entry.get("title") or label, entry.get("resource", "")
        notes.append(f"[^{label}]: {title}" + (f", {resource}" if resource else ""))
    if notes:
        parts.append("\n".join(notes))
    rest = "\n\n" + "\n\n".join(parts) + "\n"
    return "\n" + MARKER.format(body_hash(rest)) + rest


def relocate(path: pathlib.Path, words: str) -> str | None:
    """Returns "first-last" where the source now holds these words as one run of sentences, or None."""
    try:
        cleaned = [clean(s) for s in sentences(read_source(path))]
    except SourceError:
        return None
    for first in range(len(cleaned)):
        joined = ""
        for last in range(first, len(cleaned)):
            joined = plain(f"{joined} {cleaned[last]}")
            if joined == words:
                return f"{first + 1}-{last + 1}"
            if len(joined) > len(words):
                break
    return None


def check_unchanged(quoted: list[tuple[int, str, str, pathlib.Path, str]],
                    old: dict[tuple[str, str], tuple[str, str]]) -> None:
    """Raises BuildError for a quote whose file and numbers are as before but whose words changed.

    The same file and numbers with other words can only mean the source (or its cut) changed under that quote, so
    the error names it, and the old words' new numbers when the source still holds them. A quote with new numbers
    was changed on purpose and is built as written; a quote no longer listed is simply gone.
    """
    problems = []
    for number, file, key, path, words in quoted:
        before = old.get((file, key))
        if before is None or before[0] == words_print(words):
            continue
        moved = relocate(path, before[1])
        if moved:
            problems.append(f"quote {number}: the source changed under sentences {key}; the quoted text is now "
                            f"sentences {moved}: set them in x-unfold-quotes (or rebuild with --accept <page>)")
        else:
            problems.append(f"quote {number}: the source changed under sentences {key} and the quoted text is no "
                            f"longer in it as one run; read it again and re-mark the quote (or rebuild with "
                            f"--accept <page>)")
    if problems:
        raise BuildError("; ".join(problems))


def pages(bank: pathlib.Path) -> list[pathlib.Path]:
    """Returns every Markdown file of the bank whose top block has x-unfold-quotes, sorted."""
    found = []
    for path in sorted(bank.rglob("*.md")):
        if path.name in RESERVED or any(part.startswith(".") for part in path.relative_to(bank).parts):
            continue
        _, meta, _ = split_page(path.read_text(encoding="utf-8"))
        if meta.get("x-unfold-quotes"):
            found.append(path)
    return found


def hand_edited(body: str) -> bool:
    """True when a body has text that build_pages.py did not write: no marker first, or a marker whose sha256 differs."""
    lines = body.strip().splitlines()
    if not lines:
        return False
    match = MARKER_PATTERN.match(lines[0])
    return not match or match.group(1) != body_hash("\n".join(lines[1:]))


def run(bank: pathlib.Path, library: pathlib.Path, check: bool,
        accept: tuple[str, ...] | list[str] = ()) -> tuple[list[str], list[str]]:
    """Builds (or checks) every v2 page; returns (pages changed or out of date, errors).

    accept names pages (paths inside the bank) whose changed quotes or hand-edited body may be replaced.
    """
    sections = load_settings()["body_sections"]
    planned, errors = [], []
    accepted = {str(pathlib.PurePath(a)) for a in accept}
    for path in pages(bank):
        text = path.read_text(encoding="utf-8")
        top, meta, body = split_page(text)
        page = str(path.relative_to(bank))
        if page not in accepted and hand_edited(body):
            errors.append(f"{page}: the body has text build_pages.py did not write; keep it elsewhere, "
                          f"then rebuild with --accept {page}")
            continue
        try:
            new_body = build_body(meta, library, sections, None if page in accepted else old_prints(body))
        except BuildError as error:
            errors.append(f"{path.relative_to(bank)}: {error}")
            continue
        if new_body != body:
            planned.append((path, top + new_body))
    if errors or check:
        return [str(p.relative_to(bank)) for p, _ in planned], errors
    for path, text in planned:
        path.write_text(text, encoding="utf-8")
    return [str(p.relative_to(bank)) for p, _ in planned], []


def main(argv: list[str] | None = None) -> int:
    """Builds or checks the v2 pages of a bank."""
    parser = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    parser.add_argument("bank", type=pathlib.Path)
    parser.add_argument("--library", type=pathlib.Path, required=True)
    parser.add_argument("--check", action="store_true", help="write nothing; list pages to rebuild")
    parser.add_argument("--accept", action="append", default=[], metavar="PAGE",
                        help="a page (path inside the bank) whose new quote text or hand-edited body may be replaced; repeat per page")
    args = parser.parse_args(argv)
    changed, errors = run(args.bank, args.library, args.check, args.accept)
    print(json.dumps({"pages": changed, "errors": errors, "check": args.check}, indent=1))
    if errors:
        return 2
    return 1 if args.check and changed else 0


if __name__ == "__main__":
    sys.exit(main())
