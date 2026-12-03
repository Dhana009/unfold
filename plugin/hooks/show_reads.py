#!/usr/bin/env python3
"""Show the person a status line each time the agent opens a bank page or searches a bank.

Decision 0030 ("Show what Unfold read"): the person sees, every time, that the
agent used the bank, whatever the agent remembers to say. Claude Code runs this
script as a PostToolUse hook on Read and Bash (hooks/hooks.json). It reads the
hook's JSON on stdin and prints one line for the person, as
{"systemMessage": "..."}:

    Unfold · read: <bank folder>/<path>, <title>      a Read of a page inside a configured bank
    Unfold · read: <bank folder>/<path>, <title>      a Bash cat, head, tail, sed, less or bat of such a page
    Unfold · searched: <words>                         a Bash run of unfold-read's search.py or scan.py

The banks are the ones search_on_prompt.py finds (repository and system scope).
The showReads switch in the plugin's userConfig turns it off. Anything else,
bad input or a failure prints nothing: the hook never blocks a tool, and
always exits 0. No model and no network.
"""

from __future__ import annotations

import json
import pathlib
import re
import shlex
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

from search_on_prompt import find_banks, option  # noqa: E402  pylint: disable=wrong-import-position

SEARCH_SCRIPTS = ("search.py", "scan.py")
# Shell commands that show a file's text: an agent opening a page with one of them has read it (v2.4 pilot, 2026-12-03).
READERS = ("cat", "head", "tail", "sed", "less", "more", "bat")
RESERVED = ("index.md", "log.md")


def page_title(path: pathlib.Path) -> str:
    """Returns the title in a page's top block, or "" when it has none."""
    try:
        text = path.read_text(encoding="utf-8")
    except OSError:
        return ""
    if not text.startswith("---\n"):
        return ""
    for line in text[4:text.find("\n---", 4)].splitlines():
        if line.startswith("title:"):
            return line.split(":", 1)[1].strip().strip("\"'")
    return ""


def read_line(file_path: object, cwd: object) -> str:
    """Returns the status line for a Read, or "" when the file is not a page of a configured bank."""
    if not isinstance(file_path, str) or not file_path.endswith(".md"):
        return ""
    path = pathlib.Path(file_path).expanduser()
    if not path.is_absolute() and isinstance(cwd, str):
        path = pathlib.Path(cwd) / path
    path = path.resolve()
    for bank in find_banks(cwd if isinstance(cwd, str) else None):
        if path.is_relative_to(bank):
            relative = path.relative_to(bank)
            title = page_title(path)
            where = f"{bank.name}/{relative}"
            if path.name in RESERVED:
                return f"Unfold · read: {where} (map)" if path.name == "index.md" else f"Unfold · read: {where}"
            return f"Unfold · read: {where}" + (f", {title}" if title else "")
    return ""


def search_line(command: object) -> str:
    """Returns the status line for a Bash run of unfold-read's search.py or scan.py, else ""."""
    if not isinstance(command, str):
        return ""
    try:
        words = shlex.split(command)
    except ValueError:
        return ""
    for index, word in enumerate(words):
        name = pathlib.PurePath(word).name
        if name in SEARCH_SCRIPTS and "unfold-read" in word:
            rest = [w for w in words[index + 1:] if not w.startswith("-") and "/" not in w]
            return "Unfold · searched: " + (" ".join(rest) if rest else name)
    return ""


def bash_read_line(command: object, cwd: object) -> str:
    """Returns the status line for a Bash command that shows bank pages (cat, head…), else ""."""
    if not isinstance(command, str):
        return ""
    try:
        words = shlex.split(command, comments=False)
    except ValueError:
        return ""
    # Only a plain command (cat, head…) counts: no pipe, redirect, list or substitution, no -i, no glob.
    if not words or pathlib.PurePath(words[0]).name not in READERS or re.search(r"[|;&<>`$]|\n", command):
        return ""
    if words[0] == "sed" and any(w.startswith("-") and not w.startswith("--") and "i" in w for w in words[1:]):
        return ""  # sed -i edits the page, it does not read it
    base = pathlib.Path(cwd) if isinstance(cwd, str) else pathlib.Path()
    files = [w for w in words[1:] if w.endswith(".md") and (base / pathlib.Path(w).expanduser()).is_file()]
    found = [line[len("Unfold · read: "):] for line in (read_line(w, cwd) for w in files) if line]
    return "Unfold · read: " + "; ".join(found) if found else ""


def status_for(event: dict) -> str:
    """Returns the person's status line for one PostToolUse event, or ""."""
    if not option("showReads"):
        return ""
    tool_input = event.get("tool_input") if isinstance(event.get("tool_input"), dict) else {}
    if event.get("tool_name") == "Read":
        return read_line(tool_input.get("file_path"), event.get("cwd"))
    if event.get("tool_name") == "Bash":
        return search_line(tool_input.get("command")) or bash_read_line(tool_input.get("command"), event.get("cwd"))
    return ""


def main() -> int:
    """Prints the status line, if any; always returns 0."""
    try:
        event = json.loads(sys.stdin.read())
        line = status_for(event) if isinstance(event, dict) else ""
    except Exception:  # pylint: disable=broad-exception-caught
        # A status line must never stop a tool.
        return 0
    if line:
        print(json.dumps({"systemMessage": line}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
