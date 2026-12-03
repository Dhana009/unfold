"""The rule for where plugins leave their session notes, in one place for Unfold's hooks.

When both second-nature and Unfold are on, each plugin's session-start hook
leaves a note for the session, and each message hook reads the other's
(second-nature's decision 0037, session notes and rank merge):

    <TMPDIR>/claude-plugin-notes/<session_id>/unfold.json          written by session_note.py
    <TMPDIR>/claude-plugin-notes/<session_id>/second-nature.json   read by search_on_prompt.py

TMPDIR comes from the environment, else Python's tempfile.gettempdir().
"""

from __future__ import annotations

import os
import pathlib
import tempfile

NOTES_NAME = "claude-plugin-notes"


def notes_folder(session_id: object) -> pathlib.Path | None:
    """Returns the notes folder of one session, or None when the session id cannot name a folder."""
    if not isinstance(session_id, str) or session_id in ("", ".", "..") or pathlib.Path(session_id).name != session_id:
        return None
    temp = os.environ.get("TMPDIR") or tempfile.gettempdir()
    return pathlib.Path(temp) / NOTES_NAME / session_id
