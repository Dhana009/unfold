#!/usr/bin/env python3
"""Proof for the clean-up (decisions 0019, 0020, 0021). Written by the coordinator before the build.

1. No private path or personal name anywhere that will be published (all files git does not ignore, except upstream/
   and checks/, which the coordinator cleans).
2. .dispatch/ (internal working briefs) is git-ignored.
3. The search log rows behind Unfold live inside the repository (docs/searches.md).
4. All 4 sample notes use the pattern form, cite only public URLs or /references/ files, and each has a coverage check.
5. The writer skill has the split-by-idea rule and the link rule; validate.py has U206 and a --complete mode.
"""
import pathlib, re, subprocess, sys
import yaml
ROOT = pathlib.Path(__file__).resolve().parent.parent
PRIVATE = re.compile(r"/Users/|~/personal|learning-mode|file://|\bDJ\b|\bDJ's\b")
HEAD = ["Problem", "Solution", "Why it works", "Other options and limits", "In practice", "Related"]
problems = []
files = subprocess.run(["git", "ls-files", "--others", "--cached", "--exclude-standard"], cwd=ROOT, capture_output=True, text=True).stdout.split("\n")
for f in files:
  if not f or f.startswith(("upstream/", "checks/")):
    continue
  p = ROOT / f
  if not p.is_file() or p.suffix in (".sqlite", ".gz"):
    continue
  try:
    t = p.read_text(encoding="utf-8")
  except (UnicodeDecodeError, OSError):
    continue
  m = PRIVATE.search(t)
  if m:
    problems.append(f"{f}: private path or name {m.group(0)!r}")
if subprocess.run(["git", "check-ignore", "-q", ".dispatch/problem-1.md"], cwd=ROOT).returncode != 0:
  problems.append(".dispatch/ must be git-ignored (internal working briefs)")
if not (ROOT / "docs/searches.md").exists():
  problems.append("missing docs/searches.md (the search log rows behind Unfold, inside the repository)")
bank = ROOT / "samples/bank"
for note in ["change-over-time/boiled-frog.md", "change-over-time/hyrums-law.md", "writing-it-down/docs-rot.md", "rules-and-checks/automatic-checks.md"]:
  p = bank / note
  t = p.read_text(encoding="utf-8")
  body = t[t.find("\n---", 4) + 4:]
  pos = [body.find(f"## {h}") for h in HEAD]
  if -1 in pos or pos != sorted(pos):
    problems.append(f"{note}: needs the pattern-form headings in order")
  meta = yaml.safe_load(t[4:t.find("\n---", 4)])
  for s in meta.get("sources") or []:
    r = str(s.get("resource", ""))
    if not (r.startswith("https://") or (r.startswith("/references/") and (bank / r.lstrip("/")).exists())):
      problems.append(f"{note}: source {s.get('id')} is not a public URL or a saved /references/ file")
  cov = ROOT / "samples/coverage" / pathlib.Path(note).name
  if not cov.exists():
    problems.append(f"missing coverage check samples/coverage/{pathlib.Path(note).name}")
skill = (ROOT / "plugin/skills/unfold-write/SKILL.md").read_text(encoding="utf-8").lower()
for needle, why in [('"and"', 'the "and" test for one idea per note'), ("one line", "one line plus an exact link for another idea"), ("case", "case notes for worked examples used by several notes")]:
  if needle not in skill:
    problems.append(f"writer SKILL.md must cover: {why}")
v = (ROOT / "plugin/skills/unfold-write/scripts/validate.py").read_text(encoding="utf-8")
if "U206" not in v or "--complete" not in v:
  problems.append("validate.py needs U206 (a related idea named but not linked) and a --complete mode that makes U206 and broken links errors")
for m in problems[:40]:
  print("  -", m)
print("CLEANUP PASS" if not problems else f"CLEANUP FAIL ({len(problems)})")
sys.exit(1 if problems else 0)
