---
status: "accepted"
date: 2026-11-30
decision-makers: the owner
consulted: Claude (coordinator), a fresh reviewer agent
informed: builders of Unfold
---

# How the questions are written, the same way every time

## Context and Problem Statement

The owner: "what is the perspective or character… so that it writes consistently every time?… Is there a solution already proposed for this one?"

## Decision Drivers

* Consistent quality
* Taken from published methods

## Considered Options

* Fixed character, six kinds, fixed examples, round-trip check
* Let the model write freely

## Decision Outcome

Chosen option: "Fixed character, six kinds, fixed examples, round-trip check", because each part is taken from a published method.

### Consequences

* Good, because the same quality every time
* Bad, because the check costs one search per question

### Confirmation

`checks/check_t3.sh` and `checks/check_t4.sh`.

## Pros and Cons of the Options

### Fixed character, six kinds, fixed examples, round-trip check

* Good, because Google's Re-Invoke solves our exact problem with a fixed writer prompt and 10 queries per item (nDCG@5 +20%)
* Good, because fixed examples steer the writer (Promptagator, 8 examples)
* Good, because the round-trip check keeps only questions that find their own item
* Bad, because the examples must be kept apart from test material

### Let the model write freely

* Good, because no setup
* Bad, because unguided questions repeat, invent and miss parts (Doc2Query++)

## More Information

S1023–S1028 in [searches.md](../../searches.md); Re-Invoke Appendix A read in full.
