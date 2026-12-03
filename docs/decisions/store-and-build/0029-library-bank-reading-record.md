---
status: "accepted"
date: 2026-12-03
decision-makers: the owner
consulted: Claude (coordinator), fresheyes reviewers (design review unfold-v2-design, passed round 4)
informed: builders of Unfold
---

# Library, bank and reading record: convert on demand, with the cost confirmed first

## Context and Problem Statement

The research folder holds 1.2 GB. The owner, 2026-12-03: "this is a knowledge bank, okay? This is not a library", and
"if tomorrow I want more knowledge, how do I know that we have already extracted this information… and this
information we did not extract". What goes into the bank, and how is what was taken from each source remembered?

## Decision Drivers

* The bank holds only what the owner chose; nothing in the library is lost or edited
* A later question reads only what was never read for it
* No surprise spending on large folders

## Considered Options

* Library, bank and a reading record per source, converted on demand
* Convert the whole library once
* Keep no record; reread sources for each new question

## Decision Outcome

Chosen option: "Library, bank and reading record", because it keeps the bank small and chosen, and the record answers
"what was taken, what was not". The library is any folder of sources and is never written to; forms and reading
records live in a separate records folder. Unfold does not know which tool filled the library (the research skill
stays separate). Before any reading, code prints the pieces × 2 reads and the owner confirms; a ceiling lives in
settings.

### Consequences

* Good, because cost grows with what is chosen, not with the library
* Good, because anyone can point Unfold at their own folder
* Bad, because a records folder is one more place to keep; it is plain files beside the bank

### Confirmation

The v2.4 pilot leaves one reading record per source read, and a rerun with a new question reads only unread pieces.

## Pros and Cons of the Options

### Library, bank and reading record

* Good, because Cochrane: record the source and where each item was found
* Bad, because the record must stay in step with the cut, so the cut is the same every time

### Convert all once

* Good, because done once
* Bad, because noise in the bank, and hours of reading nobody asked for

### No record

* Good, because nothing to keep
* Bad, because every new question rereads everything

## More Information

Design: [design-v2.md](../../design/design-v2.md), decision 6.
