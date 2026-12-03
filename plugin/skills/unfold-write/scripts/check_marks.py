#!/usr/bin/env python3
"""Record the readers' marks for a topic, pick the spot-check sample, and compute the gate.

Steps 3 to 5 of the v2 writing side (docs/design/design-v2.md, decision 0028).
Models only name sentence numbers; this script keeps them in one reading record
per source and does all the counting, so no model marks its own work.

    python3 check_marks.py mark <records> <topic> <source> --reader a|b|spot --piece N --marks '{"q1": [3, 4]}'
    python3 check_marks.py sample <records> <topic>
    python3 check_marks.py gate <records> <topic>

<records> is the records folder: forms/<topic>.yaml and reading/<source>.json.
It is never the library: the library's sources are only read. The form names
the library, the topic's sources (paths inside the library), its questions
(each vital or not) and its known items (an exact phrase each must turn up in).
Marks of {} mean "nothing here". A mark naming a sentence outside its piece,
or a question the form lacks, is refused. Marks go in under a lock; a source edited after reading fails the gate.

The gate ("How the gate is counted" in the design): a vital item is a run of
neighbouring sentences marked for one vital question in one piece, by either
reader. Found is their count. The spot-check reader rereads a random sample of
all the topic's pieces (10%, at least spot_min); each vital item it marks that
shares no sentence with the readers' items is missed; estimated missed = those
x (all pieces / sampled), rounded up. Sampling all pieces, not only the ones
with nothing marked, also catches a sentence skipped in a piece where other
sentences were marked (found by the first pilot, 2026-12-03). The topic passes when
found / (found + estimated missed) is at least found_rate_target (settings,
90%), every known item is inside a marked vital sentence, both readers read
every piece and the spot-check read its whole sample. The two readers' overlap
is reported for information only.

Exit codes: 0 done (gate: passed), 1 gate failed, 2 a bad form, mark or path.
"""

from __future__ import annotations

import argparse
import contextlib
import fcntl
import hashlib
import json
import math
import pathlib
import random
import sys

import yaml

from cut_source import SourceError, cut, load_settings, sentences, read_source

READERS = ("a", "b")
SPOT = "spot"


class RecordError(Exception):
    """A form, mark or path that cannot be used."""


def load_form(records: pathlib.Path, topic: str) -> dict:
    """Returns the topic's form, with the library resolved; raises RecordError when it is malformed."""
    path = records / "forms" / f"{topic}.yaml"
    try:
        form = yaml.safe_load(path.read_text(encoding="utf-8"))
    except (OSError, yaml.YAMLError) as error:
        raise RecordError(f"{path}: cannot read the form ({error})") from error
    if not isinstance(form, dict):
        raise RecordError(f"{path}: the form is not a mapping")
    for key in ("library", "sources", "questions"):
        if not form.get(key):
            raise RecordError(f"{path}: the form has no {key}")
    library = pathlib.Path(form["library"]).expanduser()
    form["library"] = library if library.is_absolute() else (records / library).resolve()
    form.setdefault("known_items", [])
    ids = [q.get("id") for q in form["questions"]]
    if len(set(ids)) != len(ids) or not all(isinstance(i, str) and i for i in ids):
        raise RecordError(f"{path}: every question needs its own id")
    return form


def record_path(records: pathlib.Path, source: str) -> pathlib.Path:
    """Returns the reading record's file for a source path inside the library."""
    return records / "reading" / (source.replace("/", "--") + ".json")


def load_record(records: pathlib.Path, source: str) -> dict:
    """Returns a source's reading record, or a new empty one."""
    path = record_path(records, source)
    if path.exists():
        return json.loads(path.read_text(encoding="utf-8"))
    return {"source": source, "topics": {}}


def save_record(records: pathlib.Path, record: dict) -> None:
    """Writes a reading record, keys sorted, so the same marks give the same file."""
    path = record_path(records, record["source"])
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(record, indent=1, sort_keys=True) + "\n", encoding="utf-8")


@contextlib.contextmanager
def record_lock(records: pathlib.Path):
    """Holds an exclusive lock while a reading record is read, changed and written."""
    (records / "reading").mkdir(parents=True, exist_ok=True)
    with open(records / "reading" / ".lock", "w", encoding="utf-8") as handle:
        fcntl.flock(handle, fcntl.LOCK_EX)
        yield  # the lock goes with the closed file


def fingerprint(form: dict, source: str) -> str:
    """Returns a sha256 of the source's cut (piece size and sentences): marks are valid only for this text."""
    try:
        text = sentences(read_source(form["library"] / source))
    except SourceError as error:
        raise RecordError(str(error)) from error
    return hashlib.sha256(json.dumps([load_settings()["piece_words"], text]).encode("utf-8")).hexdigest()


def stale_sources(form: dict, records: pathlib.Path) -> list[str]:
    """Returns the topic's sources whose reading record was made for other text than the source holds now."""
    return [s for s in form["sources"] if load_record(records, s).get("fingerprint") not in (None, fingerprint(form, s))]


