---
status: "accepted"
date: 2026-11-30
decision-makers: the owner
consulted: Claude (coordinator), a fresh reviewer agent
informed: builders of Unfold
---

# The request is shortened to its real need before searching

## Context and Problem Statement

Long requests carry background story that confuses search.

## Decision Drivers

* No extra model
* Taken from a published method

## Considered Options

* The agent writes its real need in one line, then searches
* Search with the raw request

## Decision Outcome

Chosen option: "The agent writes its real need in one line, then searches", because the agent is already the model.

### Consequences

* Good, because background story no longer confuses search
* Bad, because the agent must follow the skill

### Confirmation

`checks/check_t6.sh`.

## Pros and Cons of the Options

### The agent writes its real need in one line, then searches

* Good, because Re-Invoke's intent extractor does this with 3 worked examples
* Good, because the agent is already the model
* Bad, because it depends on the agent following the reader skill

### Search with the raw request

* Good, because simplest
* Bad, because the story drowns the need

## More Information

S1028 in [searches.md](../../searches.md).
