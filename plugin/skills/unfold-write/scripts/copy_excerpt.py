#!/usr/bin/env python3
"""Copy source excerpts that already exist as files into a bank, as Reference files.

Typing an excerpt out again costs a model turn per file and can change a quote;
copying costs nothing and keeps every word (the issue of 2026-12-02,
docs/issues/2026-12-02-writing-a-topic-is-slow.md). The writer lists each
excerpt once in a small plan file and this script writes them all:

    python3 copy_excerpt.py <bank-root> <plan.yaml> --by <tool>/<model>

The plan is a YAML list, one entry per excerpt:

    - from: <path of the existing excerpt file>
      to: references/<topic>/<name>.md          # inside the bank, under references/
      title: "Excerpt: <source title>"
      description: "Use when <...>"
      tags: [reference, <topic>]
      source:
        resource: https://<public page>
        title: "<full title, author, year; licence>"

Each file gets the Reference frontmatter of references/templates.md, then the
excerpt's text exactly as it is, with its first "# " heading replaced by the
title and any frontmatter of its own left out. Lines that look like a path on
someone's machine (/Users/, /home/, ~/, C:\\) are listed so the writer can remove
them (rule 8): the files are written, and the script exits 1.

Exit codes: 0 all copied and clean, 1 copied but some lines need cleaning,
2 nothing written (bad plan, a missing source, a target outside references/,
or a target that exists without --overwrite).
"""

from __future__ import annotations

import argparse
import dataclasses
import datetime
import pathlib
import re
import sys

import yaml

PRIVATE_PATH = re.compile(r"(/Users/|/home/|~/|[A-Za-z]:\\\\)")
REQUIRED = ("from", "to", "title", "description", "source")


class PlanError(Exception):
    """The plan cannot be carried out; nothing is written."""


@dataclasses.dataclass
class Excerpt:
    """One planned copy: where the text comes from, where it goes, and its header."""

    source_file: pathlib.Path
    target: pathlib.Path
    header: dict


def body_of(text: str, title: str) -> str:
    """Returns the excerpt's text without its own frontmatter, its first "# " heading set to title."""
    if text.startswith("---\n"):
        end = text.find("\n---\n", 4)
        if end != -1:
            text = text[end + 5:]
    lines = text.lstrip("\n").splitlines()
    for number, line in enumerate(lines):
        if line.startswith("# "):
            lines[number] = f"# {title}"
            break
    else:
        lines.insert(0, f"# {title}\n")
    return "\n".join(lines).rstrip("\n") + "\n"


def read_plan(bank: pathlib.Path, plan: pathlib.Path, actor: str, overwrite: bool) -> list[Excerpt]:
    """Checks every entry of the plan and returns the copies to make; raises PlanError on any problem."""
    entries = yaml.safe_load(plan.read_text(encoding="utf-8"))
    if not isinstance(entries, list) or not entries:
        raise PlanError(f"{plan}: the plan must be a non-empty YAML list")
    references = (bank / "references").resolve()
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    excerpts, targets = [], set()
    for number, entry in enumerate(entries, start=1):
        missing = [key for key in REQUIRED if not isinstance(entry, dict) or not entry.get(key)]
        if missing:
            raise PlanError(f"entry {number}: missing {', '.join(missing)}")
        source = entry["source"]
        if not isinstance(source, dict) or not source.get("resource") or not source.get("title"):
            raise PlanError(f"entry {number}: source needs resource and title")
        source_file = (plan.parent / pathlib.Path(entry["from"]).expanduser()).resolve()
        if not source_file.is_file():
            raise PlanError(f"entry {number}: no file at {source_file}")
        target = (bank / entry["to"]).resolve()
        if references not in target.parents or target.suffix != ".md":
            raise PlanError(f"entry {number}: {entry['to']} must be a .md file under references/")
        if target in targets:
            raise PlanError(f"entry {number}: {entry['to']} is planned twice")
        if target.exists() and not overwrite:
            raise PlanError(f"entry {number}: {entry['to']} exists; pass --overwrite to replace it")
        targets.add(target)
        header = {
            "type": "Reference",
            "title": str(entry["title"]),
            "description": str(entry["description"]),
            "tags": [str(tag) for tag in entry.get("tags") or ["reference"]],
            "generated": {"by": actor, "at": now},
            "sources": [{"id": "original", "resource": str(source["resource"]), "title": str(source["title"])}],
        }
        excerpts.append(Excerpt(source_file, target, header))
    return excerpts


def write_excerpt(excerpt: Excerpt) -> list[str]:
    """Writes one Reference file and returns its lines that look like a private path, as "path:line: text"."""
    text = body_of(excerpt.source_file.read_text(encoding="utf-8"), excerpt.header["title"])
    front = yaml.safe_dump(excerpt.header, sort_keys=False, allow_unicode=True, width=1000)
    excerpt.target.parent.mkdir(parents=True, exist_ok=True)
    excerpt.target.write_text(f"---\n{front}---\n\n{text}", encoding="utf-8")
    return [f"{excerpt.target}:{number}: {line.strip()}"
            for number, line in enumerate(text.splitlines(), start=1) if PRIVATE_PATH.search(line)]


def main(argv: list[str] | None = None) -> int:
    """Copies every planned excerpt; see the module docstring for the exit codes."""
    parser = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    parser.add_argument("bank", type=pathlib.Path, help="the bank root")
    parser.add_argument("plan", type=pathlib.Path, help="the YAML plan of excerpts to copy")
    parser.add_argument("--by", required=True, help='the actor for generated.by, such as "claude-code/<model>"')
    parser.add_argument("--overwrite", action="store_true", help="replace targets that exist")
    args = parser.parse_args(argv)
    try:
        excerpts = read_plan(args.bank, args.plan, args.by, args.overwrite)
    except (PlanError, OSError, yaml.YAMLError) as error:
        print(f"copy_excerpt: nothing written: {error}", file=sys.stderr)
        return 2
    private = [line for excerpt in excerpts for line in write_excerpt(excerpt)]
    print(f"copied {len(excerpts)} excerpt(s) into {args.bank}")
    if private:
        print("lines that look like a path on someone's machine; remove them (rule 8):")
        print("\n".join(private))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
