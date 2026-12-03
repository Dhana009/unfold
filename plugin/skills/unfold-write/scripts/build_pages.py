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

With --check nothing is written; it lists each page whose body differs from
what it would build. Exit codes: 0 done (or all up to date), 1 --check found
pages to rebuild, 2 a bad quote, file or sentence number (nothing written).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import re
import sys

import yaml

from cut_source import SourceError, load_settings, sentence_text

MARKER = "<!-- unfold: built by build_pages.py from x-unfold-quotes; do not edit by hand; sha256:{} -->"
MARKER_PATTERN = re.compile(r"^<!-- unfold: built by build_pages\.py from x-unfold-quotes; do not edit by hand; sha256:([0-9a-f]{64}) -->$")
RESERVED = ("index.md", "log.md")
# Leading Markdown marks of a source line: block quotes, list bullets, numbered items. Stripped from a quote so the page
# shows one clean block quote; the words are never touched (first pilot, 2026-12-03).
LEADING_MARKS = re.compile(r"^(?:>\s*|[-*+]\s+|\d+[.)]\s+)+")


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


def body_hash(rest: str) -> str:
    """Returns the sha256 of the body below the marker line, outer blank lines left out (as validate.py reads it)."""
    return hashlib.sha256((rest.strip() + "\n").encode("utf-8")).hexdigest()


def section_title(name: str) -> str:
    """Returns the heading of a body section: what-to-do -> What to do."""
    return name.replace("-", " ").capitalize()


def build_body(meta: dict, library: pathlib.Path, sections: list[str]) -> str:
    """Returns the body a v2 page should have; raises BuildError for a bad quote."""
    sources = {s.get("id"): s for s in meta.get("sources") or [] if isinstance(s, dict)}
    by_section: dict[str, list[str]] = {name: [] for name in sections}
    used: list[str] = []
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
        try:
            text = " ".join(clean(s) for s in sentence_text(library / str(quote["file"]), numbers_of(quote.get("sentences"))))
        except SourceError as error:
            raise BuildError(f"quote {number}: {error}") from error
        by_section[section].append(f"> {text}[^{source}]")
        if source not in used:
            used.append(source)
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


def run(bank: pathlib.Path, library: pathlib.Path, check: bool) -> tuple[list[str], list[str]]:
    """Builds (or checks) every v2 page; returns (pages changed or out of date, errors)."""
    sections = load_settings()["body_sections"]
    planned, errors = [], []
    for path in pages(bank):
        text = path.read_text(encoding="utf-8")
        top, meta, body = split_page(text)
        try:
            new_body = build_body(meta, library, sections)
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
    args = parser.parse_args(argv)
    changed, errors = run(args.bank, args.library, args.check)
    print(json.dumps({"pages": changed, "errors": errors, "check": args.check}, indent=1))
    if errors:
        return 2
    return 1 if args.check and changed else 0


if __name__ == "__main__":
    sys.exit(main())
