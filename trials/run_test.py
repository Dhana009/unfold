#!/usr/bin/env python3
"""Run the T10 search test: does a question in a person's own words find the right note?

Compares two setups on each test bank (docs/plan.md T10, docs/decisions/finding/0010-0013):

* with-questions: the index exactly as plugin/skills/unfold-read/scripts/build_search.py
    builds it, written to <bank>/.unfold-search.sqlite.
* no-questions: the same index with every item's x-unfold-questions left out (crowd and
    planted items alike), written to a temporary folder. plugin/ is not changed.

Each question of trials/testset.json is searched the way search.py does it: open the
index read-only, check whether the bank changed, rank with BM25 and keep the top
search_top_n (10). No model and no network are used.

Usage:
        run_test.py [--bank 10k|100k|all] [--json]

Without --json a short table is printed. With --json the output is
{"rows": [...], "questions": [...]}.
"""

from __future__ import annotations

import argparse
import json
import pathlib
import sqlite3
import sys
import tempfile
import time

TRIALS = pathlib.Path(__file__).resolve().parent
ROOT = TRIALS.parent
SCRIPTS = ROOT / "plugin" / "skills" / "unfold-read" / "scripts"
sys.path.insert(0, str(SCRIPTS))

# pylint: disable=wrong-import-position
from build_search import build, fill, fingerprint, idea_rows, index_path, load_settings  # noqa: E402
from scan import read_frontmatter  # noqa: E402
from search import bank_changed, rank_scored  # noqa: E402

BANKS = ("10k", "100k")
SETUPS = ("no-questions", "with-questions")
ANSWERABLE_KINDS = ("same-words", "other-words", "task")
NO_ANSWER_TOP = 3


def lookalikes_of(bank: pathlib.Path) -> dict[str, list[str]]:
    """Returns {planted path: [its look-alike paths]} read from the bank's own files."""
    found: dict[str, list[str]] = {}
    for path in sorted(bank.rglob("*.md")):
        rel = path.relative_to(bank)
        if rel.parts[0] == "crowd" or path.name in ("index.md", "log.md"):
            continue
        meta, _ = read_frontmatter(path)
        target = meta.get("x-unfold-lookalike-of")
        if target:
            found.setdefault(str(target), []).append(rel.as_posix())
    return found


def build_indexes(bank: pathlib.Path, settings: dict, tmp: pathlib.Path) -> dict[str, pathlib.Path]:
    """Builds both indexes of a bank and returns {setup: index file}."""
    build(bank, settings)
    ideas = idea_rows(bank)
    plain = [(p, title, desc, "", tags) for p, title, desc, _questions, tags in ideas]
    target = tmp / ("no-questions-" + bank.name + ".sqlite")
    connection = sqlite3.connect(target)
    try:
        fill(connection, settings, plain, fingerprint(bank))
    finally:
        connection.close()
    return {"with-questions": index_path(bank, settings), "no-questions": target}


def search_once(bank: pathlib.Path, index: pathlib.Path, words: str,
                settings: dict) -> tuple[list[str], float, float]:
    """Searches as search.py does (read-only open, staleness check, BM25 top n).

    Returns (paths, seconds for the whole search, seconds for the BM25 ranking alone).
    """
    start = time.perf_counter()
    connection = sqlite3.connect(f"file:{index}?mode=ro", uri=True)
    try:
        stale = bank_changed(bank, connection)
        rank_start = time.perf_counter()
        rows = rank_scored(connection, words, settings, int(settings["search_top_n"]))
        rank_seconds = time.perf_counter() - rank_start
    finally:
        connection.close()
    seconds = time.perf_counter() - start
    if stale:
        raise RuntimeError(f"index {index} is stale for {bank}")
    return [row[0] for row in rows], seconds, rank_seconds


def frac(hits: int, total: int) -> float:
    return round(hits / total, 3) if total else 0.0


