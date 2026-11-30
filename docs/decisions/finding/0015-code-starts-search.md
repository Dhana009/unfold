---
status: "accepted"
date: 2026-11-30
decision-makers: the owner
consulted: Claude (coordinator), a fresh reviewer agent
informed: builders of Unfold
---

# Code starts the search with every message

## Context and Problem Statement

Vercel found agents left to choose skipped the docs in 56% of cases.

## Decision Drivers

* The agent must not skip the bank

## Considered Options

* A hook searches with every message and shows the top 5 lines
* The agent decides when to search

## Decision Outcome

Chosen option: "A hook searches with every message and shows the top 5 lines", because the agent cannot skip what code does for it.

### Consequences

* Good, because every task sees the likely ideas
* Bad, because the agent may still need to search again with its need

### Confirmation

Task T8.

## Pros and Cons of the Options

### A hook searches with every message and shows the top 5 lines

* Good, because the agent cannot skip what code does for it
* Bad, because the hook searches the raw message

### The agent decides when to search

* Good, because no hook
* Bad, because skipped about half the time

## More Information

Proposed by the first review: [review.md](../../review.md).
