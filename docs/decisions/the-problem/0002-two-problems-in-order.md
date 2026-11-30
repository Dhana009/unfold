---
status: "accepted"
date: 2026-11-30
decision-makers: the owner
consulted: Claude (coordinator), a fresh reviewer agent
informed: builders of Unfold
---

# Two problems, solved in order

## Context and Problem Statement

The discussion kept mixing two questions: how to store and build the knowledge, and how to find it. The owner: "How do you build that knowledge?… The second problem is once you have it, how do you find it?"

## Decision Drivers

* Each problem needs its own proof
* Finding needs something built to find

## Considered Options

* Problem 1 (store and build) first, then problem 2 (find)
* Solve both together

## Decision Outcome

Chosen option: "Problem 1 (store and build) first, then problem 2 (find)", because finding needs something built; the owner: "First of all, let's build the problem one.".

### Consequences

* Good, because problem 1 was built and proven before problem 2 started
* Bad, because problem 2 waited for problem 1

### Confirmation

Problem 1: `checks/check_problem1.sh` prints ALL PASS. Problem 2: tasks T3–T10 in `docs/plan.md`.

## Pros and Cons of the Options

### Problem 1 (store and build) first, then problem 2 (find)

* Good, because each has its own proof
* Good, because problem 2 is tested on a real built bank
* Bad, because finding decisions wait

### Solve both together

* Good, because it could be faster
* Bad, because the discussion drifted when both were mixed

## More Information

Discussion with the owner, 2026-11-30.
