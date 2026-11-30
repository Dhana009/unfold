#!/usr/bin/env python3
"""Proof for the "no summarizing" refinement of decision 0020. Coordinator-written; do not edit."""
import pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
problems = []
tpl = (ROOT / "plugin/skills/unfold-write/references/templates.md").read_text(encoding="utf-8")
skill = (ROOT / "plugin/skills/unfold-write/SKILL.md").read_text(encoding="utf-8").lower()
if re.search(r"one page at most|under a page|at most one page", tpl.lower() + skill):
  problems.append("the template or skill still limits a note to one page")
for needle, why in [("do not summarize", "a rule: do not summarize; keep every point of the source"),
                    ("coverage check", "a coverage check step: every point of the original is in the new note"),
                    ("self-contained", "each section self-contained")]:
  if needle not in skill:
    problems.append(f"writer SKILL.md must say: {why}")
note = (ROOT / "samples/bank/change-over-time/boiled-frog.md").read_text(encoding="utf-8")
def section(name):
  m = re.search(r"^## " + re.escape(name) + r".*?$(.*?)(?=^## |\Z)", note, re.M | re.S)
  return re.sub(r"\[\^[^\]]+\]", "", m.group(1)) if m else ""
for name, minimum in [("Problem", 80), ("Solution", 180), ("Why it works", 60), ("Other options and limits", 60), ("In practice", 80)]:
  n = len(re.findall(r"[A-Za-z']+", section(name)))
  if n < minimum:
    problems.append(f"boiled-frog.md: '{name}' has {n} words; a full section here needs at least {minimum}")
cov = ROOT / "samples/coverage/boiled-frog.md"
if not cov.exists():
  problems.append("missing the coverage check result: samples/coverage/boiled-frog.md (written by the coordinator from a separate reviewer)")
for p in problems: print("  -", p)
print("FULLNESS PASS" if not problems else f"FULLNESS FAIL ({len(problems)})")
sys.exit(1 if problems else 0)
