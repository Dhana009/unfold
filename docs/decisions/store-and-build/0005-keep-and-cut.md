---
status: "accepted"
date: 2026-11-30
decision-makers: the owner
consulted: Claude (coordinator), a fresh reviewer agent
informed: builders of Unfold
---

# What to keep, cut and change in the OKF skills

## Context and Problem Statement

The OKF skills were built for company data: tables, metrics and database queries. Which parts does Unfold need?

## Decision Drivers

* Keep only what our problem needs
* Keep upstream's tested parts unchanged where possible

## Considered Options

* Keep the writer, reader, checker and lister; cut the database parts, migration and the Codex plugin; add "Use when" and "open the file before acting"
* Keep everything

## Decision Outcome

Chosen option: "Keep the writer, reader, checker and lister; cut the database parts, migration and the Codex plugin; add "Use when" and "open the file before acting"", because the database parts serve a problem we do not have.

### Consequences

* Good, because smaller skills
* Bad, because upstream changes must be merged by hand

### Confirmation

`checks/check_problem1.sh`: "database parts cut".

## Pros and Cons of the Options

### Keep the writer, reader, checker and lister; cut the database parts, migration and the Codex plugin; add "Use when" and "open the file before acting"

* Good, because the skills then do our job only
* Bad, because our copy drifts from upstream

### Keep everything

* Good, because easy to merge upstream changes
* Bad, because the database parts confuse agents and serve no need

## More Information

Agreed with the owner part by part: [study.md](../../study.md).
