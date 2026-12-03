"""Tests for hooks/search_on_prompt.py, the hook that searches the banks with every message."""

import json
import os
import pathlib
import shutil
import subprocess
import sys

import pytest

from conftest import READ_SCRIPTS, REPO, SAMPLE_BANK, run_script

HOOK = REPO / "plugin" / "hooks" / "search_on_prompt.py"
HOOKS_JSON = REPO / "plugin" / "hooks" / "hooks.json"
BUILD = READ_SCRIPTS / "build_search.py"
SETTINGS = json.loads((REPO / "plugin" / "settings.json").read_text(encoding="utf-8"))
INDEX_NAME = SETTINGS["search_index_file"]
OPTIONS = json.loads((REPO / "plugin" / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))["userConfig"]
DEFAULT_IDEAS = OPTIONS["ideasPerMessage"]["default"]


def make_bank(target: pathlib.Path, build: bool = True) -> pathlib.Path:
    """Copies the sample bank to target, without any index, and builds a fresh index when asked."""
    shutil.copytree(SAMPLE_BANK, target, ignore=shutil.ignore_patterns(INDEX_NAME, INDEX_NAME + ".tmp"))
    if build:
        assert run_script(BUILD, str(target)).returncode == 0
    return target


def write_config(folder: pathlib.Path, banks: list) -> None:
    """Writes <folder>/.claude/unfold.json listing the given banks."""
    (folder / ".claude").mkdir(parents=True, exist_ok=True)
    (folder / ".claude" / "unfold.json").write_text(json.dumps({"banks": [str(b) for b in banks]}), encoding="utf-8")


@pytest.fixture
def home(tmp_path: pathlib.Path) -> pathlib.Path:
    """A temporary HOME, so no test reads or writes the real ~/.claude/."""
    folder = tmp_path / "home"
    folder.mkdir()
    return folder


@pytest.fixture
def project(tmp_path: pathlib.Path) -> pathlib.Path:
    """An empty repository folder, the hook's cwd."""
    folder = tmp_path / "proj"
    folder.mkdir()
    return folder


def run_hook(stdin: str, home: pathlib.Path, options: dict | None = None) -> subprocess.CompletedProcess:
    """Runs the hook as Claude Code does: the event JSON on stdin, under the given HOME, with any stored options."""
    env = {key: value for key, value in os.environ.items() if not key.startswith("CLAUDE_PLUGIN_OPTION_")}
    env["HOME"] = str(home)
    for name, value in (options or {}).items():
        env["CLAUDE_PLUGIN_OPTION_" + name.upper()] = value
    return subprocess.run([sys.executable, str(HOOK)], input=stdin, capture_output=True, text=True,
                          env=env, check=False, timeout=10)


def event(prompt: str, cwd: pathlib.Path) -> str:
    """Returns a UserPromptSubmit event as Claude Code sends it."""
    return json.dumps({"prompt": prompt, "cwd": str(cwd), "hook_event_name": "UserPromptSubmit"})


def context(result: subprocess.CompletedProcess) -> str:
    """Returns the additionalContext the hook printed, checking the output shape."""
    output = json.loads(result.stdout)["hookSpecificOutput"]
    assert output["hookEventName"] == "UserPromptSubmit"
    return output["additionalContext"]


def idea_lines(text: str) -> list[str]:
    """Returns the idea lines of a context: the lines that name a file, title and description."""
    return [line for line in text.splitlines() if ".md | " in line]


def test_hooks_json_registers_the_hook_on_every_message():
    """Prevents a hook file Claude Code ignores, so no search runs and the agent skips the bank again."""
    data = json.loads(HOOKS_JSON.read_text(encoding="utf-8"))
    handlers = [h for group in data["hooks"]["UserPromptSubmit"] for h in group["hooks"]]
    assert handlers == [{"type": "command", "command": 'python3 "${CLAUDE_PLUGIN_ROOT}/hooks/search_on_prompt.py"',
                         "timeout": handlers[0]["timeout"]}]


def test_repository_scope_adds_the_matching_idea(home, project, tmp_path):
    """Prevents a repository bank from going unsearched, so its ideas never reach the agent."""
    bank = make_bank(tmp_path / "bank")
    write_config(project, [bank])
    result = run_hook(event("can I reword the error message our guard prints?", project), home)
    assert result.returncode == 0
    text = context(result)
    assert text.startswith("Possibly relevant ideas from the Unfold bank")
    assert idea_lines(text)[0] == (
        f"{bank}/change-over-time/hyrums-law.md | Hyrum's Law | Use when changing anything users or agents can "
        "see, such as a message, an output or a format. People rely on all visible behaviour, so keep it fixed "
        "or keep it hidden.")