def source_pieces(form: dict, source: str) -> list[dict]:
    """Returns the cut pieces of one of the topic's sources."""
    if source not in form["sources"]:
        raise RecordError(f"{source}: not one of the topic's sources")
    try:
        return cut(form["library"] / source, load_settings()["piece_words"])["pieces"]
    except SourceError as error:
        raise RecordError(str(error)) from error


def mark(records: pathlib.Path, topic: str, source: str, reader: str, piece: int, marks: dict) -> dict:
    """Checks one reader's marks for one piece and stores them; returns the stored marks."""
    form = load_form(records, topic)
    pieces = source_pieces(form, source)
    match = [p for p in pieces if p["n"] == piece]
    if not match:
        raise RecordError(f"{source}: no piece {piece} (it has {len(pieces)})")
    first, last = match[0]["first"], match[0]["last"]
    known_questions = {q["id"] for q in form["questions"]}
    if not isinstance(marks, dict):
        raise RecordError("marks must be a mapping of question id to sentence numbers")
    clean = {}
    for question, numbers in marks.items():
        if question not in known_questions:
            raise RecordError(f"no question {question} in the form")
        if not isinstance(numbers, list) or not all(isinstance(n, int) for n in numbers):
            raise RecordError(f"{question}: sentence numbers must be a list of whole numbers")
        outside = [n for n in numbers if not first <= n <= last]
        if outside:
            raise RecordError(f"{question}: sentence {outside[0]} is not in piece {piece} ({first}-{last})")
        if numbers:
            clean[question] = sorted(set(numbers))
    now = fingerprint(form, source)
    with record_lock(records):  # readers a and b mark side by side: one read-change-write at a time
        record = load_record(records, source)
        if record.get("fingerprint", now) != now:
            raise RecordError(f"{source}: changed after reading; delete {record_path(records, source)}, read again")
        record["fingerprint"] = now
        entry = record["topics"].setdefault(topic, {})
        if reader == SPOT and piece not in entry.get("sample", []):
            raise RecordError(f"{source}: piece {piece} is not in the spot-check sample")
        entry.setdefault(reader, {})[str(piece)] = clean
        save_record(records, record)
    return clean


def vital_ids(form: dict) -> set[str]:
    """Returns the ids of the vital questions."""
    return {q["id"] for q in form["questions"] if q.get("vital")}


def runs(numbers: list[int]) -> list[list[int]]:
    """Splits sorted sentence numbers into runs of neighbours."""
    result: list[list[int]] = []
    for number in sorted(set(numbers)):
        if result and number == result[-1][-1] + 1:
            result[-1].append(number)
        else:
            result.append([number])
    return result


def items(marks_by_reader: list[dict], vital: set[str]) -> list[tuple[str, list[int]]]:
    """Returns the vital items of one piece: (question, run) over the union of the given readers' marks."""
    found = []
    for question in sorted(vital):
        numbers = [n for marks in marks_by_reader for n in marks.get(question, [])]
        found.extend((question, run) for run in runs(numbers))
    return found


def all_pieces(form: dict) -> list[tuple[str, int]]:
    """Returns (source, piece) for every piece of the topic's sources."""
    return [(source, piece["n"]) for source in form["sources"] for piece in source_pieces(form, source)]


def sample(records: pathlib.Path, topic: str) -> list[tuple[str, int]]:
    """Picks the spot-check sample once, from all the topic's pieces, stores it in the reading records and returns it."""
    form = load_form(records, topic)
    unread = unread_pieces(form, records, topic, READERS)
    if unread:
        raise RecordError(f"{len(unread)} piece(s) not read by both readers yet, first {unread[0][0]} piece {unread[0][1]}")
    settings = load_settings()
    pool = all_pieces(form)
    size = min(len(pool), max(settings["spot_min"], math.ceil(len(pool) * settings["spot_share"])))
    chosen = sorted(random.Random(f"{topic}:{len(pool)}").sample(pool, size))
    by_source: dict[str, list[int]] = {}
    for source, piece in chosen:
        by_source.setdefault(source, []).append(piece)
    for source in form["sources"]:
        record = load_record(records, source)
        record["topics"].setdefault(topic, {})["sample"] = by_source.get(source, [])
        save_record(records, record)
    return chosen


def unread_pieces(form: dict, records: pathlib.Path, topic: str, readers: tuple[str, ...]) -> list[tuple[str, int]]:
    """Returns (source, piece) for every piece some of the given readers have not marked."""
    missing = []
    stale = stale_sources(form, records)  # marks made for other text count as no marks
    for source in form["sources"]:
        entry = load_record(records, source)["topics"].get(topic, {})
        for piece in source_pieces(form, source):
            if source in stale or any(str(piece["n"]) not in entry.get(r, {}) for r in readers):
                missing.append((source, piece["n"]))
    return missing


