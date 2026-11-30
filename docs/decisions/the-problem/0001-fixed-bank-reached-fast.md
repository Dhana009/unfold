---
status: "accepted"
date: 2026-11-30
decision-makers: the owner
consulted: Claude (coordinator), a fresh reviewer agent
informed: builders of Unfold
---

# A fixed knowledge bank that agents reach fast

## Context and Problem Statement

The owner has knowledge (study notes, rules) that is written once and rarely changes. Telling an agent "go and read it" fails: it reads everything or the wrong part, and the owner explains the same things again. What should Unfold solve?

## Decision Drivers

* The owner: "every time I cannot explain the agent"
* The owner: "it should reach it easily, even when there are hundreds of things"
* The owner: "This is a knowledge bank which doesn't change every day… written one time and they are fixed"

## Considered Options

* A bank of fixed knowledge, reached quickly at any size
* A tool that keeps everyday notes up to date

## Decision Outcome

Chosen option: "A bank of fixed knowledge, reached quickly at any size", because it is the problem the owner has.

### Consequences

* Good, because the build can be slow and careful, since it runs once
* Bad, because a bank that changes every day needs another tool

### Confirmation

The 10-question test (task T10) measures whether agents reach the right idea.

## Pros and Cons of the Options

### A bank of fixed knowledge, reached quickly at any size

* Good, because it is the problem the owner has
* Good, because heavy work can be done once, at build time
* Bad, because banks that change daily are out of scope

### A tool that keeps everyday notes up to date

The "LLM wiki" tools (llm_wiki, claude-obsidian and others).

* Good, because many tools already exist
* Bad, because it solves a different problem; the owner: "That is a different problem, we are not solving that problem"

## More Information

Discussion with the owner, 2026-11-30. Tools compared: research.md, "What exists to build on".
