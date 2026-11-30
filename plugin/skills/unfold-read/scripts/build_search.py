#!/usr/bin/env python3
"""Build the word-search index of an Unfold bank.

Search must find the one right idea among many without a model running at
search time (docs/decisions.md D10, D11). This script reads the frontmatter
of every idea once and writes one SQLite FTS5 file that search.py ranks with
BM25. For each idea it indexes the title, the description (the "Use when"
line), the questions in x-unfold-questions, and the tags, with the idea's
path. Files of the types in search_skipped_types (plugin/settings.json), the
saved sources (type: Reference), are left out, so search returns ideas and
case notes; a source is reached through the footnotes of the notes that cite
it (docs/decisions/finding/0022-search-ideas-not-sources.md).

The file sits at <bank-root>/.unfold-search.sqlite (the name comes from
plugin/settings.json). It starts with a dot, so OKF readers skip it. The file
also records what search.py needs to tell when the bank changed after the
build (docs/decisions/finding/0017-change-check-at-rebuild.md):

    watch   the modification times of the bank root and every topic folder,
            and the size and modification time of the root index.md and
            log.md: about a hundred statuses, read on every search (the
            cheap check). Adding, removing, or renaming an idea changes its
            folder's time; the writer's log entry changes log.md.
    files   the path, size, and modification time of every Markdown file,
            read only by search.py --full-check and validate.py (the full
            check), which also notice an idea edited in place.

Usage:
    build_search.py BANK_ROOT

Exit status:
    0  the index was written
    2  usage or setup problem
"""

from __future__ import annotations

import argparse
import json
import os
import pathlib
import sqlite3
import sys

from scan import as_list, as_tags, read_frontmatter

SETTINGS_FILE = pathlib.Path(__file__).resolve().parents[3] / "settings.json"
SKIPPED_NAMES = ("index.md", "log.md")
# The bank-root files the cheap check watches besides the folders.
WATCHED_FILES = ("index.md", "log.md")
# The watch row of the bank root itself.
ROOT_ROW = "."
# The indexed columns, in table order. Their weights come from settings.
COLUMNS = ("title", "description", "questions", "tags")


class SetupError(Exception):
    """The index cannot be built or read until a person fixes something."""


