---
status: "accepted"
date: 2026-11-30
decision-makers: the owner
consulted: Claude (coordinator), a fresh reviewer agent
informed: builders of Unfold
---

# The map lists topics only, at most about 100 lines

## Context and Problem Statement

With one line per idea, 1,000 ideas make a 1,000-line map, far beyond anything tested. What should the always-visible map list at lakhs of ideas?

## Decision Drivers

* The map must stay small at any bank size
* Choosing gets worse with more options (76% right of 4, 49% of 32)

## Considered Options

* Topics only, one line each, at most about 100 lines (a setting)
* Every idea on the map
* Several layers of maps

## Decision Outcome

Chosen option: "Topics only, one line each, at most about 100 lines (a setting)", because it stays small at any size; the owner: "it's about the high-level idea… it's subjects".

### Consequences

* Good, because the always-visible map never grows past the limit
* Bad, because finding ideas depends on search (0009)

### Confirmation

Task T7: the checker warns past the line limit.

## Pros and Cons of the Options

### Topics only, one line each, at most about 100 lines (a setting)

* Good, because it stays the same size at any bank size
* Good, because the tested maps were this size (OpenAI ~100 lines, Vercel ~2 pages)
* Bad, because ideas must be found by search

### Every idea on the map

* Good, because the agent sees everything
* Bad, because it cannot scale to lakhs

### Several layers of maps

* Good, because each layer stays small
* Bad, because a second layer did not help in a 2026 paper (He et al.)

## More Information

Raised by a side agent's note and the first review. Research sources 3 and 4 in [research.md](../../research.md).
