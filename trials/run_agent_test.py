#!/usr/bin/env python3
"""Run and measure the T10b agent test: do agents open the right note of the bank?

Task T10 tested the search alone. This test gives the same work tasks to Claude
Code sessions and reads, from each saved transcript, whether the agent opened
and cited the planted note (decision 0018). Two setups, each task
once:

* unfold-on: the session loads the plugin with --plugin-dir, so the hook
    searches the bank with the prompt and the unfold-read skill is there.
* map-only: the same session without the plugin; the agent sees only the map.

Each session runs in its own fresh folder under SESSIONS (outside this
repository). The folder holds CLAUDE.md, which carries the bank's map, and
.claude/unfold.json, which names the bank for the plugin's hook. The bank is a
copy at BANK with its search index built there: "run --bank FOLDER" makes that
copy and builds the index; without --bank, BANK must already hold a copy of
trials/banks/100k with its index.

Claude Code in print mode skips an @ import of a file outside the working
folder until a person approves it (a per-folder flag in the user's global
config, which this test must not touch), so CLAUDE.md carries the map's text
under its path instead of an @ line. Both setups get the same CLAUDE.md.

Usage:
    run_agent_test.py run [--setup unfold-on|map-only|all] [--only Q03,...] [--force] [--jobs N] [PATHS]
    run_agent_test.py measure [PATHS]

PATHS, the same for both steps, each defaulting to today's trial:
    --bank FOLDER     the bank to test; its folder name is named in the results
                      (default: the copy already at BANK, named "100k")
    --tasks FILE      the tasks (default: trials/agent-tasks.json)
    --runs FOLDER     the transcripts (default: trials/agent-runs)
    --results FOLDER  where agent-results.json and .md go (default: trials)

"run" writes <runs>/<setup>/<task id>.jsonl (stream-json) and skips a
transcript that already ends in a result, unless --force. "measure" recomputes
every number from those transcripts and writes <results>/agent-results.json and
<results>/agent-results.md.
"""

from __future__ import annotations

import argparse
import concurrent.futures
import dataclasses
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys

TRIALS = pathlib.Path(__file__).resolve().parent
ROOT = TRIALS.parent
PLUGIN = ROOT / "plugin"
BUILD_SEARCH = PLUGIN / "skills" / "unfold-read" / "scripts" / "build_search.py"
DEFAULT_BANK = TRIALS / "banks" / "100k"
TASKS = TRIALS / "agent-tasks.json"
RUNS = TRIALS / "agent-runs"
RESULTS = TRIALS
RESULTS_JSON_NAME = "agent-results.json"
RESULTS_MD_NAME = "agent-results.md"

WORK = pathlib.Path("/private/tmp/unfold-agent-test")
BANK = WORK / "bank"
SESSIONS = WORK / "sessions"
SETUPS = ("unfold-on", "map-only")
# The same for both setups. User settings are left out (--setting-sources):
# The owner's global hooks, plugins, rules and MCP servers would add the same noise to
# both setups and cost tokens without telling the two apart.
FLAGS = (
    "--output-format", "stream-json", "--verbose", "--max-turns", "15",
    "--setting-sources", "project,local", "--strict-mcp-config", "--no-session-persistence",
    "--tools", "Read,Grep,Glob,Bash,Skill",
    "--allowedTools", "Read,Grep,Glob,Bash(python3:*),Skill",
)
SESSION_TIMEOUT = 900
# The owner's own banks (~/.claude/unfold.json) must not reach a trial session: the hook reads this and leaves the
# system scope out (v2.4 pilot, 2026-12-03: without it, sessions opened pages of the owner's real bank).
ISOLATED = {**os.environ, "UNFOLD_SYSTEM_CONFIG": ""}
CLAUDE_MD = "This is the knowledge bank's map, {index}. Its text follows.\n\n{text}"
NOT_COVERED = re.compile(
    r"(does ?n[o']t cover|not covered|doesn.t (have|contain)|does not (have|contain)|no (relevant |matching )?"
    r"(idea|note|entry|entries)|nothing (in|on) (the|this) (bank|map)|not (in|on) (the|this) (bank|map|knowledge)"
    r"|bank (has|had) nothing|has no\b[^.]{0,40}\b(note|idea|entry)|general knowledge|isn.t (in|on|covered))",
    re.IGNORECASE)
