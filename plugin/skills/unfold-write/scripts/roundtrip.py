#!/usr/bin/env python3
"""Check that each idea's questions find that idea again (the round trip).

A question that cannot find the idea it was written from adds words that
point search at the wrong file (docs/decisions.md D12, D13; Doc2Query--,
Re-Invoke in docs/research.md). This script searches the bank with every
question in every idea's x-unfold-questions, using the reader's word search
(unfold-read/scripts/build_search.py and search.py). A question passes when
its own idea ranks in the top K. K comes from plugin/settings.json
(roundtrip_top_k); --top-k overrides it.

Each question is searched with that one question left out of its idea's
index row, so a question cannot pass on its own words alone. The index for
this lives in memory.

Report mode, the default, lists each failing question with its idea and the
rank its idea reached, or "not found". It changes no file.

With --drop, the script deletes failing questions from the frontmatter, one
at a time and worst first, checking again after each, until none fails.
It deletes only the lines of those questions; every other byte of each file
stays as it was. Then it rebuilds the bank's search index.

Usage:
    roundtrip.py BANK_ROOT [--top-k N] [--drop]

Exit status:
    0  every question finds its idea (report mode), or --drop removed every
       failing question
    1  at least one question fails (report mode), or --drop could not find
       the line of a failing question
    2  usage or setup problem
"""

from __future__ import annotations

import argparse
import dataclasses
import pathlib
import re
import sqlite3
import sys

import yaml

READ_SCRIPTS = pathlib.Path(__file__).resolve().parents[2] / "unfold-read" / "scripts"
sys.path.insert(0, str(READ_SCRIPTS))

# pylint: disable=wrong-import-position
from build_search import SetupError, build, fill, idea_rows, load_settings, one_line  # noqa: E402
from search import rank  # noqa: E402

QUESTIONS_KEY = "x-unfold-questions"
MIN_QUESTIONS = 8
KEY_LINE_RE = re.compile(r"^x-unfold-questions:\s*$")
ITEM_RE = re.compile(r"^(\s*)- ")


@dataclasses.dataclass(frozen=True)
class Failure:
    """One question whose idea did not rank in the top K."""

    idea: str
    question: str
    rank: int | None  # None: the search did not return the idea at all.


def check(root: pathlib.Path, settings: dict, top_k: int) -> tuple[list[Failure], dict[str, int]]:
    """Searches with every question and returns (the failures, questions per idea).

    Each question is searched with that question left out of its idea's
    index row. Otherwise every question would find its own idea through its
    own words, and a question with no useful word would still pass. The
    index is built in memory, so this function writes nothing.
    """
    ideas = idea_rows(root, settings)
    counts = {}
    failures = []
    connection = sqlite3.connect(":memory:")
    try:
        fill(connection, settings, ideas, [])
        # Ask for every idea, so the report can say where a failing idea ranked.
        limit = max(len(ideas), 1)
        for path, _, _, questions, _ in ideas:
            listed = questions.split("\n") if questions else []
            counts[path] = len(listed)
            rowid = connection.execute("SELECT rowid FROM ideas WHERE path = ?", (path,)).fetchone()[0]
            for index, question in enumerate(listed):
                others = "\n".join(listed[:index] + listed[index + 1:])
                connection.execute("UPDATE ideas SET questions = ? WHERE rowid = ?", (others, rowid))
                ranked = [result[0] for result in rank(connection, question, settings, limit)]
                place = ranked.index(path) + 1 if path in ranked else None
                if place is None or place > top_k:
                    failures.append(Failure(path, question, place))
            connection.execute("UPDATE ideas SET questions = ? WHERE rowid = ?", (questions, rowid))
    except sqlite3.Error as error:
        raise SetupError(f"cannot search the questions: {error}") from error
    finally:
        connection.close()
    return failures, counts


def question_items(lines: list[str]) -> list[tuple[int, int, str]]:
    """Finds the block-list items of x-unfold-questions in a file's lines.

    Returns (first line, end line, the question as one line) for each item.
    An item runs from its "- " line to the next item or the next line that
    is not indented deeper than the key. Returns [] when the frontmatter has
    no block list under the key, for example a flow list [a, b].
    """
    if not lines or lines[0].rstrip("\r\n") != "---":
        return []
    end = next((i for i in range(1, len(lines)) if lines[i].rstrip("\r\n") == "---"), None)
    if end is None:
        return []
    start = next((i for i in range(1, end) if KEY_LINE_RE.match(lines[i].rstrip("\r\n"))), None)
    if start is None:
        return []
    items = []
    current = None
    for i in range(start + 1, end):
        text = lines[i].rstrip("\r\n")
        item = ITEM_RE.match(text)
        if item:
            if current is not None:
                items.append(current)
            current = [i, i + 1]
        elif text.strip() and (text.startswith((" ", "\t")) and current is not None):
            current[1] = i + 1
        else:
            break
    if current is not None:
        items.append(current)
    found = []
    for first, stop in items:
        try:
            value = yaml.safe_load("".join(lines[first:stop]))
        except yaml.YAMLError:
            continue
        if isinstance(value, list) and len(value) == 1:
            found.append((first, stop, one_line(value[0])))
    return found


