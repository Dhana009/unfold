---
status: "accepted"
date: 2026-11-30
decision-makers: the owner
consulted: Claude (coordinator), a fresh reviewer agent
informed: builders of Unfold
---

# Where a bank lives: one repository or the whole system

## Context and Problem Statement

Some knowledge is needed by one repository, some by every session. The owner: "sometimes it's only needed for that repository… sometimes it is needed for all the things. It's a decision we have to take at when you need it."

## Decision Drivers

* Knowledge reaches exactly the sessions that need it
* Nothing new to install

## Considered Options

* Each bank chooses: inside a repository, or system-wide
* One fixed home for every bank

## Decision Outcome

Chosen option: "Each bank chooses: inside a repository, or system-wide", because Claude Code already has both levels.

### Consequences

* Good, because no new mechanism
* Bad, because two banks active at once need their searches combined (open)

### Confirmation

The README "Install" section shows both lines.

## Pros and Cons of the Options

### Each bank chooses: inside a repository, or system-wide

The map line goes in the repository's CLAUDE.md, or in ~/.claude/CLAUDE.md.

* Good, because Claude Code already loads both files
* Bad, because a system bank's map loads in every session, so it must stay small

### One fixed home for every bank

* Good, because simple
* Bad, because sessions get knowledge they do not need, or miss knowledge they do

## More Information

Discussion with the owner, 2026-11-30.

Found by the agent test (T10b), 2026-11-30: Claude Code loads an `@` line pointing outside the project only after a person approves it once for that project; in `claude -p` runs an unapproved line is skipped silently. Install steps say so (README, "Approve the map link once"). Not yet checked for `~/.claude/CLAUDE.md`.
