---
status: "accepted"
date: 2026-11-30
decision-makers: the owner
consulted: Claude (coordinator), a fresh reviewer agent
informed: builders of Unfold
---

# Each idea carries about 10 questions it answers

## Context and Problem Statement

Word search misses an idea worded differently from the request. The owner: "let's not work on assumptions."

## Decision Drivers

* Bridge the agent's words and the idea's words
* Evidence, not assumption

## Considered Options

* About 10 questions per idea, written once by Claude
* No questions

## Decision Outcome

Chosen option: "About 10 questions per idea, written once by Claude", because they let word search find other wordings.

### Consequences

* Good, because an agent's own words find the idea
* Bad, because one model pass per idea at build time

### Confirmation

`checks/check_t3.sh`; `checks/check_t4.sh` drops questions that do not find their own idea.

## Pros and Cons of the Options

### About 10 questions per idea, written once by Claude

* Good, because large-model questions match the original small model at the top and find more overall (DeeperImpact)
* Bad, because questions the text cannot answer hurt (Doc2Query--)

### No questions

* Good, because no build cost
* Bad, because other wordings are missed

## More Information

S1021–S1022 in [searches.md](../../searches.md).
