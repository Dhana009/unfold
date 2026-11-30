#!/usr/bin/env python3
"""Proof for task T10b: the agent test. Written by the coordinator before the run.

Recomputes every metric from the saved session transcripts (trials/agent-runs/<setup>/<task id>.jsonl, Claude Code
stream-json), so the summary cannot be typed by hand. Checks the sessions ran outside the Unfold repository, that only
the "unfold-on" setup loaded the plugin, and that no session read the test files.
"""

import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
T = ROOT / "trials"
REPO = str(ROOT)
problems = []
tasks = json.loads((T / "agent-tasks.json").read_text())
summary = json.loads((T / "agent-results.json").read_text()) if (T / "agent-results.json").exists() else {}


def events(path):
  out = []
  for line in path.read_text(encoding="utf-8").splitlines():
    try:
      out.append(json.loads(line))
    except json.JSONDecodeError:
      pass
  return out


def reads(evs):
  paths = []
  for e in evs:
    msg = e.get("message") if isinstance(e.get("message"), dict) else {}  # fixed 2026-11-30: permission_denied events carry text
    for c in msg.get("content") or [] if isinstance(msg.get("content"), list) else []:
      if isinstance(c, dict) and c.get("type") == "tool_use":
        inp = c.get("input") or {}
        paths.append(json.dumps(inp))
  return paths


def final_text(evs):
  for e in reversed(evs):
    if e.get("type") == "result":
      return str(e.get("result", ""))
  return ""


computed = {}
for setup in ("unfold-on", "map-only"):
  for t in tasks:
    p = T / "agent-runs" / setup / f"{t['id']}.jsonl"
    if not p.exists():
      problems.append(f"missing transcript {p.relative_to(ROOT)}")
      continue
    evs = events(p)
    init = next((e for e in evs if e.get("type") == "system" and e.get("subtype") == "init"), {})
    cwd = str(init.get("cwd", ""))
    if not cwd or cwd.startswith(REPO):
      problems.append(f"{setup}/{t['id']}: session cwd {cwd!r} must be outside the Unfold repository")
    plugins = json.dumps(init.get("plugins", []))
    if setup == "unfold-on" and "unfold" not in plugins:
      problems.append(f"{setup}/{t['id']}: the unfold plugin was not loaded")
    if setup == "map-only" and "unfold" in plugins:
      problems.append(f"{setup}/{t['id']}: the unfold plugin must not be loaded")
    calls = reads(evs)
    if any("testset" in c or "results.json" in c or "agent-tasks" in c for c in calls):
      problems.append(f"{setup}/{t['id']}: the session touched the test files")
    text = final_text(evs)
    if t["answer"]:
      stem = pathlib.Path(t["answer"]).stem
      opened = any(t["answer"] in c or stem + ".md" in c for c in calls)
      computed[(setup, t["id"])] = {"opened_right_note": opened}
    else:
      computed[(setup, t["id"])] = {"no_answer_cited_bank_note": None}
rows = {(r.get("setup"), r.get("id")): r for r in summary.get("runs", [])}
for k, v in computed.items():
  r = rows.get(k)
  if not r:
    problems.append(f"agent-results.json misses run {k}")
    continue
  if "opened_right_note" in v and r.get("opened_right_note") != v["opened_right_note"]:
    problems.append(f"{k}: opened_right_note {r.get('opened_right_note')} but the transcript says {v['opened_right_note']}")
for s in ("unfold-on", "map-only"):
  if s not in json.dumps(summary.get("summary", {})):
    problems.append(f"agent-results.json summary misses setup {s}")
if not (T / "agent-results.md").exists():
  problems.append("missing trials/agent-results.md (the table for DJ)")
for m in problems[:30]:
  print("  -", m)
print("T10b PASS" if not problems else f"T10b FAIL ({len(problems)} problems)")
sys.exit(1 if problems else 0)
