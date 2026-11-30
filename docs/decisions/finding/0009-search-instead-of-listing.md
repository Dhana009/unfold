---
status: "accepted"
date: 2026-11-30
decision-makers: the owner
consulted: Claude (coordinator), a fresh reviewer agent
informed: builders of Unfold
---

# Search instead of listing

## Context and Problem Statement

At lakhs of ideas the map cannot list them. How does the agent reach an idea?

## Decision Drivers

* Must work at lakhs
* Search quality decides success

## Considered Options

* Search for ideas
* List every idea

## Decision Outcome

Chosen option: "Search for ideas", because it is how large systems solve the same problem, with measured gains.

### Consequences

* Good, because it works at any size
* Bad, because search quality must be proven (T10)

### Confirmation

Task T10.

## Pros and Cons of the Options

### Search for ideas

* Good, because Anthropic's tool search raised the right tool from 49% to 74%
* Good, because at ~1 lakh documents a better search raised an agent from 55.9% to 70.1% (BrowseComp-Plus)
* Bad, because search must be tested

### List every idea

* Good, because nothing to search
* Bad, because it cannot scale

## More Information

S1011, S1013 in [searches.md](../../searches.md).