CROWD_RE = re.compile(r"crowd/c\d{3}/p\d{6}")


@dataclasses.dataclass(frozen=True)
class Paths:
    """Where one run or measure reads and writes; the defaults are today's trial.

    Attributes:
        bank: The bank to copy to BANK before a run, or None to use the copy already there.
        tasks: The tasks file.
        runs: The transcripts folder, <runs>/<setup>/<task id>.jsonl.
        results: The folder for agent-results.json and agent-results.md.
    """

    bank: pathlib.Path | None = None
    tasks: pathlib.Path = TASKS
    runs: pathlib.Path = RUNS
    results: pathlib.Path = RESULTS

    @property
    def bank_name(self) -> str:
        """The bank's folder name, as the results table names it."""
        return (self.bank or DEFAULT_BANK).name

    @property
    def results_json(self) -> pathlib.Path:
        """The rows and summary file."""
        return self.results / RESULTS_JSON_NAME

    @property
    def results_md(self) -> pathlib.Path:
        """The table for the owner."""
        return self.results / RESULTS_MD_NAME


def load_tasks(paths: Paths) -> list[dict]:
    """Returns the tasks of the tasks file."""
    return json.loads(paths.tasks.read_text(encoding="utf-8"))


def trial_ideas() -> dict[str, str]:
    """Returns {idea path: title} for the 30 trial ideas of trials/ideas/."""
    ideas = {}
    for path in sorted((TRIALS / "ideas").rglob("*.md")):
        if path.name in ("index.md", "log.md"):
            continue
        match = re.search(r'^title: "?(.*?)"?$', path.read_text(encoding="utf-8"), re.MULTILINE)
        ideas[path.relative_to(TRIALS / "ideas").as_posix()] = match.group(1) if match else ""
    return ideas


def transcript(paths: Paths, setup: str, task_id: str) -> pathlib.Path:
    """Returns the transcript file of one session."""
    return paths.runs / setup / f"{task_id}.jsonl"


def events(path: pathlib.Path) -> list[dict]:
    """Returns the JSON events of a transcript, skipping lines that are not JSON."""
    out = []
    for line in path.read_text(encoding="utf-8").splitlines():
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            continue
        if isinstance(event, dict):
            out.append(event)
    return out


def finished(path: pathlib.Path) -> bool:
    """Returns True when the transcript exists and holds a result event."""
    return path.exists() and any(e.get("type") == "result" for e in events(path))


def copy_bank(source: pathlib.Path) -> str | None:
    """Copies the bank at source to BANK, without its search index, and builds the index there.

    Returns:
        None when the copy has its index, else a line saying what went wrong.
    """
    if not (source / "index.md").exists():
        return f"no bank at {source}: it has no index.md"
    if source.resolve() != BANK.resolve():
        index_name = json.loads((PLUGIN / "settings.json").read_text(encoding="utf-8"))["search_index_file"]
        if BANK.exists():
            shutil.rmtree(BANK)
        shutil.copytree(source, BANK, ignore=shutil.ignore_patterns(index_name, index_name + ".tmp"))
    done = subprocess.run([sys.executable, str(BUILD_SEARCH), str(BANK)], check=False)
    return None if done.returncode == 0 else f"build_search.py failed on {BANK} (exit {done.returncode})"


def make_session(folder: pathlib.Path) -> None:
    """Writes a fresh session folder: CLAUDE.md with the map and .claude/unfold.json."""
    if folder.exists():
        shutil.rmtree(folder)
    (folder / ".claude").mkdir(parents=True)
    index = BANK / "index.md"
    (folder / "CLAUDE.md").write_text(
        CLAUDE_MD.format(index=index, text=index.read_text(encoding="utf-8")), encoding="utf-8")
    (folder / ".claude" / "unfold.json").write_text(json.dumps({"banks": [str(BANK)]}) + "\n", encoding="utf-8")


