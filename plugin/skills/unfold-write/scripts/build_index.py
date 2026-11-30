#!/usr/bin/env python3
"""Rebuild every index.md in an Unfold bank from the frontmatter of its files.

The map an agent reads must match the files exactly, so code writes it, never
a model. For each folder that holds ideas, directly or below it, the script
writes an index.md with:

  * the folder's title and, below the root, its one-line purpose from
    topics.yaml at the bank root (`<folder path>: <purpose>`);
  * a "Topics" list of the subfolders, each with its purpose;
  * below the root, the ideas of the folder as `* [Title](path) - description`,
    grouped under one heading per type.

The root index.md is the map an agent always sees, so it lists topic folders
only, never ideas. An idea placed directly in the bank root is left off the
map; the script names it on stderr, and validate.py warns U204.

The root index.md keeps its frontmatter exactly as written. Running the script
twice gives the same files.

Usage:
    build_index.py BANK_ROOT

Exit status:
    0  the index files are up to date
    2  usage or setup problem, such as a root index.md without frontmatter
"""

from __future__ import annotations

import argparse
import dataclasses
import pathlib
import sys
import urllib.parse

try:
    import yaml
except ImportError:
    print("build_index.py needs PyYAML.", file=sys.stderr)
    sys.exit(2)

INDEX = "index.md"
LOG = "log.md"
TOPICS_FILE = "topics.yaml"
TOPICS_HEADING = "Topics"
BOM = "\ufeff"


class SetupError(Exception):
    """The bank cannot be indexed until a person fixes it."""


@dataclasses.dataclass(frozen=True)
class Idea:
    """One concept: the fields that its map entry shows."""

    path: pathlib.PurePosixPath  # Relative to the bank root.
    type: str
    title: str
    description: str


def split_frontmatter(text: str) -> tuple[str | None, str]:
    """Returns (the frontmatter block with its --- lines, the rest).

    The block is None when the text does not start with a --- line or the
    closing --- line is missing.
    """
    lines = text.splitlines(keepends=True)
    if not lines or lines[0].rstrip("\r\n") != "---":
        return None, text
    for index in range(1, len(lines)):
        if lines[index].rstrip("\r\n") == "---":
            block = "".join(lines[: index + 1])
            if not block.endswith("\n"):
                block += "\n"
            return block, "".join(lines[index + 1:])
    return None, text


def read_meta(block: str) -> dict:
    """Parses a frontmatter block. Returns {} when it is not a YAML mapping."""
    inner = "".join(block.splitlines(keepends=True)[1:-1])
    try:
        meta = yaml.safe_load(inner)
    except yaml.YAMLError:
        return {}
    return meta if isinstance(meta, dict) else {}


def one_line(value: object) -> str:
    """Joins a possibly multi-line value into one line of single spaces."""
    return " ".join(str(value).split()) if value is not None else ""


def folder_title(name: str) -> str:
    """Turns a folder name such as change-over-time into Change over time."""
    words = name.replace("-", " ").replace("_", " ").split()
    return " ".join(words).capitalize() if words else name


def link(path: pathlib.PurePosixPath) -> str:
    """Writes a relative link target, with spaces percent-encoded."""
    return urllib.parse.quote(path.as_posix(), safe="/")


def entry(title: str, target: pathlib.PurePosixPath, description: str) -> str:
    """Writes one map line: * [Title](path) - description."""
    line = f"* [{title}]({link(target)})"
    return f"{line} - {description}" if description else line


def hidden(rel: pathlib.PurePosixPath) -> bool:
    """Section 3.2: paths that start with a dot are not part of the bank."""
    return any(part.startswith(".") for part in rel.parts)


def find_ideas(root: pathlib.Path) -> list[Idea]:
    """Reads the frontmatter of every concept in the bank, sorted by path."""
    ideas = []
    for path in sorted(root.rglob("*.md")):
        rel = pathlib.PurePosixPath(path.relative_to(root).as_posix())
        if path.name in (INDEX, LOG) or hidden(rel):
            continue
        text = path.read_text(encoding="utf-8").lstrip(BOM)
        block, _ = split_frontmatter(text)
        meta = read_meta(block) if block else {}
        idea_type = meta.get("type")
        if not isinstance(idea_type, str) or not idea_type.strip():
            continue  # Not a concept; validate.py reports it as W120.
        title = one_line(meta.get("title")) or folder_title(path.stem)
        ideas.append(Idea(rel, idea_type.strip(), title, one_line(meta.get("description"))))
    return ideas


