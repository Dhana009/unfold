---
type: Idea
title: "A prototype as evidence"
description: "Use when you are unsure whether an approach works at all, or whether a design doc is worth writing. A quick prototype is evidence (\"I tried it out and it works\"); link it from the design doc, and skip the doc when the design is not ambiguous."
tags: [prototype, proof-of-concept, spike, design-docs]
x-unfold-questions:
  - "When should I build a prototype before the real thing?"
  - "I'm not sure our approach will even work; how do I find out cheaply?"
  - "Can a quick experiment count as evidence in a design doc?"
  - "Should a design doc include code?"
  - "What is a spike or proof of concept?"
  - "What is the difference between a design doc and an implementation manual?"
  - "When is a design doc not worth writing?"
  - "How long should a design doc be for a small incremental change?"
  - "How do I show design doc reviewers that an approach works, with a prototype rather than argument?"
  - "What is the warning sign of a design doc that lists steps with no trade-offs?"
generated: { by: "claude-code/claude-opus-5-5", at: "2026-11-30T15:30:00Z" }
sources:
  - id: design-docs
    resource: study notes, not published: design/raw-notes/design-docs-at-google.md
    title: "Malte Ubl, \"Design Docs at Google\" (2020), raw notes: sections, length, when not to write one"
x-unfold-trial-role: lookalike
x-unfold-lookalike-of: deciding-what-to-build/problem-before-solution.md
---

## What it says

A prototype can be evidence: "I tried it out and it works." A design doc rarely holds code, only for novel algorithms, and links prototypes instead.[^design-docs]

## When a design doc is worth it

- Skip it when the design problem is not ambiguous, in the problem or in the solution; its benefits must outweigh its overhead.[^design-docs]
- Warning sign: an "implementation manual" ("This is how we are going to implement it") with no trade-offs, alternatives or reasoning.[^design-docs]
- Length: about 10 to 20 pages for larger projects; a "mini design doc" of 1 to 3 pages for incremental work.[^design-docs]

[^design-docs]: Malte Ubl, "Design Docs at Google" (2020), raw notes: sections, length, when not to write one