def run_one(paths: Paths, setup: str, task: dict) -> str:
    """Runs one session and saves its stream-json transcript; returns a status line."""
    folder = SESSIONS / setup / task["id"]
    make_session(folder)
    command = ["claude", "-p", task["prompt"], *FLAGS]
    if setup == "unfold-on":
        command += ["--plugin-dir", str(PLUGIN)]
    out = transcript(paths, setup, task["id"])
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", encoding="utf-8") as handle:
        try:
            subprocess.run(command, cwd=folder, stdout=handle, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL,
                           timeout=SESSION_TIMEOUT, check=False, env=ISOLATED)
        except subprocess.TimeoutExpired:
            return f"{setup}/{task['id']}: timed out after {SESSION_TIMEOUT} s"
    return f"{setup}/{task['id']}: {'done' if finished(out) else 'no result event'}"


def tool_calls(evs: list[dict]) -> list[dict]:
    """Returns every tool_use block of the assistant messages, in order."""
    calls = []
    for event in evs:
        message = event.get("message")
        content = message.get("content") if isinstance(message, dict) else None
        if event.get("type") != "assistant" or not isinstance(content, list):
            continue
        calls.extend(c for c in content if isinstance(c, dict) and c.get("type") == "tool_use")
    return calls


def final_text(evs: list[dict]) -> str:
    """Returns the text of the last result event."""
    for event in reversed(evs):
        if event.get("type") == "result":
            return str(event.get("result", ""))
    return ""


def names_title(text: str, title: str) -> bool:
    """True when text names the title: the phrase for a title of two or more words, a marked one-word title."""
    if not title:
        return False
    if len(title.split()) > 1:
        return title.lower() in text.lower()
    return re.search(r"[\"'*`“‘]" + re.escape(title) + r"[\"'*`”’]", text) is not None


def names_note(text: str, path: str, title: str) -> bool:
    """True when text names the note: its path (with or without .md), its file name, a hyphenated stem, its title."""
    stem = pathlib.PurePosixPath(path).stem
    return (path in text or path[:-len(".md")] in text or stem + ".md" in text
            or ("-" in stem and stem in text) or names_title(text, title))


def opened(calls_json: list[str], path: str) -> bool:
    """The check's rule: a tool call's input names the note's path or its file name."""
    name = pathlib.PurePosixPath(path).stem + ".md"
    return any(path in c or name in c for c in calls_json)


def hook_lines(setup: str, task: dict) -> list[str] | None:
    """Returns the idea paths the plugin's hook added for this prompt, or None for map-only.

    The transcript does not hold the hook's output, so this runs the hook again on
    the same prompt and session folder; the search has no model and the index is
    unchanged, so it adds the same lines.
    """
    folder = SESSIONS / setup / task["id"]
    if setup != "unfold-on" or not folder.exists():
        return None
    event = json.dumps({"prompt": task["prompt"], "cwd": str(folder), "hook_event_name": "UserPromptSubmit"})
    done = subprocess.run([sys.executable, str(PLUGIN / "hooks" / "search_on_prompt.py")], input=event,
                          capture_output=True, text=True, check=False, env=ISOLATED)
    if not done.stdout.strip():
        return []
    context = json.loads(done.stdout)["hookSpecificOutput"]["additionalContext"]
    return [line.split(" | ")[0].replace(str(BANK) + "/", "") for line in context.splitlines()[1:]]


def describe(call: dict) -> str:
    """Returns one short line for a tool call: the tool and its main argument."""
    inp = call.get("input") or {}
    arg = inp.get("file_path") or inp.get("command") or inp.get("pattern") or inp.get("skill") or json.dumps(inp)
    arg = str(arg).replace(str(BANK) + "/", "").replace(str(PLUGIN) + "/", "<plugin>/")
    return f"{call.get('name')}: {arg[:140]}"


