---
status: "accepted"
date: 2026-11-30
decision-makers: the owner
consulted: Claude (coordinator), a fresh reviewer agent
informed: builders of Unfold
---

# Prove before use, one task at a time

## Context and Problem Statement

The owner: "Let's go one by one… finish it up and verify it, and let's move to the next one."

## Decision Drivers

* The builder never grades its own work
* Each step known to work before the next

## Considered Options

* A proof script written before each task, a builder, a coordinator check
* Build everything, then test

## Decision Outcome

Chosen option: "A proof script written before each task, a builder, a coordinator check", because the builder never grades its own work.

### Consequences

* Good, because each step is known to work
* Bad, because slower

### Confirmation

Every task has `checks/check_<task>.sh`; the coordinator runs it.

## Pros and Cons of the Options

### A proof script written before each task, a builder, a coordinator check

* Good, because each step is proven before the next
* Bad, because slower than building all at once

### Build everything, then test

* Good, because faster
* Bad, because failures pile up and their cause is unclear

## More Information

Tasks: [plan.md](../../plan.md).
