---
status: "accepted"
date: 2026-11-30
decision-makers: the owner
consulted: Claude (coordinator), a fresh reviewer agent
informed: builders of Unfold
---

# Progressive disclosure: a map first, the file when needed

## Context and Problem Statement

An agent must not read the whole bank, yet must reach the one idea it needs. How should the bank be laid out for agents?

## Decision Drivers

* The agent must know what exists without deciding to look
* Each read must be small; long text makes agents worse

## Considered Options

* A map the agent always sees, then one file per idea
* One big file of everything
* Let the agent search the raw notes

## Decision Outcome

Chosen option: "A map the agent always sees, then one file per idea", because it is the pattern with measured results.

### Consequences

* Good, because the agent reads little and finds the file
* Bad, because the map needs a size limit (0008) and must be built by code (0007)

### Confirmation

Tasks T7 (map limit) and T10 (the test).

## Pros and Cons of the Options

### A map the agent always sees, then one file per idea

* Good, because Vercel measured 100% with an always-loaded index vs 53% with docs the agent had to open itself
* Good, because OpenAI uses it ("a map, not a 1,000-page instruction manual")
* Bad, because the map must stay small and correct

### One big file of everything

* Good, because it is simple
* Bad, because OpenAI found it "crowds out the task" and "rots instantly"

### Let the agent search the raw notes

* Good, because nothing to build
* Bad, because notes are long and repeat ideas

## More Information

Research sources 1, 2 and 7 in [research.md](../../research.md). The name Unfold comes from this pattern.
