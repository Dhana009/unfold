#!/usr/bin/env python3
"""Search the Unfold banks with every message and add the best ideas to the agent's context.

Agents left to choose skip the docs about half the time, so code starts the
search instead (docs/decisions/finding/0015-code-starts-search.md). Claude
Code runs this script as a UserPromptSubmit hook (hooks/hooks.json). It reads
the hook's JSON on stdin, searches every configured bank with the prompt, and
prints the best ideas as additional context:

    {"hookSpecificOutput": {"hookEventName": "UserPromptSubmit",
                            "additionalContext": "<header>\n<bank>/<idea path> | <title> | <description>\n..."}}

When second-nature is on too, it gives the agent one list of memory and
Unfold's ideas, so this hook stays quiet: it prints nothing when
second-nature's note for the session, second-nature.json in the folder
notes_folder.py names, exists (second-nature's decision 0037, session notes and
rank merge; session_note.py leaves Unfold's note). second-nature then runs

    search_on_prompt.py --ranked    ->    {"lines": ["<bank>/<idea path> | <title> | <description>", ...],
                                           "hint": "<missing or stale index hint, or empty>"}

with the same hook JSON on stdin. --ranked ignores the quiet check and the
searchEachMessage switch (second-nature reads that from Unfold's note), and
gives the same lines as the plain run, best first: both come from
ranked_ideas(), the one home for Unfold's choice of ideas.

The banks come from two files, each {"banks": ["<bank root>", ...]}, and both
apply (docs/decisions/store-and-build/0006-two-scopes.md):

    <cwd>/.claude/unfold.json     repository scope
    ~/.claude/unfold.json         system scope

A relative bank root is read from the folder that holds .claude/. UNFOLD_SYSTEM_CONFIG, when set,
names another system-scope file, and an empty value leaves the system scope out: the agent test
sets it so the owner's own banks cannot leak into a trial (v2.4 pilot, 2026-12-03).

Two settings come from the plugin's userConfig (.claude-plugin/plugin.json),
set in /config or on the plugboard panel; Claude Code passes a stored value as
CLAUDE_PLUGIN_OPTION_<NAME>, and the manifest's default applies otherwise
(docs/decisions/store-and-build/0026-hook-settings-in-userconfig.md):

    searchEachMessage   false turns the search off: the hook prints nothing
    ideasPerMessage     the most idea lines added to one message
    showReads           true (the default) also shows the person one status line,
                        "Unfold · added N ideas: <titles>" (decision 0030)

The plain hook never blocks the prompt: it always exits 0. --ranked exits 1
with one stderr line when the search itself fails, which second-nature reports. No banks, no matches, or
bad input print nothing. A missing or stale index adds one short hint line.
Staleness comes from search.py's cheap check only (the folders and log.md,
not every file), so the hook stays under a second at 1 lakh ideas
(docs/decisions/finding/0017-change-check-at-rebuild.md).
No model and no network; the search is search.py's SQLite FTS5 ranking.
"""

from __future__ import annotations

import json
import os
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "skills" / "unfold-read" / "scripts"))

from build_search import SetupError, load_settings  # noqa: E402  pylint: disable=wrong-import-position
from search import search_scored  # noqa: E402  pylint: disable=wrong-import-position
from notes_folder import notes_folder  # noqa: E402  pylint: disable=wrong-import-position

CONFIG_NAME = pathlib.Path(".claude") / "unfold.json"
SYSTEM_CONFIG_ENV = "UNFOLD_SYSTEM_CONFIG"
MANIFEST = pathlib.Path(__file__).resolve().parents[1] / ".claude-plugin" / "plugin.json"
OPTION_PREFIX = "CLAUDE_PLUGIN_OPTION_"
HEADER = "Possibly relevant ideas from the Unfold bank; open the file before acting:"
EVENT = "UserPromptSubmit"
BUILD_HINT = "the search index is missing or out of date; run build_search.py on "
SECOND_NATURE_NOTE = "second-nature.json"
RANKED_FLAG = "--ranked"


def option(name: str) -> bool | int:
    """Returns one userConfig value: the one Claude Code passes, else the manifest's default.

    A value that cannot be read (not true or false, not a whole number above 0)
    counts as unset, so a bad value never turns the search off by accident.
    """
    default = json.loads(MANIFEST.read_text(encoding="utf-8"))["userConfig"][name]["default"]
    raw = os.environ.get(OPTION_PREFIX + name.upper())
    if raw is None:
        return default
    text = raw.strip().lower()
    if isinstance(default, bool):
        return {"true": True, "false": False}.get(text, default)
    try:
        number = int(float(text))
    except ValueError:
        return default
    return number if number > 0 else default


