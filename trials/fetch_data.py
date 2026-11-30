#!/usr/bin/env python3
"""Download crowd A: the first N MS MARCO v1 passages and their docTTTTTquery questions.

Streams each public gzip file over plain HTTP and stops after the first N records, so only a small prefix of each
file is downloaded. Writes trials/data/passages.jsonl.gz and trials/data/d2q.jsonl.gz (the published lines, unchanged)
and trials/data/sources.json (URLs, record counts, compressed bytes read).

Usage:
    fetch_data.py [--count N]
"""

from __future__ import annotations

import argparse
import gzip
import json
import pathlib
import sys
import urllib.request

DATA = pathlib.Path(__file__).resolve().parent / "data"
SOURCES = {
    "passages": "https://huggingface.co/datasets/Tevatron/msmarco-passage-corpus/resolve/main/corpus.jsonl.gz",
    "d2q": "https://huggingface.co/datasets/castorini/msmarco_v1_passage_doc2query-t5_expansions/resolve/main/d2q.jsonl.gz",
}
ID_KEYS = {"passages": "docid", "d2q": "id"}


class CountingReader:
    """Wraps a byte stream and counts the bytes read from it."""

    def __init__(self, raw):
        self.raw = raw
        self.count = 0

    def read(self, size=-1):
        chunk = self.raw.read(size)
        self.count += len(chunk)
        return chunk


def fetch(name: str, count: int) -> dict:
    """Streams one source and keeps its first `count` records, checking that ids run 0..count-1."""
    url = SOURCES[name]
    out = DATA / f"{name}.jsonl.gz"
    request = urllib.request.Request(url, headers={"User-Agent": "unfold-trials"})
    with urllib.request.urlopen(request) as response:
        counter = CountingReader(response)
        with gzip.GzipFile(fileobj=counter) as stream, gzip.open(out, "wb") as sink:
            for expected in range(count):
                line = stream.readline()
                if not line:
                    raise SystemExit(f"{name}: ended after {expected} records")
                got = json.loads(line)[ID_KEYS[name]]
                if str(got) != str(expected):
                    raise SystemExit(f"{name}: record {expected} has id {got}")
                sink.write(line)
    return {"url": url, "records": count, "compressed_bytes_read": counter.count,
            "file": out.name, "file_bytes": out.stat().st_size}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--count", type=int, default=100_000)
    args = parser.parse_args()
    DATA.mkdir(parents=True, exist_ok=True)
    report = {name: fetch(name, args.count) for name in SOURCES}
    (DATA / "sources.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