def test_system_scope_adds_the_matching_idea(home, tmp_path):
    """Prevents a system-wide bank from reaching no session, when the repository lists no bank."""
    bank = make_bank(tmp_path / "bank")
    write_config(home, [bank])
    other = tmp_path / "other"
    other.mkdir()
    text = context(run_hook(event("README steps no longer work", other), home))
    assert idea_lines(text)[0].startswith(f"{bank}/writing-it-down/docs-rot.md | ")


def test_both_scopes_are_searched_and_merged(home, project, tmp_path):
    """Prevents one scope from hiding the other when a repository bank and a system bank are both set."""
    repo_bank = make_bank(tmp_path / "repo-bank")
    system_bank = make_bank(tmp_path / "system-bank")
    shutil.rmtree(repo_bank / "writing-it-down")
    assert run_script(BUILD, str(repo_bank)).returncode == 0
    write_config(project, [repo_bank])
    write_config(home, [system_bank])
    lines = idea_lines(context(run_hook(event("users rely on output; README steps no longer work", project), home)))
    assert any(line.startswith(f"{repo_bank}/change-over-time/hyrums-law.md") for line in lines)
    assert any(line.startswith(f"{system_bank}/writing-it-down/docs-rot.md") for line in lines)


def test_a_bank_listed_in_both_scopes_appears_once(home, project, tmp_path):
    """Prevents the same idea filling two of the few lines when both scopes list one bank."""
    bank = make_bank(tmp_path / "bank")
    write_config(project, [bank])
    write_config(home, [bank])
    lines = idea_lines(context(run_hook(event("change output users docs rules", project), home)))
    # All 4 sample ideas match; listed twice, the bank must still give each idea one line.
    assert len(lines) == len(set(lines)) == min(DEFAULT_IDEAS, 4)


def test_relative_bank_root_is_read_from_the_folder_that_holds_claude(home, project):
    """Prevents a bank written as a relative path in a repository's unfold.json from being missed."""
    make_bank(project / "knowledge")
    write_config(project, ["knowledge"])
    text = context(run_hook(event("README steps no longer work", project), home))
    assert idea_lines(text)[0].startswith(f"{project.resolve()}/knowledge/writing-it-down/docs-rot.md | ")


def many_matches(tmp_path: pathlib.Path, project: pathlib.Path) -> None:
    """Configures two banks in project that hold more matching ideas than the default cap."""
    bank = make_bank(tmp_path / "bank", build=False)
    for number in range(DEFAULT_IDEAS + 5):
        (bank / "change-over-time" / f"extra-{number:02d}.md").write_text(
            f"---\ntype: Idea\ntitle: Extra {number}\n"
            "description: Use when testing the cap on hook results.\n---\n\nBody.\n", encoding="utf-8")
    assert run_script(BUILD, str(bank)).returncode == 0
    second = make_bank(tmp_path / "second", build=False)
    shutil.copytree(bank / "change-over-time", second / "more", dirs_exist_ok=True)
    assert run_script(BUILD, str(second)).returncode == 0
    write_config(project, [bank, second])


def test_lines_stop_at_ideas_per_message(home, project, tmp_path):
    """Prevents a broad message from flooding the agent's context with many ideas on every turn."""
    many_matches(tmp_path, project)
    lines = idea_lines(context(run_hook(event("testing cap hook results", project), home)))
    assert DEFAULT_IDEAS == 5
    assert len(lines) == DEFAULT_IDEAS


def test_ideas_per_message_from_the_panel_sets_the_cap(home, project, tmp_path):
    """Prevents the number set in /config or on the plugboard panel from being ignored."""
    many_matches(tmp_path, project)
    lines = idea_lines(context(run_hook(event("testing cap hook results", project), home, {"ideasPerMessage": "2"})))
    assert len(lines) == 2


def test_search_each_message_off_prints_nothing(home, project, tmp_path):
    """Prevents ideas being added after the person turned the search off."""
    write_config(project, [make_bank(tmp_path / "bank")])
    result = run_hook(event("change output users docs rules", project), home, {"searchEachMessage": "false"})
    assert result.returncode == 0
    assert result.stdout == ""


@pytest.mark.parametrize("options", [{"searchEachMessage": "maybe"}, {"ideasPerMessage": "0"}, {"ideasPerMessage": "lots"}])
def test_unreadable_option_values_fall_back_to_the_defaults(home, project, tmp_path, options):
    """Prevents a bad stored value from silently turning the search off or emptying it."""
    write_config(project, [make_bank(tmp_path / "bank")])
    lines = idea_lines(context(run_hook(event("change output users docs rules", project), home, options)))
    assert len(lines) == min(DEFAULT_IDEAS, 4)


@pytest.mark.parametrize("prompt", ["zzqx nonexistentword", "", "   ", "!!! ???"])
def test_no_match_prints_nothing(home, project, tmp_path, prompt):
    """Prevents an empty header or a wrong idea being shown as if it matched the message."""
    write_config(project, [make_bank(tmp_path / "bank")])
    result = run_hook(event(prompt, project), home)
    assert result.returncode == 0
    assert result.stdout == ""


