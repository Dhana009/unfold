"""Tests for hooks/show_reads.py and the status line of hooks/search_on_prompt.py (decision 0030)."""

import json
import os
import pathlib
import subprocess
import sys

from conftest import REPO

SHOW = REPO / "plugin" / "hooks" / "show_reads.py"


def run_hook(event: dict, home: pathlib.Path, show: str | None = None) -> str:
    """Runs show_reads.py with a HOME whose unfold.json lists the sample bank; returns stdout."""
    env = {**os.environ, "HOME": str(home)}
    env.pop("CLAUDE_PLUGIN_OPTION_SHOWREADS", None)
    if show is not None:
        env["CLAUDE_PLUGIN_OPTION_SHOWREADS"] = show
    result = subprocess.run([sys.executable, str(SHOW)], input=json.dumps(event), capture_output=True,
                            text=True, env=env, check=False)
    assert result.returncode == 0
    return result.stdout


def home_with(tmp_path: pathlib.Path, bank: pathlib.Path) -> pathlib.Path:
    """A HOME whose ~/.claude/unfold.json lists bank."""
    home = tmp_path / "home"
    (home / ".claude").mkdir(parents=True)
    (home / ".claude" / "unfold.json").write_text(json.dumps({"banks": [str(bank)]}), encoding="utf-8")
    return home


def test_reading_a_bank_page_shows_its_path_and_title(bank_copy, tmp_path):
    """Prevents the person wondering whether the agent really read the bank: a Read shows a status line."""
    page = bank_copy / "change-over-time" / "hyrums-law.md"
    out = run_hook({"tool_name": "Read", "tool_input": {"file_path": str(page)}, "cwd": str(tmp_path)},
                   home_with(tmp_path, bank_copy))
    assert json.loads(out) == {"systemMessage": "Unfold · read: bank/change-over-time/hyrums-law.md, Hyrum's Law"}


def test_a_bank_search_shows_its_words(bank_copy, tmp_path):
    """Prevents a bank search going unseen by the person."""
    command = "python3 /x/skills/unfold-read/scripts/search.py /path/bank small pull requests --top 5"
    out = run_hook({"tool_name": "Bash", "tool_input": {"command": command}, "cwd": str(tmp_path)},
                   home_with(tmp_path, bank_copy))
    assert json.loads(out)["systemMessage"].startswith("Unfold · searched: small pull requests")


def test_files_outside_the_banks_show_nothing(bank_copy, tmp_path):
    """Prevents noise: reading an ordinary file is not reported as a bank read."""
    other = tmp_path / "notes.md"
    other.write_text("# notes\n", encoding="utf-8")
    out = run_hook({"tool_name": "Read", "tool_input": {"file_path": str(other)}, "cwd": str(tmp_path)},
                   home_with(tmp_path, bank_copy))
    assert out == ""


def test_the_switch_off_shows_nothing(bank_copy, tmp_path):
    """Prevents status lines after the person turned showReads off."""
    page = bank_copy / "change-over-time" / "hyrums-law.md"
    out = run_hook({"tool_name": "Read", "tool_input": {"file_path": str(page)}, "cwd": str(tmp_path)},
                   home_with(tmp_path, bank_copy), show="false")
    assert out == ""


def test_bad_input_never_blocks_a_tool(tmp_path):
    """Prevents a broken status hook stopping the agent's work."""
    result = subprocess.run([sys.executable, str(SHOW)], input="not json", capture_output=True, text=True,
                            env={**os.environ, "HOME": str(tmp_path)}, check=False)
    assert result.returncode == 0 and result.stdout == ""


def test_the_hooks_file_runs_show_reads_after_read_bash_grep_and_glob():
    """Prevents the status line silently never running because the hook is not registered."""
    hooks = json.loads((REPO / "plugin" / "hooks" / "hooks.json").read_text(encoding="utf-8"))["hooks"]
    entry = hooks["PostToolUse"][0]
    assert entry["matcher"] == "Read|Bash|Grep|Glob"
    assert "show_reads.py" in entry["hooks"][0]["command"]


def test_the_switch_is_in_userconfig_and_on_by_default():
    """Prevents the switch missing from /config and the plugboard panel."""
    manifest = json.loads((REPO / "plugin" / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
    assert manifest["userConfig"]["showReads"]["default"] is True


def test_showing_a_bank_page_with_cat_counts_as_a_read(bank_copy, tmp_path):
    """Prevents a page the agent opened with cat or head going unseen by the person (v2.4 pilot)."""
    page = bank_copy / "change-over-time" / "hyrums-law.md"
    home = home_with(tmp_path, bank_copy)
    out = run_hook({"tool_name": "Bash", "tool_input": {"command": f"cat {page}"}, "cwd": str(tmp_path)}, home)
    assert json.loads(out) == {"systemMessage": "Unfold · read: bank/change-over-time/hyrums-law.md, Hyrum's Law"}
    piped = run_hook({"tool_name": "Bash", "tool_input": {"command": f"cat {page} | head -40"}, "cwd": str(tmp_path)}, home)
    assert json.loads(piped)["systemMessage"].startswith("Unfold · read: bank/change-over-time/hyrums-law.md")
    for command in (f"ls {page.parent}", f"ls {page} | head", f"sed -i 's/a/b/' {page}", f"cat {page} > /tmp/x"):
        assert run_hook({"tool_name": "Bash", "tool_input": {"command": command}, "cwd": str(tmp_path)}, home) == ""


def test_a_grep_or_glob_inside_a_bank_shows_a_search_line(bank_copy, tmp_path):
    """Prevents the agent searching bank pages with its own tools while the person sees nothing (side agent, 2026-12-03)."""
    home = home_with(tmp_path, bank_copy)
    grep = run_hook({"tool_name": "Grep", "tool_input": {"pattern": "Hyrum", "path": str(bank_copy / "change-over-time")},
                     "cwd": str(tmp_path)}, home)
    assert json.loads(grep) == {"systemMessage": "Unfold · searched: Hyrum in bank/change-over-time"}
    glob = run_hook({"tool_name": "Glob", "tool_input": {"pattern": "**/*.md", "path": str(bank_copy)}, "cwd": str(tmp_path)},
                    home)
    assert json.loads(glob) == {"systemMessage": "Unfold · searched: **/*.md in bank"}
    outside = run_hook({"tool_name": "Grep", "tool_input": {"pattern": "Hyrum", "path": str(tmp_path)}, "cwd": str(tmp_path)},
                       home)
    assert outside == ""
