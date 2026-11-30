#!/usr/bin/env python3
"""Proof for task T10: the search test results. Written by the coordinator before the run.

Checks that trials/results.json has every row and metric, the pass lines from docs/plan.md and review 1, and that
re-running trials/run_test.py on the 10k bank gives the same 10k numbers (the results are not typed in by hand).
"""

import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
T = ROOT / "trials"
problems = []
res = json.loads((T / "results.json").read_text()) if (T / "results.json").exists() else {}
rows = res.get("rows", [])
need = {(s, z) for s in ("no-questions", "with-questions") for z in ("10k", "100k")}
have = {(r.get("setup"), r.get("bank")) for r in rows}
if need - have:
  problems.append(f"results.json misses rows: {sorted(need - have)}")
metrics = ["found_at_10_same_words", "found_at_10_other_words", "found_at_10_task", "found_at_1_all",
           "fooled_by_lookalike", "no_answer_clean", "max_lines_returned", "mean_seconds", "max_seconds"]
for r in rows:
  for m in metrics:
    if m not in r:
      problems.append(f"row {r.get('setup')}/{r.get('bank')} misses {m}")
for r in rows:
  if r.get("max_lines_returned", 99) > 10:
    problems.append(f"row {r.get('setup')}/{r.get('bank')} returned more than 10 lines")
if not (T / "results.md").exists():
  problems.append("missing trials/results.md (the table for DJ)")
if not (T / "run_test.py").exists():
  problems.append("missing trials/run_test.py")
else:
  out = subprocess.run([sys.executable, str(T / "run_test.py"), "--bank", "10k", "--json"], capture_output=True,
                       text=True, cwd=ROOT, timeout=1800)
  try:
    again = {(r["setup"], r["bank"]): r for r in json.loads(out.stdout)["rows"]}
    for r in rows:
      if r.get("bank") == "10k":
        a = again.get((r["setup"], "10k"), {})
        for m in metrics[:6]:
          if a.get(m) != r.get(m):
            problems.append(f"re-run differs for {r['setup']}/10k {m}: {a.get(m)} vs {r.get(m)}")
  except Exception as e:  # pylint: disable=broad-except
    problems.append(f"re-run of run_test.py --bank 10k --json failed: {e}; stderr: {out.stderr[-300:]}")
for m in problems[:30]:
  print("  -", m)
print("T10 PASS" if not problems else f"T10 FAIL ({len(problems)} problems)")
sys.exit(1 if problems else 0)
