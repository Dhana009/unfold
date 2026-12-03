#!/usr/bin/env python3
"""Proof for task T3: the writer skill's questions step. Written by the coordinator before the build.

Rules from docs/design/design.md, "Problem 2", rows 2-6:
  1. the writer skill describes the step: x-unfold-questions, the character, the six kinds, about 10;
  2. a fixed examples file with at least 8 example questions, from DJ ideas that are not in samples/bank;
  3. every sample idea carries 8-12 questions in x-unfold-questions, no duplicates;
  4. at least 6 of each idea's questions share no word of 4+ letters with its title (other wordings).
"""

import pathlib
import re
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILL = ROOT / "plugin/skills/unfold-write/SKILL.md"
EXAMPLES = ROOT / "plugin/skills/unfold-write/references/question-examples.md"
BANK = ROOT / "samples/bank"


def front(path):
  text = path.read_text(encoding="utf-8")
  end = text.find("\n---", 4)
  return yaml.safe_load(text[4:end]) if text.startswith("---\n") and end > 0 else {}


def words(text):
  return {w for w in re.findall(r"[a-z']+", text.lower()) if len(w) >= 4}


def main():
  problems = []
  skill = SKILL.read_text(encoding="utf-8").lower() if SKILL.exists() else ""
  for needle in ["x-unfold-questions", "does not know its name", "comparison", "doubt", "problem"]:
    if needle not in skill:
      problems.append(f"writer SKILL.md does not mention: {needle!r}")
  if not re.search(r"about 10|around 10|ten questions|10 questions", skill):
    problems.append("writer SKILL.md does not say about 10 questions")
  if not EXAMPLES.exists():
    problems.append(f"missing {EXAMPLES.relative_to(ROOT)}")
  else:
    ex = EXAMPLES.read_text(encoding="utf-8")
    n = len(re.findall(r"\?\s*$", ex, flags=re.M))
    if n < 8:
      problems.append(f"question-examples.md has {n} questions, needs at least 8")
    for name in ("Hyrum", "Docs rot", "Automatic checks"):
      if name.lower() in ex.lower():
        problems.append(f"question-examples.md uses a sample idea ({name}); examples must come from other ideas")
  ideas = [p for p in sorted(BANK.rglob("*.md")) if p.name not in ("index.md", "log.md") and front(p).get("type")]
  if len(ideas) < 3:
    problems.append("fewer than 3 sample ideas")
  for p in ideas:
    meta = front(p)
    qs = meta.get("x-unfold-questions") or []
    name = p.relative_to(BANK)
    if not isinstance(qs, list) or not 8 <= len(qs) <= 12:
      problems.append(f"{name}: needs 8-12 questions, has {len(qs) if isinstance(qs, list) else 'not a list'}")
      continue
    if len({q.strip().lower() for q in qs}) != len(qs):
      problems.append(f"{name}: duplicate questions")
    tw = words(str(meta.get("title", "")))
    other = sum(1 for q in qs if not (words(q) & tw))
    if other < 6:
      problems.append(f"{name}: only {other} questions avoid the title's words, needs 6")
  for msg in problems:
    print("  -", msg)
  print("T3 PASS" if not problems else "T3 FAIL")
  return 1 if problems else 0


if __name__ == "__main__":
  sys.exit(main())