def test_no_bank_configured_prints_nothing(home, project):
    """Prevents the hook from adding noise to sessions that use no bank."""
    result = run_hook(event("hello", project), home)
    assert result.returncode == 0
    assert result.stdout == ""


@pytest.mark.parametrize("config", ["not json", "[]", '{"banks": "one"}', '{"banks": [3, null, ""]}',
                                    '{"other": 1}', '{"banks": ["/no/such/bank"]}'])
def test_bad_config_is_silent(home, project, config):
    """Prevents a broken unfold.json from blocking the user's message or printing a traceback."""
    (project / ".claude").mkdir()
    (project / ".claude" / "unfold.json").write_text(config, encoding="utf-8")
    result = run_hook(event("reword the guard message", project), home)
    assert result.returncode == 0
    assert result.stdout == ""


@pytest.mark.parametrize("stdin", ["not json", "", "[]", '"text"', "null", '{"prompt": 3, "cwd": 4}',
                                   '{"cwd": "/tmp"}'])
def test_bad_input_never_blocks_the_prompt(home, project, tmp_path, stdin):
    """Prevents a hook failure from stopping the user's message (exit 2 blocks it) or adding junk context."""
    write_config(home, [make_bank(tmp_path / "bank")])
    result = run_hook(stdin, home)
    assert result.returncode == 0
    assert result.stdout == ""


def test_missing_index_gives_one_hint_and_exit_zero(home, project, tmp_path):
    """Prevents a bank with no index from failing the message, or from going silent with no way to fix it."""
    bank = make_bank(tmp_path / "bank", build=False)
    write_config(project, [bank])
    result = run_hook(event("reword the guard message", project), home)
    assert result.returncode == 0
    text = context(result)
    assert idea_lines(text) == []
    assert text.count("\n") == 0
    assert "build_search.py" in text and str(bank) in text


def test_stale_index_still_gives_ideas_with_a_hint(home, project, tmp_path):
    """Prevents an agent from trusting ideas from an index that no longer matches the files, with no word of it."""
    bank = make_bank(tmp_path / "bank")
    (bank / "writing-it-down" / "new.md").write_text("---\ntype: Idea\ntitle: New\n---\n", encoding="utf-8")
    write_config(project, [bank])
    text = context(run_hook(event("README steps no longer work", project), home))
    assert idea_lines(text)
    assert text.splitlines()[-1].startswith("Unfold: the search index is missing or out of date")


def test_hook_uses_no_model_or_network():
    """Prevents a model or a network call in a hook that runs on every message and must stay under a second."""
    text = HOOK.read_text(encoding="utf-8").casefold()
    for word in ("ollama", "embedding", "openai", "anthropic", "torch", "urllib", "http.client", "socket"):
        assert word not in text, word


def test_added_ideas_show_the_person_one_status_line(home, project, tmp_path):
    """Prevents the person not knowing Unfold added ideas to their message (decision 0030)."""
    bank = make_bank(tmp_path / "bank")
    write_config(project, [bank])
    output = json.loads(run_hook(event("can I reword the error message our guard prints?", project), home).stdout)
    assert output["systemMessage"].startswith("Unfold · added ")
    assert "Hyrum's Law" in output["systemMessage"]


def test_show_reads_off_keeps_the_ideas_but_drops_the_status_line(home, project, tmp_path):
    """Prevents the switch turning off the search itself, or a status line after the person turned it off."""
    bank = make_bank(tmp_path / "bank")
    write_config(project, [bank])
    output = json.loads(run_hook(event("can I reword the error message our guard prints?", project), home,
                                 {"showReads": "false"}).stdout)
    assert "systemMessage" not in output
    assert "Hyrum's Law" in output["hookSpecificOutput"]["additionalContext"]


def test_an_empty_system_config_setting_leaves_the_owners_banks_out(home, project, tmp_path):
    """Prevents a trial session getting ideas from the owner's own bank, which made the v2.4 agent test unfair."""
    repo_bank = make_bank(tmp_path / "repo-bank")
    system_bank = make_bank(tmp_path / "system-bank")
    write_config(project, [repo_bank])
    write_config(home, [system_bank])
    env = {key: value for key, value in os.environ.items() if not key.startswith("CLAUDE_PLUGIN_OPTION_")}
    env.update({"HOME": str(home), "UNFOLD_SYSTEM_CONFIG": ""})
    result = subprocess.run([sys.executable, str(HOOK)], input=event("README steps no longer work", project),
                            capture_output=True, text=True, env=env, check=False, timeout=10)
    lines = idea_lines(context(result))
    assert lines and all(line.startswith(str(repo_bank)) for line in lines)
