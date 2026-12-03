---
status: "accepted"
date: 2026-12-03
decision-makers: the owner
consulted: Claude (coordinator), fresheyes reviewers (design review unfold-v2-design, passed round 4)
informed: builders of Unfold
---

# A topic is built only when the spot-check finds at least 90% of its vital items, behind four guards

## Context and Problem Statement

The owner, 2026-12-03: "We should not be a case that there is information which is available but we haven't read
it." No field claims 100%: "a goal of recall=1.0 is neither reasonable nor achievable" (TREC Total Recall 2015). How
does a topic show it missed little, without the owner reading every source?

## Decision Drivers

* A number the owner can trust, not the model's feeling of done
* One simple target that works at any topic size (the owner: "Keep one number, one target which is reliable")
* Checks the model cannot mark for itself

## Considered Options

* 90% of vital items found, measured by a random spot-check of the skipped pieces, plus four guards
* 95% with a statistical lower bound (Wilson) on two readers' overlap
* No target: trust the readers

## Decision Outcome

Chosen option: "90% by the spot-check, plus four guards", because the spot-check is the only stopping method that
never stopped short (Repke 2026; Callaghan 2020) and one plain number works for small topics too. The guards: (a)
code makes sure every piece of every source is read and marked; (b) two different models read every piece; (c) a
fresh model spot-checks 10% of all pieces, at least 20 (all pieces, not only those with nothing marked: the first
pilot, 2026-12-03, showed a "nothing"-only sample is empty when readers mark every piece); (d) 3–5 known items per topic must turn up. The
two readers' overlap is shown for information only. A topic below 90%, or with a known item missing, is fixed and
rerun at most twice, then the owner decides.

### Consequences

* Good, because one number, the same at every size
* Good, because the deciding count comes from a model that did not read first
* Bad, because the spot-check costs model reads on top of two readers; the owner confirms the cost first (0029)

### Confirmation

`check_marks.py` computes the found-rate exactly as design-v2.md "How the gate is counted"; its tests cover a pass, a
fail, a missing known item and an unread piece.

## Pros and Cons of the Options

### 90% by the spot-check

* Good, because Repke 2026: the random check never stopped short in 15 methods on 81 datasets
* Bad, because the 10% sample size is a guess, tuned by the pilot

### 95% with a Wilson bound

* Good, because states a confidence
* Bad, because with fewer than 73 vital items it cannot pass however well a topic was read (review finding c1-r3-break-1)

### No target

* Good, because cheap
* Bad, because "I feel done" is the one judgment the evidence says not to trust

## More Information

Sources: S1161, S1165, S1166. The 90% figure is the owner's choice, 2026-12-03, and lives in settings.
