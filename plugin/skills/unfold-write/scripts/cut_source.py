#!/usr/bin/env python3
"""Cut a source into numbered sentences and pieces, the same way every time.

Step 2 of the v2 writing side (docs/design/design-v2.md): models read short
pieces, never a whole document, because accuracy falls when the needed text
sits in the middle of a long input (Liu et al. 2024). The cut is deterministic,
so a sentence number names the same sentence in every run and in every
reading record.

    python3 cut_source.py show <source> [--piece N]   # numbered sentences, as JSON
    python3 cut_source.py count <source>... [--confirmed]

`show` prints {"source", "pieces": [{"n", "first", "last", "words", "text"}]}; each
piece's text is its sentences, one per line, as "[12] The sentence.". `count`
prints the pieces and the model reads the topic will cost (two readers per
piece, plus the spot-check reads; also the worst case with `max_reruns` reruns, and how many
reads go to opus, the dearer model) and exits 1 when `reads` is above `read_ceiling` in plugin/settings.json,
unless the owner confirmed it (--confirmed). Sources are text files (.md, .txt);
a PDF is refused: use its extracted .txt.

Exit codes: 0 done, 1 over the ceiling without --confirmed, 2 a source that
cannot be read.
"""

from __future__ import annotations

import argparse
import json
import math
import pathlib
import re
import sys

SETTINGS = pathlib.Path(__file__).resolve().parents[3] / "settings.json"
TEXT_SUFFIXES = (".md", ".txt", ".markdown")
# The closing marks after . ! or ? (up to two, such as ." or .") stay with their sentence: a quote is copied word for word.
SENTENCE_END = re.compile(r"(?:(?<=[.!?])|(?<=[.!?][\"')\]])|(?<=[.!?][\"')\]]{2}))\s+(?=[\"'(\[]*[A-Z0-9])")
READERS = 2
LIST_NUMBER = re.compile(r"^(?:[>*+-]\s*)*\d+[.)]$")
BLOCK_START = re.compile(r"^(?:#{1,6}\s|[-*+]\s|\d+[.)]\s|\||```|~~~|<!--)")
STANDS_ALONE = re.compile(r"^(?:#{1,6}\s|\||<!--)")
FENCE = re.compile(r"^(?:```|~~~)")


class SourceError(Exception):
    """A source that cannot be cut."""


def load_settings() -> dict:
    """Returns plugin/settings.json."""
    return json.loads(SETTINGS.read_text(encoding="utf-8"))


def read_source(path: pathlib.Path) -> str:
    """Returns a text source's content; raises SourceError for a missing or non-text file."""
    if path.suffix.lower() not in TEXT_SUFFIXES:
        kinds = ", ".join(TEXT_SUFFIXES)
        raise SourceError(f"{path}: not a text file ({kinds}); use its extracted .txt")
    try:
        return path.read_text(encoding="utf-8", errors="replace")
    except OSError as error:
        raise SourceError(f"{path}: {error.strerror}") from error


def logical_lines(text: str) -> list[str]:
    """Joins hard-wrapped lines back into the paragraph, list item or quote they belong to.

    A source wrapped at a fixed width would otherwise cut one sentence into line-sized
    fragments, and a quote of a fragment reads as half a sentence (v2 pilot, 2026-12-03).
    A blank line, a heading, a list item, a table row, a code fence or a change into or
    out of a quote starts a new line; a heading, a table row and every line inside a
    code fence stay alone, so the join depends only on the text.
    """
    result: list[str] = []
    joinable = False
    quoted = False
    in_fence = False
    for raw in text.splitlines():
        line = raw.strip()
        if FENCE.match(line):
            in_fence = not in_fence
            result.append(line)
            joinable = False
            continue
        if not line or in_fence:
            if line:
                result.append(line)
            joinable = False
            continue
        is_quote = line.startswith(">")
        body = line.lstrip(">").strip() if is_quote else line
        if joinable and is_quote == quoted and body and not BLOCK_START.match(body):
            result[-1] = result[-1] + " " + body
            continue
        result.append(line)
        quoted = is_quote
        joinable = not STANDS_ALONE.match(body)
    return result


