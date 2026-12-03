#!/usr/bin/env python3
"""Checks Unfold's own rules on every idea file of a bank.

Written by the coordinator before the build. The rules come from docs/design/design.md:
  1. the description says when to use the idea (contains "Use when");
  2. the idea names at least one source, and a file:// source exists on disk;
  3. no "verified" entry: only DJ confirms an idea (study.md, writer rule 4);
  4. "generated.by" names the agent that wrote it;
  5. the bank root index.md declares okf_version "0.3", a title and a description.
Exit 0 when every rule holds, 1 otherwise.
"""

import pathlib
import sys
import urllib.parse

import yaml


def front(path):
  text = path.read_text(encoding="utf-8")
  if not text.startswith("---\n"):
    return None
  end = text.find("\n---", 4)
  if end == -1:
    return None
  data = yaml.safe_load(text[4:end])
  return data if isinstance(data, dict) else None


def main(argv):
  root = pathlib.Path(argv[1])
  problems = []
  root_meta = front(root / "index.md") if (root / "index.md").exists() else None
  if not root_meta or str(root_meta.get("okf_version")) != "0.3" or not root_meta.get("title") \
      or not root_meta.get("description"):
    problems.append("root index.md needs okf_version \"0.3\", title and description")
  count = 0
  for path in sorted(root.rglob("*.md")):
    if path.name in ("index.md", "log.md"):
      continue
    meta = front(path)
    if not meta or not meta.get("type"):
      continue
    count += 1
    name = path.relative_to(root)
    if "use when" not in str(meta.get("description", "")).lower():
      problems.append(f"{name}: description does not say 'Use when'")
    sources = meta.get("sources") or []
    if not sources:
      problems.append(f"{name}: no sources")
    for src in sources:
      res = str((src or {}).get("resource", ""))
      if res.startswith("file://"):
        local = pathlib.Path(urllib.parse.unquote(urllib.parse.urlparse(res).path))
        if not local.exists():
          problems.append(f"{name}: source file missing: {local}")
    if meta.get("verified"):
      problems.append(f"{name}: has a verified entry; only DJ verifies")
    gen = meta.get("generated") or {}
    if not isinstance(gen, dict) or not gen.get("by"):
      problems.append(f"{name}: generated.by missing")
  if count == 0:
    problems.append("no idea files found")
  for p in problems:
    print("  -", p)
  return 1 if problems else 0


if __name__ == "__main__":
  sys.exit(main(sys.argv))
