#!/usr/bin/env python3
"""Proof for decision 0022: search returns ideas, not source excerpts. Written by the coordinator; do not edit.

Builds the search index on a copy of the sample bank and checks that no type: Reference file is in the results, that
"What is Hyrum's Law?" finds Hyrum's Law first without the hand-added tag, and that the tests pass.
"""

import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
BANK = ROOT / "samples/bank"
SCRIPTS = ROOT / "plugin/skills/unfold-read/scripts"
QUERIES = ["What is Hyrum's Law?", "boiled frog", "docs rot owner last checked", "one-job guard", "study notes",
           "rule or tip", "lines of code"]
problems = []

hyrum = (BANK / "change-over-time/hyrums-law.md").read_text(encoding="utf-8")
tags = re.search(r"^tags: \[(.*)\]", hyrum, re.M)
if tags and "hyrums-law" in [t.strip() for t in tags.group(1).split(",")]:
  problems.append("hyrums-law.md still carries the hand-added tag 'hyrums-law' (the patch)")

ideas = sorted(str(p.relative_to(BANK)) for p in BANK.rglob("*.md")
               if "references" not in p.parts and p.name not in ("index.md", "log.md")
               and re.search(r"^type: (?!Reference)", p.read_text(encoding="utf-8"), re.M))
with tempfile.TemporaryDirectory() as tmp:
  copy = pathlib.Path(tmp) / "bank"
  shutil.copytree(BANK, copy)
  out = subprocess.run([sys.executable, SCRIPTS / "build_search.py", copy], capture_output=True, text=True)
  m = re.search(r"Indexed (\d+)", out.stdout)
  if not m or int(m.group(1)) != len(ideas):
    problems.append(f"index should hold the {len(ideas)} ideas and case notes only: {out.stdout.strip()[:120]}")
  for q in QUERIES:
    res = subprocess.run([sys.executable, SCRIPTS / "search.py", copy, q], capture_output=True, text=True).stdout
    ids = [line.split(" | ")[0] for line in res.splitlines() if " | " in line]
    if any(i.startswith("references/") for i in ids):
      problems.append(f"search {q!r} returns a source excerpt: {[i for i in ids if i.startswith('references/')]}")
    if q == "What is Hyrum's Law?" and (not ids or ids[0] != "change-over-time/hyrums-law.md"):
      problems.append(f"search {q!r} must return Hyrum's Law first, got {ids[:3]}")
tests = subprocess.run([sys.executable, "-m", "pytest", "-q", ROOT / "tests"], capture_output=True, text=True, cwd=ROOT)
if tests.returncode != 0:
  problems.append("tests fail: " + tests.stdout.strip().splitlines()[-1])
if list(BANK.glob(".unfold-search.sqlite*")):
  problems.append("a search index was left in samples/bank")
for p in problems:
  print("  -", p)
print("0022 PASS" if not problems else f"0022 FAIL ({len(problems)})")
sys.exit(1 if problems else 0)
