---
status: "accepted"
date: 2026-11-30
decision-makers: the coordinator (the owner: "you decide")
consulted: a fresh reviewer agent, separate intent checkers
informed: builders of Unfold
---

# Search returns ideas, not source excerpts

## Context and Problem Statement

Saved source excerpts (`/references/study-notes/`, `type: Reference`) became OKF entries and entered the search index.
For "Hyrum" and "boiled frog", the ch. 1 study-notes excerpt ranked above the idea itself (clean-up builder, 2026-11-30).
An agent searching for what to do should land on the idea, which cites its sources.

## Decision Drivers

* The agent lands on the idea first
* Sources stay reachable for checking a claim

## Considered Options

* Index ideas (and case notes) only; sources are reached through each note's citations
* Index everything, sources ranked lower
* Index everything as today

## Decision Outcome

Chosen option: "Index ideas (and case notes) only; sources are reached through each note's citations", because the search's job is to find what to do, and every claim already points exactly to its source.

### Consequences

* Good, because results are ideas, so the agent opens the right note
* Bad, because a question answered only by a source excerpt finds nothing until an idea covers it

### Confirmation

A test: after `build_search.py`, no `type: Reference` file is in the index, and a search for "Hyrum" returns Hyrum's Law first.

## Pros and Cons of the Options

### Ideas and case notes only

* Good, because clean results
* Bad, because source-only facts are not searchable

### Everything, sources ranked lower

* Good, because nothing is hidden
* Bad, because ranking weights need tuning and still mix sources into the top results

### Everything as today

* Good, because no work
* Bad, because sources outrank ideas

## More Information

The owner, 2026-11-30: "you decide".