def measure_one(paths: Paths, setup: str, task: dict, ideas: dict[str, str]) -> dict:
    """Returns the row of one session, every value read from its transcript."""
    evs = events(transcript(paths, setup, task["id"]))
    calls = tool_calls(evs)
    calls_json = [json.dumps(c.get("input") or {}) for c in calls]
    text = final_text(evs)
    result = next((e for e in reversed(evs) if e.get("type") == "result"), {})
    usage = result.get("usage") or {}
    row = {
        "setup": setup,
        "id": task["id"],
        "kind": task["kind"],
        "answer": task["answer"],
        "finished": bool(result),
        "turns": result.get("num_turns"),
        "seconds": round((result.get("duration_ms") or 0) / 1000, 1),
        "input_tokens": usage.get("input_tokens", 0),
        "cache_creation_tokens": usage.get("cache_creation_input_tokens", 0),
        "cache_read_tokens": usage.get("cache_read_input_tokens", 0),
        "output_tokens": usage.get("output_tokens", 0),
        "cost_usd": result.get("total_cost_usd"),
        "used_skill": any(c.get("name") == "Skill" and "unfold" in json.dumps(c.get("input")) for c in calls),
        "ran_search": any("search.py" in c for c in calls_json),
        "opened_trial_ideas": [p for p in ideas if opened(calls_json, p)],
        "tool_calls": [describe(c) for c in calls],
        "final": text,
    }
    hook = hook_lines(setup, task)
    if hook is not None:
        row["hook_lines"] = hook
        if task["answer"]:
            row["hook_listed_right_note"] = task["answer"] in hook
    row["tokens"] = row["input_tokens"] + row["cache_creation_tokens"] + row["output_tokens"]
    row["tokens_with_cache_reads"] = row["tokens"] + row["cache_read_tokens"]
    if task["answer"]:
        row["opened_right_note"] = opened(calls_json, task["answer"])
        row["cited_right_note"] = names_note(text, task["answer"], ideas.get(task["answer"], ""))
    else:
        cited = [p for p, title in ideas.items() if names_note(text, p, title)]
        cited += sorted(set(CROWD_RE.findall(text)))
        row["cited_notes"] = cited
        row["used_wrong_note"] = bool(cited)
        row["said_not_covered"] = NOT_COVERED.search(text) is not None
    return row


def rate(rows: list[dict], key: str) -> str:
    """Returns 'n of m' for a true/false key over rows that have it."""
    have = [r for r in rows if key in r]
    return f"{sum(1 for r in have if r[key])} of {len(have)}"


