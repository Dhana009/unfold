"""Tests for Unfold's side of one search when both second-nature and Unfold are on.

The contract is second-nature's .dispatch/door-contract.md, "Added for piece 6c"
and its amendments, and decision 0037 (session notes and rank merge):

- hooks/session_note.py, a SessionStart hook, writes
  <TMPDIR>/claude-plugin-notes/<session_id>/unfold.json and never fails.
- The message hook prints nothing when second-nature.json is there for the session.
- search_on_prompt.py --ranked prints {"lines": [...], "hint": "..."}, best first.

Every test sets TMPDIR and HOME to folders under tmp_path, so the real temp
folder and the real ~/.claude/unfold.json are never read or written.
"""

import json
import os
import pathlib
import shutil
import subprocess
import sys

import pytest

from conftest import REPO
from test_hook import (DEFAULT_IDEAS, HOOK, HOOKS_JSON, context, event, idea_lines, make_bank, many_matches,
                       write_config)

PLUGIN = REPO / "plugin"
HOOKS_DIR = PLUGIN / "hooks"
SESSION_NOTE = HOOKS_DIR / "session_note.py"
MANIFEST = PLUGIN / ".claude-plugin" / "plugin.json"
MARKETPLACE = REPO / ".claude-plugin" / "marketplace.json"
NOTES = "claude-plugin-notes"
SESSION = "session-6c-a"
OTHER_SESSION = "session-6c-b"
HYRUM = "change-over-time/hyrums-law.md | Hyrum's Law | "
GUARD_PROMPT = "can I reword the error message our guard prints?"
TEMP_VARIABLES = ("TMPDIR", "TEMP", "TMP")


@pytest.fixture
def home(tmp_path: pathlib.Path) -> pathlib.Path:
    """A temporary HOME, so no test reads the real ~/.claude/unfold.json."""
    folder = tmp_path / "home"
    folder.mkdir()
    return folder


@pytest.fixture
def temp(tmp_path: pathlib.Path) -> pathlib.Path:
    """A temporary TMPDIR, so no test writes a note into the real temp folder."""
    folder = tmp_path / "temp"
    folder.mkdir()
    return folder


@pytest.fixture
def project(tmp_path: pathlib.Path) -> pathlib.Path:
    """An empty repository folder, the hooks' cwd."""
    folder = tmp_path / "proj"
    folder.mkdir()
    return folder


def hook_env(home: pathlib.Path, tmpdir: pathlib.Path | None, options: dict | None = None,
             fallback: pathlib.Path | None = None) -> dict:
    """Builds a hook's environment as Claude Code gives it, with HOME and the temp folder under the test's control.

    tmpdir None leaves TMPDIR unset; then fallback, when given, is set as TEMP,
    which Python's tempfile.gettempdir() reads next.
    """
    env = {key: value for key, value in os.environ.items()
           if not key.startswith("CLAUDE_PLUGIN_OPTION_") and key not in TEMP_VARIABLES}
    env["HOME"] = str(home)
    env["CLAUDE_PLUGIN_ROOT"] = str(PLUGIN)
    if tmpdir is not None:
        env["TMPDIR"] = str(tmpdir)
    if fallback is not None:
        env["TEMP"] = str(fallback)
    for name, value in (options or {}).items():
        env["CLAUDE_PLUGIN_OPTION_" + name.upper()] = value
    return env


def run(script: pathlib.Path, stdin: str, env: dict, *args: str) -> subprocess.CompletedProcess:
    """Runs one hook script the way Claude Code does: the event JSON on stdin."""
    return subprocess.run([sys.executable, str(script), *args], input=stdin, capture_output=True, text=True,
                          env=env, check=False, timeout=10)


def start_event(cwd: pathlib.Path, session: str = SESSION) -> str:
    """Returns a SessionStart event as Claude Code sends it."""
    return json.dumps({"session_id": session, "cwd": str(cwd), "hook_event_name": "SessionStart",
                       "source": "startup"})


def prompt_event(prompt: str, cwd: pathlib.Path, session: str = SESSION) -> str:
    """Returns a UserPromptSubmit event with its session id, as Claude Code sends it."""
    data = json.loads(event(prompt, cwd))
    data["session_id"] = session
    return json.dumps(data)


def note_folder(tmpdir: pathlib.Path, session: str = SESSION) -> pathlib.Path:
    """Returns the notes folder of one session under a temp folder."""
    return tmpdir / NOTES / session