def known_found(form: dict, records: pathlib.Path, topic: str) -> dict[str, bool]:
    """Returns, per known item, whether its phrase is inside a sentence either reader marked for a vital question."""
    vital = vital_ids(form)
    result = {}
    for item in form["known_items"]:
        source, phrase = item.get("source"), str(item.get("phrase", "")).lower()
        found = False
        if source in form["sources"] and phrase:
            entry = load_record(records, source)["topics"].get(topic, {})
            numbers = {n for r in READERS for marks in entry.get(r, {}).values()
                       for q, ns in marks.items() if q in vital for n in ns}
            text = sentences(read_source(form["library"] / source))
            found = any(phrase in text[n - 1].lower() for n in numbers if 0 < n <= len(text))
        result[str(item.get("id"))] = found
    return result


def gate(records: pathlib.Path, topic: str) -> dict:
    """Returns the gate report for a topic; report["passed"] is the verdict."""
    form = load_form(records, topic)
    settings = load_settings()
    vital = vital_ids(form)
    if not vital:
        raise RecordError("the form marks no question vital")
    found, both, per_reader = 0, 0, {"a": 0, "b": 0}
    spot_items, sampled, sample_unread = 0, 0, []
    for source in form["sources"]:
        entry = load_record(records, source)["topics"].get(topic, {})
        for piece in source_pieces(form, source):
            key = str(piece["n"])
            marks = {r: entry.get(r, {}).get(key, {}) for r in READERS}
            union = items(list(marks.values()), vital)
            found += len(union)
            for r in READERS:
                per_reader[r] += len(items([marks[r]], vital))
            sets = {r: {(q, n) for q in vital for n in marks[r].get(q, [])} for r in READERS}
            both += sum(1 for question, run in union
                        if all(any((question, n) in sets[r] for n in run) for r in READERS))
        for piece in entry.get("sample", []):
            sampled += 1
            spot = entry.get(SPOT, {}).get(str(piece))
            if spot is None:
                sample_unread.append((source, piece))
                continue
            readers_marked = {(q, n) for r in READERS for q in vital
                              for n in entry.get(r, {}).get(str(piece), {}).get(q, [])}
            spot_items += sum(1 for question, run in items([spot], vital)
                              if not any((question, n) in readers_marked for n in run))
    pool = len(all_pieces(form))
    missed = math.ceil(spot_items * pool / sampled) if sampled else 0
    rate = found / (found + missed) if found + missed else 0.0
    unread = unread_pieces(form, records, topic, READERS)
    known = known_found(form, records, topic)
    overlap_estimate = None
    if both:
        overlap_estimate = max(0, math.ceil(per_reader["a"] * per_reader["b"] / both) - found)
    reasons = [f"{s}: source changed after reading; delete its reading record, read again" for s in stale_sources(form, records)]
    if unread:
        reasons.append(f"{len(unread)} piece(s) not read by both readers")
    if not sampled:
        reasons.append("no spot-check sample yet: run sample")
    if sample_unread:
        reasons.append(f"{len(sample_unread)} sampled piece(s) not spot-checked")
    if found == 0:
        reasons.append("no vital item found")
    elif rate < settings["found_rate_target"]:
        target = settings["found_rate_target"]
        reasons.append(f"found-rate {rate:.0%} is below {target:.0%}")
    reasons.extend(f"known item {k} not found" for k, ok in known.items() if not ok)
    return {"topic": topic, "passed": not reasons, "reasons": reasons, "found": found,
            "estimated_missed": missed, "found_rate": round(rate, 4), "target": settings["found_rate_target"],
            "spot_missed_items": spot_items, "sampled": sampled, "pieces": pool, "known_items": known,
            "unread": [f"{s} piece {p}" for s, p in unread],
            "overlap_info": {"a": per_reader["a"], "b": per_reader["b"], "both": both,
                             "estimated_missed": overlap_estimate}}


def main(argv: list[str] | None = None) -> int:
    """Runs mark, sample or gate."""
    parser = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    commands = parser.add_subparsers(dest="command", required=True)
    for name in ("mark", "sample", "gate"):
        command = commands.add_parser(name)
        command.add_argument("records", type=pathlib.Path)
        command.add_argument("topic")
        if name == "mark":
            command.add_argument("source")
            command.add_argument("--reader", choices=(*READERS, SPOT), required=True)
            command.add_argument("--piece", type=int, required=True)
            command.add_argument("--marks", required=True, help='JSON, for example {"q1": [3, 4]}; {} for nothing')
    args = parser.parse_args(argv)
    try:
        if args.command == "mark":
            try:
                marks = json.loads(args.marks)
            except ValueError as error:
                raise RecordError(f"--marks is not JSON: {error}") from error
            print(json.dumps({"stored": mark(args.records, args.topic, args.source, args.reader, args.piece, marks)}))
            return 0
        if args.command == "sample":
            chosen = sample(args.records, args.topic)
            print(json.dumps({"sample": [{"source": s, "piece": p} for s, p in chosen]}, indent=1))
            return 0
        report = gate(args.records, args.topic)
    except RecordError as error:
        print(json.dumps({"error": str(error)}), file=sys.stderr)
        return 2
    print(json.dumps(report, indent=1))
    return 0 if report["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