def config_banks(config: pathlib.Path) -> list[pathlib.Path]:
    """Returns the bank roots that one unfold.json lists; [] when the file is missing or malformed."""
    try:
        data = json.loads(config.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return []
    banks = data.get("banks") if isinstance(data, dict) else None
    if not isinstance(banks, list):
        return []
    base = config.parent.parent
    roots = []
    for entry in banks:
        if isinstance(entry, str) and entry.strip():
            roots.append(base / pathlib.Path(entry.strip()).expanduser())
    return roots


def find_banks(cwd: str | None) -> list[pathlib.Path]:
    """Returns the bank roots of the repository and system scopes, each once, repository first."""
    configs = []
    if cwd:
        configs.append(pathlib.Path(cwd) / CONFIG_NAME)
    system = os.environ.get(SYSTEM_CONFIG_ENV)
    if system is None:
        configs.append(pathlib.Path.home() / CONFIG_NAME)
    elif system.strip():
        configs.append(pathlib.Path(system).expanduser())
    seen = set()
    roots = []
    for config in configs:
        for root in config_banks(config):
            resolved = root.resolve()
            if resolved not in seen and resolved.is_dir():
                seen.add(resolved)
                roots.append(resolved)
    return roots


def search_banks(banks: list[pathlib.Path], prompt: str, settings: dict,
                 limit: int) -> tuple[list[str], list[pathlib.Path]]:
    """Returns (at most limit idea lines over all banks, the banks whose index is missing or stale)."""
    found = []
    needs_build = []
    for bank in banks:
        try:
            results, stale = search_scored(bank, prompt, settings, limit, full_check=False)
        except SetupError:
            needs_build.append(bank)
            continue
        if stale:
            needs_build.append(bank)
        for path, title, description, score in results:
            found.append((score, str(bank), path, title, description))
    found.sort(key=lambda row: (row[0], row[1], row[2]))
    lines = [f"{bank}/{path} | {title} | {description}" for _, bank, path, title, description in found[:limit]]
    return lines, needs_build


def ranked_ideas(prompt: object, cwd: object) -> tuple[list[str], str]:
    """Returns (Unfold's idea lines for one prompt, best first, at most ideasPerMessage; the index hint or "").

    The hint names the banks whose index is missing or stale, without the
    "Unfold: " prefix each caller adds in its own way.
    """
    if not isinstance(prompt, str) or not prompt.strip():
        return [], ""
    banks = find_banks(cwd if isinstance(cwd, str) else None)
    if not banks:
        return [], ""
    lines, needs_build = search_banks(banks, prompt, load_settings(), int(option("ideasPerMessage")))
    hint = BUILD_HINT + " ".join(str(bank) for bank in needs_build) if needs_build else ""
    return lines, hint


def second_nature_is_on(event: dict) -> bool:
    """Returns True when second-nature left its note for this event's session, so it searches for both."""
    folder = notes_folder(event.get("session_id"))
    return folder is not None and (folder / SECOND_NATURE_NOTE).is_file()


def status_line(lines: list[str]) -> str:
    """Returns the person's status line for the ideas added, or "" when showReads is off or none were added.

    Decision 0030: the person sees, every time, that Unfold was used. Each idea
    line is "<bank>/<path> | <title> | <description>"; the status names titles.
    """
    if not lines or not option("showReads"):
        return ""
    titles = [line.split(" | ")[1] if line.count(" | ") >= 2 else line for line in lines]
    plural = "" if len(lines) == 1 else "s"
    return f"Unfold · added {len(lines)} idea{plural}: " + ", ".join(titles)


def context_for(event: dict) -> tuple[str, str]:
    """Returns (the context to add for one hook event, the person's status line); "" for nothing to say."""
    if not option("searchEachMessage") or second_nature_is_on(event):
        return "", ""
    lines, hint = ranked_ideas(event.get("prompt"), event.get("cwd"))
    parts = []
    if lines:
        parts = [HEADER, *lines]
    if hint:
        parts.append("Unfold: " + hint)
    return "\n".join(parts), status_line(lines)


def ranked_answer(event: object) -> dict:
    """Returns the --ranked answer for one hook event: {"lines": [...], "hint": "..."}."""
    if not isinstance(event, dict):
        return {"lines": [], "hint": ""}
    lines, hint = ranked_ideas(event.get("prompt"), event.get("cwd"))
    return {"lines": lines, "hint": hint}


def main(argv: list[str] | None = None) -> int:
    """Prints the hook output, or the --ranked answer; the plain run always returns 0."""
    args = sys.argv[1:] if argv is None else argv
    if RANKED_FLAG in args:
        try:
            event = json.loads(sys.stdin.read())
        except (OSError, ValueError):
            # Only input that cannot be read gives the empty answer.
            print(json.dumps({"lines": [], "hint": ""}))
            return 0
        try:
            answer = ranked_answer(event)
        except Exception as error:  # pylint: disable=broad-exception-caught
            # second-nature shows its own failure line and still answers with memory.
            print(f"Unfold: {type(error).__name__}: {error}".splitlines()[0], file=sys.stderr)
            return 1
        print(json.dumps(answer))
        return 0
    try:
        event = json.loads(sys.stdin.read())
        if not isinstance(event, dict):
            return 0
        context, status = context_for(event)
    except Exception:  # pylint: disable=broad-exception-caught
        # A hook that fails must not stop the user's message.
        return 0
    if context:
        output = {"hookSpecificOutput": {"hookEventName": EVENT, "additionalContext": context}}
        if status:
            output["systemMessage"] = status
        print(json.dumps(output))
    return 0


if __name__ == "__main__":
    sys.exit(main())