def write_second_nature_note(tmpdir: pathlib.Path, session: str = SESSION) -> None:
    """Writes second-nature's session note, as its session start does."""
    folder = note_folder(tmpdir, session)
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "second-nature.json").write_text(json.dumps({"plugin": "second-nature", "version": "0.6.0"}),
                                               encoding="utf-8")


def ranked(result: subprocess.CompletedProcess) -> dict:
    """Returns the --ranked answer, checking its exit and its exact shape."""
    assert result.returncode == 0, result.stderr
    answer = json.loads(result.stdout)
    assert set(answer) == {"lines", "hint"}
    assert isinstance(answer["lines"], list) and all(isinstance(line, str) for line in answer["lines"])
    assert isinstance(answer["hint"], str)
    return answer


def manifest_version() -> str:
    """Returns the version in the plugin's manifest."""
    return json.loads(MANIFEST.read_text(encoding="utf-8"))["version"]


# The session note.


def test_session_start_writes_the_note_with_its_settings(home, temp, project):
    """Writes the note with the default settings at the path second-nature reads.

    Guards: second-nature never finding Unfold, or finding the wrong hooks folder or settings, because the note is
    missing, misplaced or incomplete.
    """
    result = run(SESSION_NOTE, start_event(project), hook_env(home, temp))
    assert result.returncode == 0
    assert (result.stdout, result.stderr) == ("", "")
    note = json.loads((note_folder(temp) / "unfold.json").read_text(encoding="utf-8"))
    assert note == {"plugin": "unfold", "version": manifest_version(), "hooks": str(HOOKS_DIR),
                    "searchEachMessage": True, "ideasPerMessage": DEFAULT_IDEAS, "showReads": True}
    assert pathlib.Path(note["hooks"]).is_absolute()
    assert (pathlib.Path(note["hooks"]) / "search_on_prompt.py").is_file()


def test_session_note_records_the_plugin_options(home, temp, project):
    """Records the stored plugin options, not the defaults, in the note.

    Guards: second-nature asking Unfold after the person turned Unfold's search off, or asking for the wrong number
    of ideas.
    """
    options = {"searchEachMessage": "false", "ideasPerMessage": "3", "showReads": "false"}
    result = run(SESSION_NOTE, start_event(project), hook_env(home, temp, options))
    assert result.returncode == 0
    note = json.loads((note_folder(temp) / "unfold.json").read_text(encoding="utf-8"))
    assert note["searchEachMessage"] is False
    assert note["ideasPerMessage"] == 3
    assert note["showReads"] is False


def test_session_note_falls_back_to_python_temp_folder(home, project, tmp_path):
    """Writes under tempfile.gettempdir() when TMPDIR is unset.

    Guards: the note landing where second-nature does not look when TMPDIR is unset.
    """
    fallback = tmp_path / "fallback-temp"
    fallback.mkdir()
    result = run(SESSION_NOTE, start_event(project), hook_env(home, None, fallback=fallback))
    assert result.returncode == 0
    assert (result.stdout, result.stderr) == ("", "")
    note = json.loads((note_folder(fallback) / "unfold.json").read_text(encoding="utf-8"))
    assert note["plugin"] == "unfold"


@pytest.mark.parametrize("blocker", ["file", "read-only"])
def test_session_start_never_fails_when_the_note_cannot_be_written(home, project, tmp_path, blocker):
    """Exits 0 with no output when the notes folder cannot be made.

    Guards: a session that will not start, or shows an error, because the notes folder cannot be written.
    """
    if blocker == "file":
        tmpdir = tmp_path / "not-a-folder"
        tmpdir.write_text("x", encoding="utf-8")
    else:
        tmpdir = tmp_path / "locked"
        tmpdir.mkdir()
        tmpdir.chmod(0o500)
    try:
        result = run(SESSION_NOTE, start_event(project), hook_env(home, tmpdir))
    finally:
        if blocker == "read-only":
            tmpdir.chmod(0o700)
    assert SESSION_NOTE.is_file()
    assert result.returncode == 0
    assert (result.stdout, result.stderr) == ("", "")


