---
type: Idea
title: "Three reviews for a document"
description: "Use when a document is ready for review or may have gone stale. Give it an owner and three reviews (technical for accuracy, audience for clarity, writing for consistency), date it, and remove or mark obsolete what no longer works."
tags: [documentation, review, owners, freshness]
x-unfold-questions:
  - "What are the three reviews a document needs?"
  - "Who should review our docs for clarity?"
  - "Our docs have no owner and nobody updates them; what should we do?"
  - "What is a freshness date in documentation?"
  - "Should we delete a document that no longer works, or mark it obsolete?"
  - "What is the difference between a technical review and an audience review?"
  - "How do we remind owners about docs untouched for three months?"
  - "Should documentation changes be reviewed like code changes?"
  - "Is saying this no longer works better than saying nothing?"
  - "What does a writing review check for?"
generated: { by: "claude-code/claude-opus-5-5", at: "2026-11-30T15:30:00Z" }
sources:
  - id: google-ch10
    resource: study notes, not published: google-book/raw-notes/ch10-documentation.md
    title: "Google ch. 10, \"Keep documents alive\""
x-unfold-trial-role: lookalike
x-unfold-lookalike-of: writing-it-down/two-readers.md
---

## What it says

- **An owner:** "Documents without owners become stale and difficult to maintain."[^google-ch10]
- **Reviewed with the code,** by three reviews: technical (accuracy), audience (clarity, by someone new) and writing (consistency).[^google-ch10]
- **Freshness dates:** `freshness: { owner: ... reviewed: '2019-02-27' }`, with a reminder after three months untouched.[^google-ch10]
- **Dead documents:** "remove it or identify it as obsolete"; even "'This no longer works!' is more helpful than saying nothing".[^google-ch10]

[^google-ch10]: Google ch. 10, "Keep documents alive"