def run_setup(bank_name: str, setup: str, bank: pathlib.Path, index: pathlib.Path, testset: list[dict],
              look: dict[str, list[str]], planted: set[str],
              settings: dict) -> tuple[dict, list[dict]]:
    """Runs every question on one index; returns (the metrics row, the per-question list)."""
    all_look = {p for paths in look.values() for p in paths}
    questions = []
    seconds = []
    rank_seconds = []
    max_lines = 0
    for q in testset:
        paths, took, rank_took = search_once(bank, index, q["question"], settings)
        seconds.append(took)
        rank_seconds.append(rank_took)
        max_lines = max(max_lines, len(paths))
        answer = q.get("answer")
        rank = paths.index(answer) + 1 if answer in paths else None
        own_look = set(look.get(answer, [])) if answer else set()
        cut = (rank - 1) if rank else len(paths)
        fooled = any(p in own_look for p in paths[:cut]) if answer else None
        fooled_any = any(p in all_look for p in paths[:cut]) if answer else None
        clean = (not any(p in planted or p in all_look for p in paths[:NO_ANSWER_TOP])
                 if q["kind"] == "no-answer" else None)
        questions.append({
                "bank": bank_name, "setup": setup, "id": q["id"], "kind": q["kind"],
                "answer": answer, "rank": rank, "first": paths[0] if paths else None,
                "fooled_by_lookalike": fooled, "fooled_by_any_lookalike": fooled_any,
                "no_answer_clean": clean, "top10": paths, "seconds": round(took, 4),
        })
    def kind_found(kind: str) -> float:
        rows = [r for r in questions if r["kind"] == kind]
        return frac(sum(1 for r in rows if r["rank"]), len(rows))
    answerable = [r for r in questions if r["kind"] in ANSWERABLE_KINDS]
    no_answer = [r for r in questions if r["kind"] == "no-answer"]
    row = {
            "setup": setup, "bank": bank_name,
            "found_at_10_same_words": kind_found("same-words"),
            "found_at_10_other_words": kind_found("other-words"),
            "found_at_10_task": kind_found("task"),
            "found_at_1_all": frac(sum(1 for r in answerable if r["rank"] == 1), len(answerable)),
            "fooled_by_lookalike": frac(sum(1 for r in answerable if r["fooled_by_lookalike"]), len(answerable)),
            "fooled_by_any_lookalike": frac(sum(1 for r in answerable if r["fooled_by_any_lookalike"]),
                                            len(answerable)),
            "no_answer_clean": frac(sum(1 for r in no_answer if r["no_answer_clean"]), len(no_answer)),
            "max_lines_returned": max_lines,
            "mean_seconds": round(sum(seconds) / len(seconds), 4),
            "max_seconds": round(max(seconds), 4),
            "mean_seconds_ranking_only": round(sum(rank_seconds) / len(rank_seconds), 4),
            "max_seconds_ranking_only": round(max(rank_seconds), 4),
    }
    return row, questions


def run(banks: list[str]) -> dict:
    settings = load_settings()
    testset = json.loads((TRIALS / "testset.json").read_text(encoding="utf-8"))
    planted = {p["path"] for p in json.loads((TRIALS / "planted.json").read_text(encoding="utf-8"))}
    rows, questions = [], []
    with tempfile.TemporaryDirectory() as tmp:
        for name in banks:
            bank = (TRIALS / "banks" / name).resolve()
            if not bank.is_dir():
                raise SystemExit(f"run_test.py: missing bank {bank}; run trials/make_banks.py")
            look = lookalikes_of(bank)
            indexes = build_indexes(bank, settings, pathlib.Path(tmp))
            for setup in SETUPS:
                row, qs = run_setup(name, setup, bank, indexes[setup], testset, look, planted, settings)
                rows.append(row)
                questions.extend(qs)
    return {"rows": rows, "questions": questions}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Run the T10 search test.")
    parser.add_argument("--bank", choices=("10k", "100k", "all"), default="all")
    parser.add_argument("--json", action="store_true", help="print the full result as JSON")
    args = parser.parse_args(argv)
    result = run(list(BANKS) if args.bank == "all" else [args.bank])
    if args.json:
        print(json.dumps(result, indent=1))
        return 0
    keys = [k for k in result["rows"][0] if k not in ("setup", "bank")]
    print("setup / bank".ljust(24) + " ".join(k[:14].rjust(14) for k in keys))
    for row in result["rows"]:
        print(f"{row['setup']} / {row['bank']}".ljust(24) + " ".join(str(row[k]).rjust(14) for k in keys))
    return 0


if __name__ == "__main__":
    sys.exit(main())
