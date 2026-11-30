---
status: "accepted"
date: 2026-11-30
decision-makers: the owner
consulted: Claude (coordinator), a fresh reviewer agent
informed: builders of Unfold
---

# No model running at search time

## Context and Problem Statement

Meaning search usually runs a model at every search. The owner: "Running the model on the system is a problem… is there any alternate solution?"

## Decision Drivers

* No model running at search time
* Proven methods only

## Considered Options

* Write the meaning once, as words; search with words
* A meaning model at every search

## Decision Outcome

Chosen option: "Write the meaning once, as words; search with words", because it is proven and needs nothing running at search time.

### Consequences

* Good, because search is fast and needs no model or GPU
* Bad, because the test must show how much finding power is lost

### Confirmation

`checks/check_t5.sh`: "no model used at build or search".

## Pros and Cons of the Options

### Write the meaning once, as words; search with words

doc2query: questions written into each document before indexing.

* Good, because doc2query raised MS MARCO MRR@10 from 0.184 to 0.277 at 64 ms per search
* Good, because "inference-free" sparse search leaves "only tokenization" at search time
* Bad, because a live meaning model finds a little more

### A meaning model at every search

* Good, because the strongest finding
* Bad, because a model must run at every search

## More Information

S1019–S1020 in [searches.md](../../searches.md).
