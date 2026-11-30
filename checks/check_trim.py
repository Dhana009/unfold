#!/usr/bin/env python3
"""Proof that Unfold keeps only its 4 sample notes (the owner's agreement, 2026-12-01). Coordinator-written; do not edit."""

import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
BANK = ROOT / "samples/bank"
KEEP = ["change-over-time/boiled-frog.md","change-over-time/hyrums-law.md","writing-it-down/docs-rot.md","rules-and-checks/automatic-checks.md"]
problems = []
ideas = sorted(str(p.relative_to(BANK)) for p in BANK.rglob("*.md")
               if "references" not in p.parts and p.name not in ("index.md", "log.md")
               and re.search(r"^type: ", p.read_text(encoding="utf-8"), re.M))
if ideas != sorted(KEEP):
  problems.append(f"samples/bank must hold exactly the 4 sample ideas, holds {ideas}")
for p in BANK.rglob("*.md"):
  for target in re.findall(r"\]\(([^)#\s]+\.md)", p.read_text(encoding="utf-8")):
    if target.startswith("http"):
      continue
    dest = (BANK / target.lstrip("/")) if target.startswith("/") else p.parent / target
    if not dest.resolve().exists():
      problems.append(f"{p.relative_to(BANK)}: link to a missing file {target}")
for folder in ("coverage", "source-check"):
  extra = sorted(f.stem for f in (ROOT / "samples" / folder).glob("*.md") if f.stem != "README") if (ROOT / "samples" / folder).exists() else []
  if extra != sorted(pathlib.Path(k).stem for k in KEEP):
    problems.append(f"samples/{folder} must hold the 4 samples' reports only: {extra}")
for script in ["checks/check_format.sh", "checks/check_fullness.py", "checks/check_cleanup.py", "checks/check_0022.py"]:
  cmd = ["bash", script] if script.endswith(".sh") else [sys.executable, script]
  r = subprocess.run(cmd, capture_output=True, text=True, cwd=ROOT)
  if r.returncode != 0:
    problems.append(f"{script} fails: {r.stdout.strip().splitlines()[-1] if r.stdout.strip() else r.stderr[-200:]}")
for m in problems:
  print("  -", m)
print("TRIM PASS" if not problems else f"TRIM FAIL ({len(problems)})")
sys.exit(1 if problems else 0)