def read_topics(root: pathlib.Path) -> dict[str, str]:
    """Reads topics.yaml: folder path to one-line purpose. Missing file means none."""
    path = root / TOPICS_FILE
    if not path.is_file():
        return {}
    try:
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
    except yaml.YAMLError as exc:
        raise SetupError(f"{TOPICS_FILE} does not parse: {str(exc).splitlines()[0]}") from exc
    if data is None:
        return {}
    if not isinstance(data, dict):
        raise SetupError(f"{TOPICS_FILE} must map each folder path to its purpose")
    return {str(key).strip("/"): one_line(value) for key, value in data.items()}


def render(folder: pathlib.PurePosixPath, title: str, purpose: str,
           subfolders: list[pathlib.PurePosixPath], ideas: list[Idea],
           topics: dict[str, str]) -> str:
    """Writes the body of one index.md, without frontmatter."""
    parts = [f"# {title}\n"]
    if purpose:
        parts.append(f"{purpose}\n")
    if subfolders:
        lines = [
            entry(folder_title(sub.name), pathlib.PurePosixPath(sub.name, INDEX),
                  topics.get(sub.as_posix(), ""))
            for sub in subfolders
        ]
        parts.append(f"## {TOPICS_HEADING}\n\n" + "\n".join(lines) + "\n")
    for idea_type in sorted({i.type for i in ideas}, key=lambda t: (t.casefold(), t)):
        lines = [
            entry(i.title, i.path.relative_to(folder), i.description)
            for i in ideas if i.type == idea_type
        ]
        parts.append(f"## {idea_type}\n\n" + "\n".join(lines) + "\n")
    return "\n".join(parts)


def build(root: pathlib.Path) -> list[pathlib.Path]:
    """Rewrites every index.md of the bank. Returns the files that changed."""
    root_index = root / INDEX
    root_text = root_index.read_text(encoding="utf-8").lstrip(BOM) if root_index.is_file() else ""
    root_block, _ = split_frontmatter(root_text)
    if root_block is None:
        raise SetupError(
            f"{root_index} needs frontmatter with okf_version, title and description; "
            "write it first, then run this script")
    root_title = one_line(read_meta(root_block).get("title")) or folder_title(root.name)

    ideas = find_ideas(root)
    topics = read_topics(root)
    top = pathlib.PurePosixPath(".")
    folders = {top}
    for idea in ideas:
        folders.update(idea.path.parents)
    for name in sorted(set(topics) - {f.as_posix() for f in folders}):
        print(f"build_index.py: {TOPICS_FILE} names {name!r}, which holds no ideas", file=sys.stderr)

    changed = []
    for folder in sorted(folders):
        subfolders = sorted(f for f in folders if f != top and f.parent == folder)
        here = [i for i in ideas if i.path.parent == folder]
        if folder == top:
            for idea in here:
                print(f"build_index.py: move {idea.path.as_posix()!r} into a topic folder; "
                      "the root map lists topics only", file=sys.stderr)
            here = []
            text = root_block + "\n" + render(folder, root_title, "", subfolders, here, topics)
            target = root_index
        else:
            purpose = topics.get(folder.as_posix(), "")
            if not purpose:
                print(f"build_index.py: add a purpose for {folder.as_posix()!r} to {TOPICS_FILE}",
                      file=sys.stderr)
            text = render(folder, folder_title(folder.name), purpose, subfolders, here, topics)
            target = root / folder / INDEX
        if not target.is_file() or target.read_text(encoding="utf-8") != text:
            target.write_text(text, encoding="utf-8")
            changed.append(target)
    return changed


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Rebuild every index.md in an Unfold bank.")
    parser.add_argument("bank", type=pathlib.Path, help="bank root directory")
    args = parser.parse_args(argv)
    root = args.bank.resolve()
    if not root.is_dir():
        print(f"build_index.py: {args.bank} is not a directory", file=sys.stderr)
        return 2
    try:
        changed = build(root)
    except SetupError as exc:
        print(f"build_index.py: {exc}", file=sys.stderr)
        return 2
    for path in changed:
        print(f"wrote {path.relative_to(root).as_posix()}")
    print(f"{len(changed)} index files changed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
