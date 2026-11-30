---
type: Reference
title: "Study notes: Software Engineering at Google, ch. 10"
description: "Use when checking what the ideas Docs rot and Docs next to code cite from the author's study notes on ch. 10. A cleaned excerpt: the author's lines on documents that rot, with the study cards for docs rot and docs next to code."
tags: [study-notes, docs-rot, docs-next-to-code, documentation, software-engineering-at-google]
generated: { by: "claude-code/claude-opus-5-5", at: "2026-11-30T19:30:00Z" }
sources:
  - id: swe-ch10
    resource: https://abseil.io/resources/swe-book/html/ch10.html#deprecating_documents
    title: "Software Engineering at Google (Titus Winters, Tom Manshreck, Hyrum Wright; O'Reilly, 2020), ch. 10 by Tom Manshreck, Documentation: Deprecating Documents. CC BY-NC-ND 4.0"
  - id: private-notes
    resource: the author's own study notes on the book (not published; this file is the excerpt)
    title: Author's study notes on ch. 10
---

# Study notes: Software Engineering at Google, ch. 10

The author studied chapter 10 of *Software Engineering at Google*, free online at
[abseil.io](https://abseil.io/resources/swe-book/html/ch10.html) under CC BY-NC-ND 4.0, and wrote notes in their own
words. Only the lines about documents that rot are published here, with what the card of the idea the
Docs rot card links to says, and that idea's own study card. The book's own words are not copied; read the
chapter for them.

## Notes written from memory

- "Its important maintain the document with the code"
- "Documents rot"
  - "Avoid by updating the readme with code"
  - "Add owners and dates"
  - "Delete the unwanted files"

## Study card: Docs rot

The author's study card for the sixth group of ideas in their knowledge map (writing it down), checked 2026-11-17.

- **Everyday example:** an old notice still on the board misleads everyone who reads it.
- **What it says:** documents without owners go stale. Keep them alive: update them with the code, in the same PR;
  give each an owner and a last-checked date (Google sends a reminder after three months untouched); three reviews
  (technical, audience, writing); delete dead documents or mark them obsolete; even "This no longer works!" helps more
  than silence. Agents trust stale docs completely (not the book's point; from the author's notes on document
  templates).
- **Applied to the one-job guard:** the guard's README carries an owner and a last-checked date, and is updated in the
  same PR as the guard.
- **Worksheet question:**

| Document | Owner | Last checked | Updated when |
|---|---|---|---|
| (example) the guard's README | the author | the date | in every PR that changes the guard |

- **Connects to:** it is prevented by docs next to code. (What docs next to code says is below, from the
  author's study card for it.)

## The idea the Docs rot card links to

The author keeps one study card per idea in their knowledge map. The Docs rot card links to one idea that has no note
of its own here yet; what its card says is copied here, in the card's own words.

- **Docs next to code** (a card from the book's ch. 10): treat documentation as code: in source control next to the
  code, with owners, reviews, and changes in the same PR as the code.

## Study card: Docs next to code

The author's study card for the sixth group of ideas in their knowledge map (writing it down), checked 2026-11-17, from
the book's ch. 10.

- **Everyday example:** the manual taped inside the fuse box, not in a drawer in another room.
- **What it says:** documentation is hugely important over time and scale, but it pays the author only later, so it
  feels like a burden. Fix: treat it as code: in source control next to the code, with owners, reviews, and changes in
  the same PR as the code. Google's wiki was shared and unowned; about 90% of pages went untouched for months, and docs
  became the number one developer complaint, until docs moved next to the code. "If you can't explain it and can't
  define it, you probably haven't designed it well enough."
- **Applied to the one-job guard:** the guard's README lives in `guard/` and changes in the same PR as the guard's
  code.
- **Worksheet question:**

| Document | Lives next to | Changes in the same PR as |
|---|---|---|
| (example) the guard's README | `guard/` | the guard's code |

- **Connects to:** or else docs rot.