def drop_questions(path: pathlib.Path, questions: set[str]) -> int:
    """Deletes the lines of the given questions from one idea file.

    Every other byte of the file stays the same. Returns how many questions
    were deleted.
    """
    raw = path.read_bytes()
    lines = raw.decode("utf-8").splitlines(keepends=True)
    doomed = [(first, stop) for first, stop, text in question_items(lines) if text in questions]
    if not doomed:
        return 0
    for first, stop in reversed(doomed):
        del lines[first:stop]
    path.write_bytes("".join(lines).encode("utf-8"))
    return len(doomed)


def worst_first(failure: Failure) -> tuple[int, int]:
    """Sort key: questions that find nothing first, then the lowest ranks."""
    return (0, 0) if failure.rank is None else (1, -failure.rank)


def drop_until_clean(root: pathlib.Path, settings: dict, top_k: int,
                     failures: list[Failure]) -> tuple[list[Failure], list[Failure]]:
    """Drops failing questions one at a time, worst first, until none fails.

    One at a time, because a question about another idea also pulls that
    idea's own questions away from it: once the bad question is gone, they
    pass again and are kept. Each drop is checked again on the new bank.
    Returns (the dropped questions, the failing questions whose line could
    not be found, for example in a flow list).
    """
    dropped: list[Failure] = []
    stuck: list[Failure] = []
    while True:
        left = [f for f in failures if (f.idea, f.question) not in {(s.idea, s.question) for s in stuck}]
        if not left:
            return dropped, stuck
        worst = sorted(left, key=worst_first)[0]
        if drop_questions(root / worst.idea, {worst.question}):
            dropped.append(worst)
        else:
            stuck.append(worst)
        failures, _ = check(root, settings, top_k)


def describe(failure: Failure) -> str:
    """Returns the report line of one failing question."""
    where = "not found" if failure.rank is None else f"ranked {failure.rank}"
    return f"{failure.idea} | {where} | {failure.question}"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check that each idea's questions find that idea again.")
    parser.add_argument("bank", type=pathlib.Path, help="bank root directory")
    parser.add_argument("--top-k", type=int, help="a question passes when its idea ranks this high or better")
    parser.add_argument("--drop", action="store_true", help="delete the failing questions, then rebuild the index")
    args = parser.parse_args(argv)
    root = args.bank.resolve()
    if not root.is_dir():
        print(f"roundtrip.py: {args.bank} is not a directory", file=sys.stderr)
        return 2
    try:
        settings = load_settings()
        top_k = args.top_k if args.top_k is not None else int(settings["roundtrip_top_k"])
        if top_k < 1:
            print("roundtrip.py: --top-k must be 1 or more", file=sys.stderr)
            return 2
        failures, counts = check(root, settings, top_k)
    except (SetupError, KeyError, ValueError) as error:
        print(f"roundtrip.py: {error}", file=sys.stderr)
        return 2

    total = sum(counts.values())
    if not args.drop:
        for failure in failures:
            print(describe(failure))
        print(f"{total - len(failures)} of {total} questions find their idea in the top {top_k}.")
        return 1 if failures else 0

    try:
        dropped, stuck = drop_until_clean(root, settings, top_k, failures)
        build(root, settings)
    except (SetupError, OSError) as error:
        print(f"roundtrip.py: {error}", file=sys.stderr)
        return 2
    for failure in dropped:
        print(f"dropped: {describe(failure)}")
    for failure in stuck:
        print(f"roundtrip.py: could not find the line of {failure.idea} | {failure.question}; edit it by hand",
              file=sys.stderr)
    for idea in sorted({failure.idea for failure in dropped}):
        left = counts[idea] - sum(1 for failure in dropped if failure.idea == idea)
        if left < MIN_QUESTIONS:
            print(f"roundtrip.py: {idea} now has {left} questions; write more to reach {MIN_QUESTIONS}",
                  file=sys.stderr)
    print(f"Dropped {len(dropped)} of {total} questions; the search index is rebuilt.")
    return 1 if stuck else 0

if __name__ == "__main__":
    sys.exit(main())