@pytest.mark.parametrize("stdin", ["not json", "", "[]", "null", '{"cwd": "/tmp"}', '{"session_id": 3}'])
def test_session_start_never_fails_on_bad_input(home, temp, stdin):
    """Exits 0 with no output on an odd SessionStart event.

    Guards: a session that will not start, or shows a traceback, when the SessionStart event is odd.
    """
    result = run(SESSION_NOTE, stdin, hook_env(home, temp))
    assert SESSION_NOTE.is_file()
    assert result.returncode == 0
    assert (result.stdout, result.stderr) == ("", "")


# The quiet check of the plain message hook.


def test_message_hook_is_quiet_only_for_its_own_session(home, temp, project, tmp_path):
    """Stays quiet when second-nature's note is there for this session, and speaks for another session.

    Guards: the agent getting Unfold's ideas twice (once from each plugin), or none at all because another
    session's note silenced this one.
    """
    bank = make_bank(tmp_path / "bank")
    write_config(project, [bank])
    write_second_nature_note(temp, SESSION)
    other = run(HOOK, prompt_event(GUARD_PROMPT, project, OTHER_SESSION), hook_env(home, temp))
    assert other.returncode == 0
    assert idea_lines(context(other))[0].startswith(f"{bank}/{HYRUM}")
    same = run(HOOK, prompt_event(GUARD_PROMPT, project, SESSION), hook_env(home, temp))
    assert same.returncode == 0
    assert same.stdout == ""


# --ranked.


def test_ranked_prints_lines_best_first_and_no_hint_on_a_fresh_index(home, temp, project, tmp_path):
    """Prints {"lines", "hint"}, the best idea first, and an empty hint on a fresh index.

    Guards: second-nature merging Unfold's ideas in the wrong order, or failing to read the answer, because
    --ranked is missing or shaped wrongly.
    """
    bank = make_bank(tmp_path / "bank")
    write_config(project, [bank])
    answer = ranked(run(HOOK, prompt_event(GUARD_PROMPT, project), hook_env(home, temp), "--ranked"))
    assert answer["lines"][0].startswith(f"{bank}/{HYRUM}")
    assert answer["hint"] == ""


def test_plain_hook_and_ranked_choose_the_same_ideas(home, temp, project, tmp_path):
    """Gives the same lines, in the same order, as the plain hook's idea lines.

    Guards: two homes for Unfold's choice of ideas, so second-nature shows different ideas than Unfold alone would.
    """
    many_matches(tmp_path, project)
    prompt = "testing cap hook results change output"
    answer = ranked(run(HOOK, prompt_event(prompt, project), hook_env(home, temp), "--ranked"))
    plain = idea_lines(context(run(HOOK, prompt_event(prompt, project), hook_env(home, temp))))
    assert answer["lines"] == plain


def test_ranked_stops_at_ideas_per_message(home, temp, project, tmp_path):
    """Gives at most ideasPerMessage lines, the default or the one passed in the environment.

    Guards: second-nature receiving more ideas than the person's ideasPerMessage, crowding out memory lines.
    """
    many_matches(tmp_path, project)
    stdin = prompt_event("testing cap hook results", project)
    default = ranked(run(HOOK, stdin, hook_env(home, temp), "--ranked"))
    two = ranked(run(HOOK, stdin, hook_env(home, temp, {"ideasPerMessage": "2"}), "--ranked"))
    assert len(default["lines"]) == DEFAULT_IDEAS
    assert len(two["lines"]) == 2
    assert two["lines"] == default["lines"][:2]


def test_ranked_gives_a_hint_for_a_missing_index(home, temp, project, tmp_path):
    """Gives no lines and a one-line hint naming the bank and build_search.py.

    Guards: a bank with no index going silent in the both-on case, with no word of how to fix it.
    """
    bank = make_bank(tmp_path / "bank", build=False)
    write_config(project, [bank])
    answer = ranked(run(HOOK, prompt_event("reword the guard message", project), hook_env(home, temp), "--ranked"))
    assert answer["lines"] == []
    assert "build_search.py" in answer["hint"] and str(bank) in answer["hint"]
    assert "\n" not in answer["hint"]


def test_ranked_gives_ideas_and_a_hint_for_a_stale_index(home, temp, project, tmp_path):
    """Gives the ideas from the old index and a hint saying it is out of date.

    Guards: the agent trusting ideas from an out-of-date index in the both-on case, with no word of it.
    """
    bank = make_bank(tmp_path / "bank")
    (bank / "writing-it-down" / "new.md").write_text("---\ntype: Idea\ntitle: New\n---\n", encoding="utf-8")
    write_config(project, [bank])
    answer = ranked(run(HOOK, prompt_event("README steps no longer work", project), hook_env(home, temp),
                        "--ranked"))
    assert answer["lines"]
    assert all(".md | " in line for line in answer["lines"])
    assert answer["hint"] != ""


