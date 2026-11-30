"""Tests for trials/run_agent_test.py, the agent test, without starting any Claude session."""

import importlib.util
import json

from conftest import REPO, SAMPLE_BANK

SCRIPT = REPO / "trials" / "run_agent_test.py"
INDEX_NAME = json.loads((REPO / "plugin" / "settings.json").read_text(encoding="utf-8"))["search_index_file"]


def load_script():
    """Imports run_agent_test.py as a module; it lives outside any package."""
    spec = importlib.util.spec_from_file_location("run_agent_test", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_bank_tasks_runs_results_options_reach_the_paths(tmp_path, monkeypatch):
    """Prevents a run on another bank that silently tests, reads or overwrites today's trial bank and results."""
    script = load_script()
    work_bank = tmp_path / "work" / "bank"
    monkeypatch.setattr(script, "BANK", work_bank)
    tasks = tmp_path / "tasks.json"
    tasks.write_text(json.dumps([{"id": "Q01", "prompt": "p", "kind": "answer", "answer": ""}]), encoding="utf-8")
    options = ["--bank", str(SAMPLE_BANK), "--tasks", str(tasks), "--runs", str(tmp_path / "runs"),
               "--results", str(tmp_path / "results")]

    _, default = script.parse_args(["measure"])
    assert default == script.Paths(bank=None, tasks=script.TRIALS / "agent-tasks.json",
                                   runs=script.TRIALS / "agent-runs", results=script.TRIALS)
    assert default.results_md == script.TRIALS / "agent-results.md"
    assert default.bank_name == "100k"
    for step in ("run", "measure"):
        _, paths = script.parse_args([step, *options])
        assert paths == script.Paths(bank=SAMPLE_BANK, tasks=tasks, runs=tmp_path / "runs",
                                     results=tmp_path / "results")
        assert paths.results_json == tmp_path / "results" / "agent-results.json"
        assert script.transcript(paths, "map-only", "Q01") == tmp_path / "runs" / "map-only" / "Q01.jsonl"
        assert script.load_tasks(paths)[0]["id"] == "Q01"
        assert paths.bank_name == "bank"

    # --only names no task, so run copies the bank and builds its index, then starts no session.
    args, paths = script.parse_args(["run", "--only", "NONE", *options])
    assert script.run(args, paths) == 0
    assert (work_bank / "index.md").read_bytes() == (SAMPLE_BANK / "index.md").read_bytes()
    assert (work_bank / INDEX_NAME).exists()
    assert not (tmp_path / "runs").exists()
