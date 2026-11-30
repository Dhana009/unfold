#!/usr/bin/env python3
"""Proof for task T9: the test banks and the blind test set. Written by the coordinator before the build.

Design: docs/plan.md (T9), docs/decisions/finding/0016-prove-before-use.md, DJ's choice 2026-11-30: crowd A (free,
MS MARCO passages with published docTTTTTquery questions); if A does not help, B.
"""

import json
import os
import pathlib
import random
import re
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
T = ROOT / "trials"
# The owner's private notes folder the planted ideas came from; set UNFOLD_NOTES_DIR to re-run this check.
KM = pathlib.Path(os.environ.get("UNFOLD_NOTES_DIR", "notes-folder-not-set"))
EXAMPLE_IDEAS = {"small-prs", "front-door", "boiled-frog"}
problems = []


def front(path):
  text = path.read_text(encoding="utf-8")
  end = text.find("\n---", 4)
  return yaml.safe_load(text[4:end]) if text.startswith("---\n") and end > 0 else {}


def words(text):
  return {w for w in re.findall(r"[a-z']+", text.lower()) if len(w) >= 4}


def ideas(bank):
  return [p for p in bank.rglob("*.md") if p.name not in ("index.md", "log.md") and not p.name.startswith(".")]


# 1. The planted ideas.
planted = json.loads((T / "planted.json").read_text()) if (T / "planted.json").exists() else []
if len(planted) != 10:
  problems.append(f"trials/planted.json needs 10 planted ideas, has {len(planted)}")
topics = set()
for p in planted:
  src = pathlib.Path(p.get("source", ""))
  if not src.exists() or KM not in src.parents:
    problems.append(f"planted source must be a knowledge-map note: {src}")
  if src.stem in EXAMPLE_IDEAS:
    problems.append(f"planted idea {src.stem} is used in the writer's examples file")
  topics.add(src.parent.name)
if planted and len(topics) < 4:
  problems.append(f"planted ideas come from {len(topics)} topics, need at least 4")

# 2. The banks.
for name, crowd in (("10k", 10000), ("100k", 100000)):
  bank = T / "banks" / name
  if not bank.exists():
    problems.append(f"missing trials/banks/{name}")
    continue
  files = ideas(bank)
  dj = [f for f in files if front(f).get("x-unfold-trial-role") in ("planted", "lookalike")]
  crowd_files = [f for f in files if front(f).get("x-unfold-trial-role") == "crowd"] if len(files) < 2000 else None
  if len(files) != crowd + 30:
    problems.append(f"trials/banks/{name}: {len(files)} idea files, expected {crowd} crowd + 30")
  roles = [front(f).get("x-unfold-trial-role") for f in dj]
  if roles.count("planted") != 10 or roles.count("lookalike") != 20:
    problems.append(f"trials/banks/{name}: needs 10 planted + 20 lookalike, has {roles.count('planted')} + {roles.count('lookalike')}")
  for f in dj:
    m = front(f)
    q = m.get("x-unfold-questions") or []
    if not 8 <= len(q) <= 12:
      problems.append(f"{f.relative_to(T)}: needs 8-12 questions, has {len(q)}")
    if m.get("x-unfold-trial-role") == "lookalike" and not m.get("x-unfold-lookalike-of"):
      problems.append(f"{f.relative_to(T)}: lookalike without x-unfold-lookalike-of")
  rng = random.Random(7)
  others = [f for f in files if f not in dj]
  for f in rng.sample(others, min(200, len(others))):
    m = front(f)
    if m.get("x-unfold-trial-role") != "crowd" or len(m.get("x-unfold-questions") or []) != 10:
      problems.append(f"{f.relative_to(T)}: crowd file needs x-unfold-trial-role crowd and exactly 10 questions")
      break

# 3. The blind test set.
ts = json.loads((T / "testset.json").read_text()) if (T / "testset.json").exists() else []
if len(ts) != 35:
  problems.append(f"trials/testset.json needs 35 questions, has {len(ts)}")
kinds = [t.get("kind") for t in ts]
for k in ("same-words", "other-words", "task"):
  if kinds.count(k) != 10:
    problems.append(f"testset: needs 10 '{k}' questions, has {kinds.count(k)}")
if kinds.count("no-answer") != 5 or sum(1 for t in ts if t.get("answer") is None) != 5:
  problems.append("testset: needs 5 'no-answer' questions with answer null")
bank10 = T / "banks" / "10k"
all_q = []
if bank10.exists():
  for f in ideas(bank10):
    m = front(f)
    if m.get("x-unfold-trial-role") in ("planted", "lookalike"):
      all_q += [str(q).lower() for q in m.get("x-unfold-questions") or []]
for t in ts:
  q = str(t.get("question", ""))
  if t.get("answer") is not None and not (bank10 / t["answer"]).exists():
    problems.append(f"testset answer does not exist in banks/10k: {t['answer']}")
  if t.get("kind") in ("other-words", "task") and t.get("answer") and (bank10 / t["answer"]).exists():
    if words(q) & words(str(front(bank10 / t["answer"]).get("title", ""))):
      problems.append(f"testset '{t['kind']}' question uses its idea's title words: {q}")
  qw = words(q)
  for aq in all_q:
    aw = words(aq)
    if q.lower() == aq or (qw and aw and len(qw & aw) / len(qw | aw) >= 0.6):
      problems.append(f"testset question too close to a stored question: {q!r} ~ {aq!r}")
      break
prompt = T / "testset-writer-prompt.md"
if not prompt.exists():
  problems.append("missing trials/testset-writer-prompt.md (the blind writer's exact prompt)")
elif "x-unfold-questions" in prompt.read_text(encoding="utf-8"):
  problems.append("the blind writer's prompt contains stored questions")

for msg in problems[:40]:
  print("  -", msg)
print("T9 PASS" if not problems else f"T9 FAIL ({len(problems)} problems)")
sys.exit(1 if problems else 0)