def sentences(text: str) -> list[str]:
    """Splits text into sentences: each logical line is split after . ! or ? followed by a capital or digit.

    Wrapped lines are first joined back (logical_lines); a heading, a list item or a
    table row stays one sentence of its own, and the split depends only on the text.
    """
    found = []
    for line in logical_lines(text):
        parts = [part.strip() for part in SENTENCE_END.split(line) if part.strip()]
        # A numbered list item ("8. Ask the person…") is one sentence, not "8." and the rest.
        while len(parts) > 1 and LIST_NUMBER.match(parts[0]):
            parts[:2] = [parts[0] + " " + parts[1]]
        found.extend(parts)
    return found


def pieces(all_sentences: list[str], piece_words: int) -> list[dict]:
    """Groups numbered sentences into pieces of about piece_words words; a piece never splits a sentence."""
    result = []
    current: list[int] = []
    words = 0
    for number, sentence in enumerate(all_sentences, start=1):
        count = len(sentence.split())
        if current and words + count > piece_words:
            result.append(current)
            current, words = [], 0
        current.append(number)
        words += count
    if current:
        result.append(current)
    return [{"n": index, "first": numbers[0], "last": numbers[-1],
             "words": sum(len(all_sentences[n - 1].split()) for n in numbers),
             "text": "\n".join(f"[{n}] {all_sentences[n - 1]}" for n in numbers)}
            for index, numbers in enumerate(result, start=1)]


def cut(path: pathlib.Path, piece_words: int) -> dict:
    """Returns the source's cut: its pieces, each with its first and last sentence number and its text."""
    return {"source": str(path), "pieces": pieces(sentences(read_source(path)), piece_words)}


def sentence_text(path: pathlib.Path, numbers: list[int]) -> list[str]:
    """Returns the sentences with these numbers, in order; raises SourceError for a number the source lacks."""
    all_sentences = sentences(read_source(path))
    missing = [n for n in numbers if not 1 <= n <= len(all_sentences)]
    if missing:
        raise SourceError(f"{path}: no sentence {missing[0]} (it has {len(all_sentences)})")
    return [all_sentences[n - 1] for n in numbers]


def main(argv: list[str] | None = None) -> int:
    """Runs show or count."""
    parser = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    commands = parser.add_subparsers(dest="command", required=True)
    show = commands.add_parser("show", help="print a source's numbered pieces")
    show.add_argument("source", type=pathlib.Path)
    show.add_argument("--piece", type=int, help="only this piece")
    count = commands.add_parser("count", help="print the pieces and reads of sources, against the ceiling")
    count.add_argument("sources", type=pathlib.Path, nargs="+")
    count.add_argument("--confirmed", action="store_true", help="the owner confirmed the cost")
    args = parser.parse_args(argv)
    settings = load_settings()
    try:
        if args.command == "show":
            result = cut(args.source, settings["piece_words"])
            if args.piece is not None:
                result["pieces"] = [p for p in result["pieces"] if p["n"] == args.piece]
                if not result["pieces"]:
                    raise SourceError(f"{args.source}: no piece {args.piece}")
            print(json.dumps(result, ensure_ascii=False, indent=1))
            return 0
        rows = [{"source": str(p), "pieces": len(cut(p, settings["piece_words"])["pieces"])} for p in args.sources]
    except SourceError as error:
        print(json.dumps({"error": str(error)}), file=sys.stderr)
        return 2
    total = sum(row["pieces"] for row in rows)
    spot = min(total, max(settings["spot_min"], math.ceil(total * settings["spot_share"])))
    reads = total * READERS + spot
    worst = reads + settings["max_reruns"] * total * READERS
    over = reads > settings["read_ceiling"] and not args.confirmed
    print(json.dumps({"sources": rows, "pieces": total, "reads": reads, "reader_reads": total * READERS,
                      "spot_reads": spot, "worst_case_reads": worst, "opus_reads": total,
                      "not_counted": "the claim check (one read per idea)",
                      "ceiling": settings["read_ceiling"], "confirmed": args.confirmed, "over_ceiling": over},
                     indent=1))
    return 1 if over else 0


if __name__ == "__main__":
    sys.exit(main())
