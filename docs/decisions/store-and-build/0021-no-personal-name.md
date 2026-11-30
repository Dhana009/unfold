---
status: "accepted"
date: 2026-11-30
decision-makers: the owner
consulted: Claude (coordinator), a fresh reviewer agent
informed: builders of Unfold
---

# No personal name in the public repository

## Context and Problem Statement

The owner's name appeared 215 times in Unfold: in quotes in the decisions and plan, and in the notes ("[name]'s note…",
"[name]'s rule at the time…"). The repository will be public. The owner: "don't call it [name] notes. You don't need to call my
[name] notes."

## Decision Drivers

* Privacy in a public repository
* Notes read the same whoever wrote them

## Considered Options

* Remove the name everywhere: "the owner" in decisions and docs, "the author" or "the note" in notes, "study notes" for sources
* Remove it from the notes only
* Keep it in decisions and docs

## Decision Outcome

Chosen option: "Remove the name everywhere: \"the owner\" in decisions and docs, \"the author\" or \"the note\" in notes, \"study notes\" for sources", because the repository is public and the name adds nothing a reader needs.

### Consequences

* Good, because nothing personal is published
* Bad, because quotes lose who said them; the date and the role remain

### Confirmation

The self-contained check fails if the name appears in any file outside `upstream/`.

## Pros and Cons of the Options

### Remove everywhere

* Good, because private
* Bad, because every quote must be edited

### Notes only

* Good, because less work
* Bad, because the decisions still publish the name

### Keep in decisions and docs

* Good, because no work
* Bad, because the name is public

## More Information

Option A of the coordinator's question was the recommended one; the owner answered "agreed", 2026-11-30. If the owner
meant otherwise, this record changes to "replaced".
