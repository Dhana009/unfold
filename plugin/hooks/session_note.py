#!/usr/bin/env python3
"""Leave Unfold's note for this session, so second-nature can find Unfold's search.

Claude Code runs this script as a SessionStart hook (hooks/hooks.json). It
reads the hook's JSON on stdin and writes, in the folder notes_folder.py names,

    <TMPDIR>/claude-plugin-notes/<session_id>/unfold.json

    {"plugin": "unfold", "version": "<plugin.json version>", "hooks": "<absolute path of plugin/hooks>",
     "searchEachMessage": <true|false>, "ideasPerMessage": <n>, "showReads": <true|false>}

showReads tells second-nature whether to show the person the "Unfold · added" status line
when it adds Unfold's ideas (decision 0030; Unfold's own hook stays quiet then). The two search settings are the ones Unfold's message hook uses in this session (the
same option() reading), because Claude Code gives each plugin's hooks only that
plugin's CLAUDE_PLUGIN_OPTION_* values. second-nature reads the note and, when
search is on, runs search_on_prompt.py --ranked from the hooks folder
(second-nature's decision 0037, session notes and rank merge).

The note is a hint, never a blocker: the hook always exits 0 and prints
nothing, even when the input is bad or the note cannot be written.
"""

from __future__ import annotations

import json
import pathlib
import sys

HOOKS_DIR = pathlib.Path(__file__).resolve().parent
NOTE_NAME = "unfold.json"


def note() -> dict:
    """Returns Unfold's note for this session: its version, hooks folder and the three settings in force."""
    # Imported here, inside main's guard, so a broken message hook module never fails the session start.
    from search_on_prompt import MANIFEST, option  # pylint: disable=import-outside-toplevel
    version = json.loads(MANIFEST.read_text(encoding="utf-8"))["version"]
    return {"plugin": "unfold", "version": version, "hooks": str(HOOKS_DIR),
            "searchEachMessage": bool(option("searchEachMessage")), "ideasPerMessage": int(option("ideasPerMessage")),
            "showReads": bool(option("showReads"))}


def main() -> int:
    """Writes the note when the event names a session; always returns 0 and prints nothing."""
    try:
        from notes_folder import notes_folder  # pylint: disable=import-outside-toplevel
        event = json.loads(sys.stdin.read())
        folder = notes_folder(event.get("session_id")) if isinstance(event, dict) else None
        if folder is None:
            return 0
        folder.mkdir(parents=True, exist_ok=True)
        (folder / NOTE_NAME).write_text(json.dumps(note()), encoding="utf-8")
    except Exception:  # pylint: disable=broad-exception-caught
        # A note that cannot be written must not stop the session from starting.
        return 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