def test_ranked_answers_even_when_second_nature_note_exists(home, temp, project, tmp_path):
    """Answers in full even when second-nature's note is there for the session.

    Guards: the both-on case losing every Unfold idea, because --ranked obeys the quiet check meant for the plain
    hook.
    """
    bank = make_bank(tmp_path / "bank")
    write_config(project, [bank])
    write_second_nature_note(temp, SESSION)
    answer = ranked(run(HOOK, prompt_event(GUARD_PROMPT, project), hook_env(home, temp), "--ranked"))
    assert answer["lines"][0].startswith(f"{bank}/{HYRUM}")


# Registration and version.


def test_hooks_json_registers_the_session_note_at_session_start():
    """Registers session_note.py as the one SessionStart command.

    Guards: a note that is never written, because Claude Code is never told to run session_note.py.
    """
    data = json.loads(HOOKS_JSON.read_text(encoding="utf-8"))
    handlers = [h for group in data["hooks"].get("SessionStart", []) for h in group["hooks"]]
    commands = [h["command"] for h in handlers if h.get("type") == "command"]
    assert commands == ['python3 "${CLAUDE_PLUGIN_ROOT}/hooks/session_note.py"']
    assert SESSION_NOTE.is_file()


def test_version_is_0_4_0():
    """Puts 0.4.0 in the plugin manifest and in the marketplace entry.

    Guards: an install that keeps the old Unfold (no v2 writing side, no showReads in the note) because the version
    did not go up, or the two version fields disagreeing.
    """
    assert manifest_version() == "0.4.0"
    market = json.loads(MARKETPLACE.read_text(encoding="utf-8"))
    assert [p["version"] for p in market["plugins"] if p["name"] == "unfold"] == ["0.4.0"]


# Failures reported, never swallowed, and never shown at session start (review round 1).


def copy_plugin(tmp_path: pathlib.Path) -> pathlib.Path:
    """Copies the plugin folder under tmp_path, so a test can break one file of the copy and run it."""
    target = tmp_path / "plugin-copy"
    shutil.copytree(PLUGIN, target, ignore=shutil.ignore_patterns("__pycache__", "node_modules"))
    return target


def test_ranked_exits_non_zero_with_one_stderr_line_when_the_search_raises_value_error(home, temp, project,
                                                                                       tmp_path):
    """Exits non-zero, prints nothing on stdout and one stderr line when the search itself raises ValueError.

    A copy of the plugin whose settings.json has a column weight that is not a number makes the search raise
    ValueError (float("heavy")) after the event was read.

    Guards: second-nature showing no knowledge and no failure line, as if no idea matched, when Unfold's search
    broke.
    """
    plugin = copy_plugin(tmp_path)
    settings_file = plugin / "settings.json"
    settings = json.loads(settings_file.read_text(encoding="utf-8"))
    settings["search_weights"]["title"] = "heavy"
    settings_file.write_text(json.dumps(settings), encoding="utf-8")
    bank = make_bank(tmp_path / "bank")
    write_config(project, [bank])
    result = run(plugin / "hooks" / "search_on_prompt.py", prompt_event(GUARD_PROMPT, project),
                 hook_env(home, temp), "--ranked")
    assert result.returncode != 0, result.stdout
    assert result.stdout == ""
    assert len(result.stderr.strip().splitlines()) == 1, result.stderr


def test_session_start_exits_0_silently_when_its_import_of_the_message_hook_fails(home, temp, project, tmp_path):
    """Exits 0 with no output when session_note.py cannot import search_on_prompt.py.

    A copy of the plugin whose search_on_prompt.py has a syntax error makes the import fail.

    Guards: a traceback or an error shown at every session start because Unfold's message hook module is broken.
    """
    plugin = copy_plugin(tmp_path)
    (plugin / "hooks" / "search_on_prompt.py").write_text("def broken(:\n", encoding="utf-8")
    result = run(plugin / "hooks" / "session_note.py", start_event(project), hook_env(home, temp))
    assert result.returncode == 0, result.stderr
    assert (result.stdout, result.stderr) == ("", "")
