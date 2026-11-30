---
status: "accepted"
date: 2026-11-30
decision-makers: the owner
consulted: Claude (coordinator), a fresh reviewer agent
informed: builders of Unfold
---

# Adopt the official Open Knowledge Format, do not invent

## Context and Problem Statement

Someone has likely built this already. The owner: "People have already built on this topic… We don't need to build anything… Let's copy and remove all the things, and whatever we need, and let's build our own version."

## Decision Drivers

* Reuse what is proven
* Plain files, readable by people and agents
* Credit the original authors

## Considered Options

* Copy the official OKF skills and cut them down
* Use an LLM-wiki tool as it is
* Write our own format

## Decision Outcome

Chosen option: "Copy the official OKF skills and cut them down", because it fits the problem and is open source.

### Consequences

* Good, because a tested format and skills; we only cut and adapt
* Bad, because our copy must follow OKF's rules and be merged by hand

### Confirmation

`checks/check_problem1.sh`: licence kept, authors credited, database parts cut.

## Pros and Cons of the Options

### Copy the official OKF skills and cut them down

Google's Open Knowledge Format v0.3, Apache-2.0, with a writer and a reader skill.

* Good, because it defines exactly our files (one concept per file, index.md, sources, verification)
* Good, because it ships tested skills and a checker
* Bad, because some OKF rules do not suit us (see 0007)

### Use an LLM-wiki tool as it is

About 45 repositories, e.g. nashsu/llm_wiki (22k stars).

* Good, because ready to run
* Bad, because they keep notes up to date, not our problem

### Write our own format

* Good, because full control
* Bad, because it invents what exists

## More Information

The owner: "We have to give the contribution someday… because they are the original people." okf.md is one developer's guide, not official (S1008). Repository scan: S993–S994 ([searches.md](../../searches.md)).
