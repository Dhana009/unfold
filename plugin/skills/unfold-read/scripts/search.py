#!/usr/bin/env python3
"""Find the ideas of an Unfold bank that match a few words, best first.

Search runs on the index that build_search.py wrote, with SQLite FTS5 and its
BM25 ranking; no model runs (docs/decisions.md D10, D11). An idea matches
when any of the words is in its title, description, questions, or tags.
Title and questions weigh more than the rest; the weights and the number of
lines come from plugin/settings.json.

Each line is one idea:

    <idea path> | <title> | <description>

Nothing is printed when nothing matches. Punctuation and quotes in the words
are ignored, so any text is a safe query. When the bank changed after the
last build, a warning goes to stderr and the results come from the old index.

Every search runs the cheap change check: it reads the statuses of the bank
root, the topic folders, the root index.md, and log.md, about a hundred
files, so a search stays under a second at 1 lakh ideas. It notices an idea
added, removed, or renamed, a new topic folder, and a log entry. An idea
edited in place, with no log entry, is noticed only by --full-check, which
reads the status of every Markdown file, as validate.py and the writer's
rebuild do (docs/decisions/finding/0017-change-check-at-rebuild.md).

Usage:
    search.py BANK_ROOT "WORDS" [--full-check]

Exit status:
    0  the search ran, with or without results
    2  usage or setup problem, such as a bank with no index yet
"""

from __future__ import annotations

import argparse
import pathlib
import re
import sqlite3
import sys

from build_search import COLUMNS, SetupError, fingerprint, index_path, load_settings, watch_row

WORD_RE = re.compile(r"\w+")


def match_expression(words: str) -> str:
    """Turns free text into an FTS5 query that matches any of its words.

    Each word is quoted, so FTS5 operators and punctuation in the text are
    read as plain words. Returns "" when the text has no words.
    """
    terms = []
    for word in WORD_RE.findall(words.casefold()):
        term = '"' + word.replace('"', '""') + '"'
        if term not in terms:
            terms.append(term)
    return " OR ".join(terms)


def bank_changed(root: pathlib.Path, connection: sqlite3.Connection) -> bool:
    """Says whether a watched folder or file changed since the build (the cheap check).

    An index built before the watch table existed counts as changed, so the
    reader is told to rebuild it.
    """
    try:
        recorded = connection.execute("SELECT path, size, mtime_ns FROM watch").fetchall()
    except sqlite3.OperationalError:
        return True
    return any(tuple(row) != watch_row(root, row[0]) for row in recorded)


def bank_changed_full(root: pathlib.Path, connection: sqlite3.Connection) -> bool:
    """Says whether any Markdown file was added, removed, or changed since the build (the full check)."""
    recorded = connection.execute("SELECT path, size, mtime_ns FROM files ORDER BY path").fetchall()
    return [tuple(row) for row in recorded] != fingerprint(root)


def index_needs_build(root: pathlib.Path, settings: dict) -> bool:
    """Says whether the bank's index is missing, unreadable, or stale by the cheap check."""
    path = index_path(root, settings)
    if not path.is_file():
        return True
    connection = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
    try:
        return bank_changed(root, connection)
    except sqlite3.Error:
        return True
    finally:
        connection.close()


def rank_scored(connection: sqlite3.Connection, words: str, settings: dict,
                limit: int) -> list[tuple[str, str, str, float]]:
    """Returns at most limit ideas as (path, title, description, score), best first.

    A lower score is a better match (BM25 in FTS5). The prompt hook,
    search_on_prompt.py, merges the ideas of several banks by this score.
    """
    expression = match_expression(words)
    if not expression:
        return []
    weights = settings["search_weights"]
    # bm25() takes one weight per column, the unindexed path column included.
    weight_list = ", ".join(["0.0"] + [str(float(weights[column])) for column in COLUMNS])
    rows = connection.execute(
        f"SELECT path, title, description, bm25(ideas, {weight_list}) AS score "
        "FROM ideas WHERE ideas MATCH ? ORDER BY score, path LIMIT ?",
        (expression, int(limit))).fetchall()
    return [(row[0], row[1], row[2], float(row[3])) for row in rows]


def rank(connection: sqlite3.Connection, words: str, settings: dict,
         limit: int) -> list[tuple[str, str, str]]:
    """Returns at most limit ideas as (path, title, description), best first.

    roundtrip.py also calls this, on its own database in memory.
    """
    return [row[:3] for row in rank_scored(connection, words, settings, limit)]


def search_scored(root: pathlib.Path, words: str, settings: dict, limit: int,
                  full_check: bool = False) -> tuple[list[tuple[str, str, str, float]], bool]:
    """Returns (at most limit ideas as (path, title, description, score), whether the index is stale).

    The staleness comes from the cheap check, or from the full check when
    full_check is true.
    """
    path = index_path(root, settings)
    if not path.is_file():
        raise SetupError(f"no search index at {path}; run build_search.py {root} first")
    connection = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
    try:
        stale = bank_changed_full(root, connection) if full_check else bank_changed(root, connection)
        results = rank_scored(connection, words, settings, limit)
    except sqlite3.Error as error:
        raise SetupError(f"cannot read the index {path}: {error}") from error
    finally:
        connection.close()
    return results, stale


def search(root: pathlib.Path, words: str, settings: dict,
           full_check: bool = False) -> tuple[list[tuple[str, str, str]], bool]:
    """Returns (the best ideas as (path, title, description), whether the index is stale)."""
    results, stale = search_scored(root, words, settings, int(settings["search_top_n"]), full_check)
    return [row[:3] for row in results], stale


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Find the ideas of an Unfold bank that match a few words.")
    parser.add_argument("bank", type=pathlib.Path, help="bank root directory")
    parser.add_argument("words", help="what you need, in a few words")
    parser.add_argument("--full-check", action="store_true",
                        help="check every Markdown file for changes since the build, which also notices "
                             "an idea edited in place (slow on a large bank)")
    args = parser.parse_args(argv)
    root = args.bank.resolve()
    if not root.is_dir():
        print(f"search.py: {args.bank} is not a directory", file=sys.stderr)
        return 2
    try:
        results, stale = search(root, args.words, load_settings(), args.full_check)
    except SetupError as error:
        print(f"search.py: {error}", file=sys.stderr)
        return 2
    if stale:
        print(f"search.py: warning: the bank changed since the index was built, so results may be out of date; "
              f"run build_search.py {root}", file=sys.stderr)
    for path, title, description in results:
        print(f"{path} | {title} | {description}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