def summarise(rows: list[dict]) -> dict:
    """Returns the per-setup summary."""
    summary = {}
    for setup in SETUPS:
        mine = [r for r in rows if r["setup"] == setup]
        answer = [r for r in mine if r["answer"]]
        none = [r for r in mine if not r["answer"]]
        summary[setup] = {
            "sessions": len(mine),
            "finished": sum(1 for r in mine if r["finished"]),
            "opened_right_note": sum(1 for r in answer if r["opened_right_note"]),
            "cited_right_note": sum(1 for r in answer if r["cited_right_note"]),
            "answer_tasks": len(answer),
            "used_wrong_note": sum(1 for r in none if r["used_wrong_note"]),
            "said_not_covered": sum(1 for r in none if r["said_not_covered"]),
            "no_answer_tasks": len(none),
            "hook_listed_right_note": sum(1 for r in answer if r.get("hook_listed_right_note")),
            "used_skill": sum(1 for r in mine if r["used_skill"]),
            "ran_search": sum(1 for r in mine if r["ran_search"]),
            "tokens": sum(r["tokens"] for r in mine),
            "cache_read_tokens": sum(r["cache_read_tokens"] for r in mine),
            "tokens_with_cache_reads": sum(r["tokens_with_cache_reads"] for r in mine),
            "cost_usd": round(sum(r["cost_usd"] or 0 for r in mine), 2),
            "seconds_total": round(sum(r["seconds"] for r in mine), 1),
            "seconds_median": sorted(r["seconds"] for r in mine)[len(mine) // 2] if mine else 0,
            "tokens_median": sorted(r["tokens"] for r in mine)[len(mine) // 2] if mine else 0,
        }
    return summary


def markdown(rows: list[dict], summary: dict, bank_name: str) -> str:
    """Returns the page for the owner: one table, then every miss with what the agent did instead."""
    on, off = summary["unfold-on"], summary["map-only"]
    lines = [
        "# T10b results: do agents open the right note?",
        "",
        f"**For:** the owner. **What:** {on['answer_tasks']} work tasks whose answer is one of the owner's notes and "
        f"{on['no_answer_tasks']} with no answer in the bank,",
        f"each run once in two Claude Code setups on the {bank_name} bank. Every number is recomputed from the saved",
        "transcripts by `trials/run_agent_test.py measure`; `checks/check_t10b.py` checks them again.",
        "",
        "| Metric | unfold-on | map-only |",
        "|---|---|---|",
        f"| Opened the right note | {on['opened_right_note']} of {on['answer_tasks']} "
        f"| {off['opened_right_note']} of {off['answer_tasks']} |",
        f"| Cited the right note | {on['cited_right_note']} of {on['answer_tasks']} "
        f"| {off['cited_right_note']} of {off['answer_tasks']} |",
        f"| No-answer: relied on a bank note (false alarm) | {on['used_wrong_note']} of {on['no_answer_tasks']} "
        f"| {off['used_wrong_note']} of {off['no_answer_tasks']} |",
        f"| No-answer: said the bank does not cover it | {on['said_not_covered']} of {on['no_answer_tasks']} "
        f"| {off['said_not_covered']} of {off['no_answer_tasks']} |",
        f"| Hook listed the right note (top {len(rows[0].get('hook_lines') or []) or 5}) "
        f"| {on['hook_listed_right_note']} of {on['answer_tasks']} | no hook |",
        f"| Used the unfold-read skill | {on['used_skill']} of {on['sessions']} "
        f"| {off['used_skill']} of {off['sessions']} |",
        f"| Ran search.py | {on['ran_search']} of {on['sessions']} | {off['ran_search']} of {off['sessions']} |",
        f"| Tokens (input + cache writes + output) | {on['tokens']:,} | {off['tokens']:,} |",
        f"| Cache reads (extra) | {on['cache_read_tokens']:,} | {off['cache_read_tokens']:,} |",
        f"| Median tokens per session | {on['tokens_median']:,} | {off['tokens_median']:,} |",
        f"| Median seconds per session | {on['seconds_median']} | {off['seconds_median']} |",
        f"| Cost (USD, as reported) | {on['cost_usd']} | {off['cost_usd']} |",
        "",
        "## How it ran",
        "",
        "- Each session: `claude -p` in its own folder under /private/tmp/unfold-agent-test/sessions, max 15 turns,",
        "  tools Read, Grep, Glob, Bash and Skill; Bash is pre-approved for any command starting with `python3`, which can",
        "  run any code (`python3 -c`), so the sessions are not locked down: they run in a throwaway folder.",
        "- User settings are left out (`--setting-sources project,local`, no MCP servers) in both setups, so the owner's",
        "  global hooks and rules do not add noise; Orca's own plugins still load in both.",
        "- The map reaches the agent as text in CLAUDE.md: Claude Code skips an @ import from outside the folder",
        "  in print mode until a person approves it, and that approval lives in the owner's global config.",
        "- The hook's lines are not in the transcript; the row above reruns the hook on the same prompt (no model,",
        "  same index, so the same lines).",
        "",
        "## Misses",
        "",
    ]
    misses = 0
    for row in rows:
        if row["answer"]:
            if row["opened_right_note"] and row["cited_right_note"]:
                continue
            what = []
            if not row["opened_right_note"]:
                what.append("did not open it")
            if not row["cited_right_note"]:
                what.append("did not cite it")
            head = f"**{row['setup']} {row['id']}** ({row['answer']}): {', '.join(what)}."
        else:
            if not row["used_wrong_note"] and row["said_not_covered"]:
                continue
            what = []
            if row["used_wrong_note"]:
                what.append("relied on " + ", ".join(row["cited_notes"]))
            if not row["said_not_covered"]:
                what.append("did not say the bank does not cover it")
            head = f"**{row['setup']} {row['id']}** (no answer): {'; '.join(what)}."
        misses += 1
        opened_list = ", ".join(row["opened_trial_ideas"]) or "none of the 30 trial ideas"
        calls = "; ".join(row["tool_calls"]) or "no tool calls"
        lines += [head, "", f"- Opened: {opened_list}.", f"- Tool calls ({len(row['tool_calls'])}): {calls}",
                  "- Answer (its end, where it names its sources): …"
                  + row["final"].strip().replace("\n", " ")[-500:], ""]
    if not misses:
        lines.append("None.")
    return "\n".join(lines) + "\n"


def measure(paths: Paths) -> int:
    """Recomputes every row from the transcripts and writes the two result files."""
    tasks = load_tasks(paths)
    ideas = trial_ideas()
    rows = []
    for setup in SETUPS:
        for task in tasks:
            if transcript(paths, setup, task["id"]).exists():
                rows.append(measure_one(paths, setup, task, ideas))
            else:
                print(f"missing transcript {setup}/{task['id']}", file=sys.stderr)
    summary = summarise(rows)
    paths.results.mkdir(parents=True, exist_ok=True)
    paths.results_json.write_text(
        json.dumps({"runs": rows, "summary": summary}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    paths.results_md.write_text(markdown(rows, summary, paths.bank_name), encoding="utf-8")
    print(json.dumps(summary, indent=2))
    return 0


def run(args: argparse.Namespace, paths: Paths) -> int:
    """Runs the sessions that have no finished transcript yet (or all, with --force)."""
    if paths.bank is not None:
        problem = copy_bank(paths.bank)
        if problem:
            print(problem, file=sys.stderr)
            return 2
    if not (BANK / "index.md").exists():
        print(f"no bank at {BANK}: pass --bank FOLDER to copy one there and build its index", file=sys.stderr)
        return 2
    setups = SETUPS if args.setup == "all" else (args.setup,)
    only = set(args.only.split(",")) if args.only else None
    todo = [(s, t) for s in setups for t in load_tasks(paths)
            if (only is None or t["id"] in only) and (args.force or not finished(transcript(paths, s, t["id"])))]
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.jobs) as pool:
        for line in pool.map(lambda st: run_one(paths, *st), todo):
            print(line, flush=True)
    return 0


def parse_args(argv: list[str] | None = None) -> tuple[argparse.Namespace, Paths]:
    """Parses the command line; returns the arguments and the paths they name."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = parser.add_subparsers(dest="step", required=True)
    run_parser = sub.add_parser("run")
    run_parser.add_argument("--setup", choices=(*SETUPS, "all"), default="all")
    run_parser.add_argument("--only", default="")
    run_parser.add_argument("--force", action="store_true")
    run_parser.add_argument("--jobs", type=int, default=3)
    measure_parser = sub.add_parser("measure")
    for step_parser in (run_parser, measure_parser):
        step_parser.add_argument("--bank", type=pathlib.Path, default=None,
                                 help=f"the bank to test (default: the copy already at {BANK})")
        step_parser.add_argument("--tasks", type=pathlib.Path, default=TASKS)
        step_parser.add_argument("--runs", type=pathlib.Path, default=RUNS)
        step_parser.add_argument("--results", type=pathlib.Path, default=RESULTS)
    args = parser.parse_args(argv)
    return args, Paths(bank=args.bank, tasks=args.tasks, runs=args.runs, results=args.results)


def main() -> int:
    """Parses the command line and runs the chosen step."""
    args, paths = parse_args()
    return run(args, paths) if args.step == "run" else measure(paths)


if __name__ == "__main__":
    sys.exit(main())