def load_settings() -> dict:
    """Reads plugin/settings.json, where every value the scripts need lives."""
    try:
        return json.loads(SETTINGS_FILE.read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        raise SetupError(f"cannot read {SETTINGS_FILE}: {error}") from error


def index_path(root: pathlib.Path, settings: dict) -> pathlib.Path:
    """Returns where the index file of a bank lives."""
    return root / settings["search_index_file"]


def markdown_files(root: pathlib.Path) -> list[pathlib.Path]:
    """Returns every Markdown file of the bank, sorted, without dot paths.

    Files that resolve outside the root, for example through a link, are
    left out, as scan.py does.
    """
    found = []
    for path in sorted(root.rglob("*.md")):
        rel = path.relative_to(root)
        if any(part.startswith(".") for part in rel.parts):
            continue
        try:
            path.resolve().relative_to(root)
        except ValueError:
            continue
        found.append(path)
    return found


def fingerprint(root: pathlib.Path) -> list[tuple[str, int, int]]:
    """Returns (path, size, mtime in ns) for every Markdown file of the bank."""
    rows = []
    for path in markdown_files(root):
        stat = path.stat()
        rows.append((path.relative_to(root).as_posix(), stat.st_size, stat.st_mtime_ns))
    return rows


def topic_folders(root: pathlib.Path) -> list[pathlib.Path]:
    """Returns the bank root and every folder below it, sorted, without dot paths or links."""
    found = [root]
    for current, names, _ in os.walk(root):
        names[:] = sorted(n for n in names if not n.startswith(".")
                          and not os.path.islink(os.path.join(current, n)))
        found.extend(pathlib.Path(current) / n for n in names)
    return sorted(found)


def watch_row(root: pathlib.Path, rel: str) -> tuple[str, int | None, int | None]:
    """Returns (path, size, mtime in ns) of one watched path; size is None for a folder.

    A watched file that does not exist gives (path, None, None), so creating
    it later counts as a change.
    """
    path = root if rel == ROOT_ROW else root / rel
    try:
        stat = path.stat()
    except OSError:
        return (rel, None, None)
    return (rel, None if path.is_dir() else stat.st_size, stat.st_mtime_ns)


def watch_list(root: pathlib.Path) -> list[tuple[str, int | None, int | None]]:
    """Returns the watch rows of a bank: its folders, then the root index.md and log.md."""
    rels = [ROOT_ROW if folder == root else folder.relative_to(root).as_posix()
            for folder in topic_folders(root)]
    return [watch_row(root, rel) for rel in rels + list(WATCHED_FILES)]


def one_line(value: object) -> str:
    """Joins a possibly multi-line value into one line of single spaces."""
    return " ".join(str(value).split()) if value is not None else ""


def idea_rows(root: pathlib.Path, settings: dict) -> list[tuple[str, str, str, str, str]]:
    """Returns (path, title, description, questions, tags) for every idea.

    An idea is a Markdown file whose frontmatter has a non-empty type, other
    than index.md and log.md. Files whose type is in the setting
    search_skipped_types, such as saved sources, are not ideas here.
    """
    skipped_types = set(settings["search_skipped_types"])
    rows = []
    for path in markdown_files(root):
        if path.name in SKIPPED_NAMES:
            continue
        meta, problem = read_frontmatter(path)
        idea_type = meta.get("type")
        if problem or not isinstance(idea_type, str) or not idea_type.strip():
            continue
        if idea_type.strip() in skipped_types:
            continue
        title = meta.get("title") or path.stem.replace("-", " ").replace("_", " ")
        questions = "\n".join(one_line(q) for q in as_list(meta.get("x-unfold-questions")))
        rows.append((
            path.relative_to(root).as_posix(),
            one_line(title),
            one_line(meta.get("description")),
            questions,
            " ".join(as_tags(meta.get("tags"))),
        ))
    return rows


def fill(connection: sqlite3.Connection, settings: dict,
         ideas: list[tuple[str, str, str, str, str]], files: list[tuple[str, int, int]],
         watched: list[tuple[str, int | None, int | None]] = ()) -> None:
    """Creates the index tables in an empty database and writes the rows.

    roundtrip.py also calls this, on a database in memory, with no files.
    """
    tokenizer = settings["search_tokenizer"].replace("'", "''")
    connection.execute(
        f"CREATE VIRTUAL TABLE ideas USING fts5(path UNINDEXED, {', '.join(COLUMNS)}, "
        f"tokenize = '{tokenizer}')")
    connection.execute(
        "CREATE TABLE files (path TEXT PRIMARY KEY, size INTEGER, mtime_ns INTEGER)")
    connection.executemany("INSERT INTO ideas VALUES (?, ?, ?, ?, ?)", ideas)
    connection.execute(
        "CREATE TABLE watch (path TEXT PRIMARY KEY, size INTEGER, mtime_ns INTEGER)")
    connection.executemany("INSERT INTO files VALUES (?, ?, ?)", files)
    connection.executemany("INSERT INTO watch VALUES (?, ?, ?)", watched)
    connection.commit()


def record_root_time(target: pathlib.Path, root: pathlib.Path) -> None:
    """Records the bank root's modification time after the index file was moved into it.

    Writing the index into the root changes the root's time, so the time is
    read after the move. The update runs with no journal file, so it does not
    change the root's time again.
    """
    connection = sqlite3.connect(target)
    try:
        connection.execute("PRAGMA journal_mode = OFF")
        connection.execute("UPDATE watch SET mtime_ns = ? WHERE path = ?",
                           (root.stat().st_mtime_ns, ROOT_ROW))
        connection.commit()
    finally:
        connection.close()


def build(root: pathlib.Path, settings: dict) -> int:
    """Writes the index file of a bank and returns the number of ideas in it.

    The file is written beside the old one and then moved over it, so a
    search never reads a half-written index.
    """
    target = index_path(root, settings)
    temporary = target.with_name(target.name + ".tmp")
    if temporary.exists():
        temporary.unlink()
    ideas = idea_rows(root, settings)
    files = fingerprint(root)
    watched = watch_list(root)
    connection = sqlite3.connect(temporary)
    try:
        fill(connection, settings, ideas, files, watched)
    except sqlite3.Error as error:
        connection.close()
        temporary.unlink()
        raise SetupError(f"cannot build the index: {error}") from error
    connection.close()
    os.replace(temporary, target)
    try:
        record_root_time(target, root)
    except sqlite3.Error as error:
        raise SetupError(f"cannot record the bank root's time in the index: {error}") from error
    return len(ideas)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Build the word-search index of an Unfold bank.")
    parser.add_argument("bank", type=pathlib.Path, help="bank root directory")
    args = parser.parse_args(argv)
    root = args.bank.resolve()
    if not root.is_dir():
        print(f"build_search.py: {args.bank} is not a directory", file=sys.stderr)
        return 2
    try:
        settings = load_settings()
        count = build(root, settings)
    except SetupError as error:
        print(f"build_search.py: {error}", file=sys.stderr)
        return 2
    print(f"Indexed {count} ideas into {index_path(root, settings)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
