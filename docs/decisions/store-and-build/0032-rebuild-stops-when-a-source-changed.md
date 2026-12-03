---
status: "accepted"
date: 2026-12-03
decision-makers: the owner
consulted: Claude (coordinator), a side agent
informed: builders of Unfold
---

# A rebuild stops when a quoted source changed

## Context and Problem Statement

A v2 page stores sentence numbers, not text (decision 0027); `build_pages.py` copies the sentences in. The numbers come
from the source's exact text and from how `cut_source.py` cuts it. In the v2.4 pilot a fix to the cut moved them (what
was sentence 13 became 9), and a side agent asked what stops a rebuild from copying different sentences without a
warning. Only `--check` noticed, and only when someone ran it.

## Decision Drivers

* A page never says something its source does not say at the quoted place
* No second copy of the source, no new field the model must write
* A person who changed a quote on purpose is not blocked

## Considered Options

* Each built quote carries a hidden line with its file, its sentence numbers and a fingerprint of its words; a rebuild
  stops when the same file and numbers give other words, and looks up the old words to name the new numbers
* Compare each quote's words with the page's quote blocks, paired by position or by words (tried first; a fresheyes
  review found in four rounds that pairing cannot tell a shifted source from a quote changed on purpose)
* Store a hash of each quote's text in `x-unfold-quotes`
* Rely on running `--check` before every rebuild

## Decision Outcome

Chosen option: "a hidden fingerprint per quote", because the file and numbers say which quote is which without any
pairing: same numbers with other words can only mean the source moved under that quote, and new numbers can only mean a
change made on purpose. The fingerprint and the old words live in the built body, so the card does not change and the
guard runs on every rebuild. `--accept` takes the new text after a deliberate change. The owner,
2026-12-03: "two yes" (to adding the guard).

### Consequences

* Good, because a shifted source stops the build for that page and names the new numbers when the words are still there
* Good, because nothing in the card changes, and an added, removed or re-pointed quote never blocks or misleads
* Bad, because a quote of several runs of sentences (such as a header row and a far row) cannot be found again
  automatically; the guard then asks for the quote to be re-marked

### Confirmation

`tests/test_build_pages.py`: a shifted source names the new numbers; text that left the source stops the build;
an added quote beside a shifted one blames only the shifted one; new numbers set on purpose build without a stop;
`--accept <page>` takes it. On a copy of the matched-rerun bank with one study note edited, 8 pages stopped, each naming
its quote. On the 20 pages of the first v2.4 run, after the cut changed, all 20 stopped instead of
copying other sentences.
