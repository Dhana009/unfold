---
type: Idea
title: "One document, one type"
description: "Use when deciding what kind of document to write or where it goes. A document should have a single purpose and stick to it: landing page, reference, design doc, tutorial or conceptual."
tags: [documentation, reference, tutorial, design-doc, landing-page]
x-unfold-questions:
  - "What are the five types of documentation?"
  - "Our README mixes setup steps, API reference and design rationale; how should I split it?"
  - "Where should a tutorial live compared with a design doc?"
  - "What is a landing page in documentation?"
  - "Should a single document have more than one purpose?"
  - "What is the difference between reference docs and conceptual docs?"
  - "Do code comments count as documentation?"
  - "What goes in a design doc before major work starts?"
  - "Which README lives next to the code and changes in the same PR?"
  - "What kind of document walks someone through setup?"
generated: { by: "claude-code/claude-opus-5-5", at: "2026-11-30T15:30:00Z" }
sources:
  - id: google-ch10
    resource: study notes, not published: google-book/raw-notes/ch10-documentation.md
    title: "Google ch. 10, \"The 5 types\""
x-unfold-trial-role: lookalike
x-unfold-lookalike-of: writing-it-down/two-readers.md
---

## What it says

"A document should have, in general, a singular purpose, and stick to it." The five types:[^google-ch10]

| Type | What it is |
|---|---|
| Landing page | "clearly identifies its purpose", "only links" |
| Reference | "anything that documents the usage of code", comments included |
| Design doc | goals and "implementation strategy"; approved before major work |
| Tutorial | "walks someone through the setup" |
| Conceptual | "to impart understanding" |

Only a unit's README lives next to its code, and it changes in the same PR as that code.[^google-ch10]

[^google-ch10]: Google ch. 10, "The 5 types"
