---
status: "accepted"
date: 2026-12-03
decision-makers: the owner
consulted: Claude (coordinator)
informed: builders of Unfold
---

# A private source is cited as library:<path>

## Context and Problem Statement

The first v2 run quoted the owner's own research report, which has no public link. Rule 6 (decision 0019) asks for a
public URL or a file inside the bank, so validate.py warned (W116) on every page that quoted it. How is a private
source cited?

## Decision Drivers

* One home per thing: no second copy of the source
* Honest provenance: the page says where each quote came from

## Considered Options

* `library:<path inside the library>`, accepted by validate.py
* Copy each cited report into the bank under `references/`, as v1 did

## Decision Outcome

Chosen option: "library:", because the quoted sentences are already on the page (code copied them), so the page stays
readable alone, and the link names the source without a second copy. The owner, 2026-12-03: "Yes".

### Consequences

* Good, because no copies; the library stays the one home of the source
* Bad, because a stranger with only the bank cannot open the full source; they still have every quoted sentence

### Confirmation

`tests/test_build_pages.py`: a `library:` resource gives no W116 or W106.
