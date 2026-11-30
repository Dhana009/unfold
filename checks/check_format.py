#!/usr/bin/env python3
"""Proof for the format step (decisions 0019, 0020, 0021). Written by the coordinator before the build.

Checks the writer's Idea template and rules, and the model note samples/bank/change-over-time/boiled-frog.md.
"""

import pathlib
import re
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
BANK = ROOT / "samples/bank"
NOTE = BANK / "change-over-time/boiled-frog.md"
TPL = ROOT / "plugin/skills/unfold-write/references/templates.md"
SKILL = ROOT / "plugin/skills/unfold-write/SKILL.md"
HEADINGS = ["Problem", "Solution", "Why it works", "Other options and limits", "In practice", "Related"]
PRIVATE = re.compile(r"/Users/|~/personal|learning-mode|file://|\bDJ\b")
problems = []

tpl = TPL.read_text(encoding="utf-8")
i = tpl.find("## Idea")
idea_tpl = tpl[i:tpl.find("\n## ", i + 5)] if i >= 0 else ""
pos = [idea_tpl.find(f"## {h}") for h in HEADINGS]
if -1 in pos or pos != sorted(pos):
  problems.append(f"templates.md Idea template must have the headings in order: {HEADINGS}")
if "file://" in tpl:
  problems.append("templates.md still tells writers to use file:// sources")
skill = SKILL.read_text(encoding="utf-8").lower()
for needle, why in [("references/", "sources kept inside the bank under references/"),
                    ("licence", "copy only what the licence allows"),
                    ("own words", "otherwise write it in your own words"),
                    ("problem", "state the problem"), ("solution", "state the solution")]:
  if needle not in skill:
    problems.append(f"writer SKILL.md must cover: {why}")
if "file://" in SKILL.read_text(encoding="utf-8"):
  problems.append("writer SKILL.md still mentions file:// sources")

text = NOTE.read_text(encoding="utf-8")
end = text.find("\n---", 4)
meta = yaml.safe_load(text[4:end])
body = text[end + 4:]
pos = [body.find(f"## {h}") for h in HEADINGS]
if -1 in pos or pos != sorted(pos):
  problems.append(f"boiled-frog.md must have the headings in order: {HEADINGS}")
if PRIVATE.search(text):
  problems.append(f"boiled-frog.md has a private path or name: {PRIVATE.search(text).group(0)!r}")
ids = set()
for s in meta.get("sources") or []:
  ids.add(s.get("id"))
  r = str(s.get("resource", ""))
  if r.startswith("https://"):
    continue
  if not (r.startswith("/references/") and (BANK / r.lstrip("/")).exists()):
    problems.append(f"source {s.get('id')}: resource must be a public https URL or an existing /references/ file: {r}")
  for k in ("title",):
    if not s.get(k):
      problems.append(f"source {s.get('id')}: needs a title")
labels = set(re.findall(r"\[\^([a-z0-9-]+)\]", body))
if labels - ids:
  problems.append(f"footnote labels without a source: {sorted(labels - ids)}")
for ref in (BANK / "references").rglob("*") if (BANK / "references").exists() else []:
  if ref.is_file() and PRIVATE.search(ref.read_text(encoding="utf-8", errors="ignore")):
    problems.append(f"{ref.relative_to(ROOT)} has a private path or name")
for m in problems:
  print("  -", m)
print("FORMAT PASS" if not problems else f"FORMAT FAIL ({len(problems)})")
sys.exit(1 if problems else 0)
