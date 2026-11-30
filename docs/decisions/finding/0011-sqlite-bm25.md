---
status: "accepted"
date: 2026-11-30
decision-makers: the owner
consulted: Claude (coordinator), a fresh reviewer agent
informed: builders of Unfold
---

# The search: SQLite with BM25

## Context and Problem Statement

Which word search? The owner: "Let's pick something which is already proven… let's not build something on our own."

## Decision Drivers

* Proven
* Already on the Mac
* No running service

## Considered Options

* SQLite FTS5 with BM25
* basic-memory
* OpenSearch
* Plain grep

## Decision Outcome

Chosen option: "SQLite FTS5 with BM25", because it is proven and already installed.

### Consequences

* Good, because milliseconds per search, one file, no service
* Bad, because ranking weights need tuning on a real bank

### Confirmation

`checks/check_t5.sh`: "users rely on output we never promised" finds Hyrum's Law first.

## Pros and Cons of the Options

### SQLite FTS5 with BM25

* Good, because BM25 is the standard ranking of search engines and a strong base on BEIR
* Good, because SQLite is built into Python on the Mac
* Bad, because it matches words only; the meaning comes from 0012

### basic-memory

* Good, because the most used tool we saw
* Bad, because a running service with its own format

### OpenSearch

* Good, because proven at huge scale
* Bad, because far too heavy for the Mac

### Plain grep

* Good, because simplest
* Bad, because no ranking; floods at scale

## More Information

S1014, S1017 in [searches.md](../../searches.md).
