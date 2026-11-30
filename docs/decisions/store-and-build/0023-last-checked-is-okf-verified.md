---
status: "accepted"
date: 2026-11-30
decision-makers: the coordinator (the owner: "you decide")
consulted: a fresh reviewer agent, separate intent checkers
informed: builders of Unfold
---

# "Last checked" is OKF's own verification, added only by the owner

## Context and Problem Statement

The Docs rot note says every document needs an owner and a last-checked date, yet the note itself had neither (intent
check, 2026-11-30). Should every note carry an owner and a "last checked" date?

## Decision Drivers

* Use the format's own fields, invent none (0004)
* No personal names in the public repository (0021)
* Only a person who really checked may record a check (the writer's rule 4)

## Considered Options

* Use OKF's `verified` entries: the owner adds `{ by: "human:owner", at: <date> }` after reading a note; readers show it as checked or unchecked
* Add new "owner" and "last checked" fields
* Nothing

## Decision Outcome

Chosen option: "Use OKF's `verified` entries: the owner adds `{ by: \"human:owner\", at: <date> }` after reading a note; readers show it as checked or unchecked", because OKF already defines who checked a note and when, and its reader already reports it.

### Consequences

* Good, because no new field, and the trust rules already understand it
* Good, because a note written by an agent shows as unchecked until the owner reads it
* Bad, because a public reader sees "human:owner", not a name

### Confirmation

`validate.py` accepts `verified`; the writer skill never adds one; `scan.py` lists unchecked notes (`--unverified`).

## Pros and Cons of the Options

### OKF `verified`

* Good, because standard and already supported
* Bad, because "owner" stays anonymous

### New fields

* Good, because obvious to a human reader
* Bad, because invents what the format has

### Nothing

* Good, because no work
* Bad, because no one can tell which notes were checked

## More Information

The owner, 2026-11-30: "you decide".
