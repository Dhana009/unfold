---
status: "accepted"
date: 2026-11-30
decision-makers: the owner
consulted: Claude (coordinator), a fresh reviewer agent
informed: builders of Unfold
---

# Folder maps are built by code

## Context and Problem Statement

Every folder has an index.md listing its ideas. Who writes it, and where does a folder say what it is for, when OKF forbids a header in a sub-folder index.md?

## Decision Drivers

* The map must always match the files
* No second home for the same list

## Considered Options

* Code builds every index.md; each topic's one-line purpose comes from topics.yaml
* The writer skill writes the maps

## Decision Outcome

Chosen option: "Code builds every index.md; each topic's one-line purpose comes from topics.yaml", because code gives the same map every time.

### Consequences

* Good, because the map always matches the files
* Bad, because the folder purpose lives in a separate file, topics.yaml

### Confirmation

`checks/check_problem1.sh`: "index.md files match build_index.py output".

## Pros and Cons of the Options

### Code builds every index.md; each topic's one-line purpose comes from topics.yaml

* Good, because code gives the same map every time
* Good, because OKF allows producers to generate index.md (SPEC §8)
* Bad, because hand edits to an index.md are lost on the next build

### The writer skill writes the maps

* Good, because no extra script
* Bad, because a model can drift

## More Information

First review, 2026-11-30: [review.md](../../review.md).
