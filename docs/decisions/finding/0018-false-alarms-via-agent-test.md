---
status: "accepted"
date: 2026-11-30
decision-makers: the owner
consulted: Claude (coordinator)
informed: builders of Unfold
---

# Judge false alarms with the agent test before tuning search

## Context and Problem Statement

In the search test, for questions with no answer in the bank, one of the owner's notes still reached the top 3 in 3 of 5 questions at 10,000 and 1 of 5 at 1 lakh (pass line: at least 80% clean). The stored questions make notes match more widely.

## Decision Drivers

* Do not tune on 5 questions
* Keep the finding gains (other words 30% → 100% at 1 lakh)
* Measure the real cost to an agent

## Considered Options

* Measure in the agent test (T10b), tune only if agents are misled
* Add a score cut-off now
* Fewer questions per idea

## Decision Outcome

Chosen option: "Measure in the agent test (T10b), tune only if agents are misled", because it measures the real cost before changing what works.

### Consequences

* Good, because the finding gains stay
* Bad, because false alarms remain until the agent test shows their cost

### Confirmation

Task T10b reports how often agents act on a note that does not fit a no-answer task.

## Pros and Cons of the Options

### Measure in the agent test (T10b), tune only if agents are misled

* Good, because the reader skill already says "if nothing fits, say the bank does not cover it", so a wrong suggestion may cost one look
* Good, because 5 questions are too few to tune on
* Bad, because a real cost, if any, is found later

### Add a score cut-off now

* Good, because fewer weak results
* Bad, because BM25 scores are not comparable across questions, so a fixed cut-off can hide right answers

### Fewer questions per idea

* Good, because narrower matching
* Bad, because it gives up the finding gains

## More Information

The owner, 2026-11-30: "yes". Results: `trials/results.md`, misses Q31, Q32, Q35.
