#!/usr/bin/env python3
"""Build the T9 test banks: crowd A filler plus the owner's 30 trial ideas.

For each size, the script writes trials/banks/<name>/ from scratch:

  * crowd/cNNN/pNNNNNN.md, one idea file per MS MARCO v1 passage (ids 0 to
    size-1), 1,000 files per topic folder. Title: the first words of the
    passage. Description: the passage. x-unfold-questions: the first 10
    distinct published docTTTTTquery questions; when a passage has fewer than
    10 distinct ones (21 of the first 100,000), its list is filled up to 10
    with the published repeats, in published order.
    x-unfold-trial-role: crowd.
  * the 30 files of trials/ideas/ (10 planted, 20 look-alikes), unchanged, in
    folders named after their knowledge-map topic.
  * topics.yaml and a root index.md, then every index.md via the writer
    skill's build_index.py.

The inputs come from fetch_data.py (trials/data/). The output is the same
bytes on every run.

Usage:
    make_banks.py [--only 10k|100k]
"""

from __future__ import annotations

import argparse
import gzip
import json
import pathlib
import shutil
import subprocess
import sys

import yaml

TRIALS = pathlib.Path(__file__).resolve().parent
DATA = TRIALS / "data"
IDEAS = TRIALS / "ideas"
BANKS = TRIALS / "banks"
BUILD_INDEX = TRIALS.parent / "plugin" / "skills" / "unfold-write" / "scripts" / "build_index.py"
SIZES = {"10k": 10_000, "100k": 100_000}
PER_FOLDER = 1_000
QUESTIONS = 10
TITLE_WORDS = 8
CORPUS_URL = "https://huggingface.co/datasets/Tevatron/msmarco-passage-corpus"
D2Q_URL = "https://huggingface.co/datasets/castorini/msmarco_v1_passage_doc2query-t5_expansions"


def yaml_str(text: str) -> str:
    """Writes text as a YAML double-quoted scalar, escaping what YAML cannot hold raw."""
    out = []
    for char in text:
        code = ord(char)
        if char in ('"', "\\"):
            out.append("\\" + char)
        elif char == "\t" or 0x20 <= code <= 0x7E or 0xA0 <= code <= 0xD7FF or 0xE000 <= code <= 0xFFFD \
                or 0x10000 <= code <= 0x10FFFF:
            out.append(char)
        elif code <= 0xFFFF:
            out.append(f"\\u{code:04x}")
        else:
            out.append(f"\\U{code:08x}")
    return '"' + "".join(out) + '"'


def one_line(text: str) -> str:
    return " ".join(text.split())


def title_of(passage: str) -> str:
    words = passage.split()[:TITLE_WORDS]
    title = " ".join(words).rstrip(".,;:")
    return title + ("…" if len(passage.split()) > TITLE_WORDS else "")


def first_questions(predicted: list[str]) -> list[str]:
    """The first 10 distinct questions; filled up with published repeats when fewer exist."""
    cleaned = [one_line(q) for q in predicted if one_line(q)]
    distinct = list(dict.fromkeys(cleaned))[:QUESTIONS]
    extra = iter(cleaned)
    while len(distinct) < QUESTIONS:
        distinct.append(next(extra))
    return distinct


def crowd_file(pid: int, passage: str, questions: list[str]) -> str:
    lines = [
        "---",
        "type: Idea",
        f"title: {yaml_str(title_of(passage))}",
        f"description: {yaml_str(passage)}",
        "x-unfold-questions:",
        *(f"  - {yaml_str(q)}" for q in questions),
        "sources:",
        "  - id: msmarco",
        f"    resource: {CORPUS_URL}",
        f'    title: "MS MARCO v1 passage {pid}"',
        "  - id: d2q",
        f"    resource: {D2Q_URL}",
        f'    title: "docTTTTTquery questions for passage {pid}"',
        "x-unfold-trial-role: crowd",
        f"x-unfold-msmarco-id: {pid}",
        "---",
        "",
        passage,
        "",
    ]
    return "\n".join(lines)


def read_crowd(count: int):
    """Yields (id, passage, questions) for ids 0..count-1, checking that both files agree."""
    with gzip.open(DATA / "passages.jsonl.gz", "rt", encoding="utf-8") as passages, \
            gzip.open(DATA / "d2q.jsonl.gz", "rt", encoding="utf-8") as d2q:
        for pid in range(count):
            passage = json.loads(passages.readline())
            questions = json.loads(d2q.readline())
            if int(passage["docid"]) != pid or int(questions["id"]) != pid:
                raise SystemExit(f"record {pid}: ids {passage['docid']} and {questions['id']} do not match")
            yield pid, one_line(passage["text"]), first_questions(questions["predicted_queries"])


def dj_files() -> list[pathlib.Path]:
    return sorted(p for p in IDEAS.rglob("*.md") if p.name not in ("index.md", "log.md"))


def build_bank(name: str, count: int) -> None:
    bank = BANKS / name
    if bank.exists():
        shutil.rmtree(bank)
    bank.mkdir(parents=True)
    folders = (count + PER_FOLDER - 1) // PER_FOLDER
    for pid, passage, questions in read_crowd(count):
        target = bank / "crowd" / f"c{pid // PER_FOLDER:03d}" / f"p{pid:06d}.md"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(crowd_file(pid, passage, questions), encoding="utf-8")
    for source in dj_files():
        target = bank / source.relative_to(IDEAS)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(source.read_bytes())

    topics = yaml.safe_load((IDEAS / "topics.yaml").read_text(encoding="utf-8"))
    lines = ["# One line per topic folder: <folder path>: <one-line purpose>. build_index.py reads it."]
    lines += [f"{key}: {yaml_str(value)}" for key, value in sorted(topics.items())]
    lines.append('crowd: "Filler: MS MARCO v1 passages with their published docTTTTTquery questions (crowd A)."')
    for folder in range(folders):
        first, last = folder * PER_FOLDER, min((folder + 1) * PER_FOLDER, count) - 1
        lines.append(f'crowd/c{folder:03d}: "MS MARCO v1 passages {first} to {last}."')
    (bank / "topics.yaml").write_text("\n".join(lines) + "\n", encoding="utf-8")
    (bank / "index.md").write_text(
        "---\n"
        'okf_version: "0.3"\n'
        f'title: "Unfold trial bank {name}"\n'
        f'description: "Use when running the T10 search test; {count:,} MS MARCO passages as filler and 30 of the'
        " trial ideas (10 of the owner's, planted, and 20 look-alikes).\"\n"
        "---\n",
        encoding="utf-8")
    subprocess.run([sys.executable, str(BUILD_INDEX), str(bank)], check=True, stdout=subprocess.DEVNULL)
    print(f"{name}: {count} crowd + {len(dj_files())} trial ideas in {bank}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--only", choices=sorted(SIZES))
    args = parser.parse_args()
    for name, count in SIZES.items():
        if args.only in (None, name):
            build_bank(name, count)
    return 0


if __name__ == "__main__":
    sys.exit(main())
