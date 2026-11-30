---
type: Idea
title: "High cohesion"
description: "Use when deciding what belongs inside one module. Cohesion is the strength of association of the elements within a module; keep it high, so everything inside a unit belongs together and nothing unrelated sits with it."
tags: [cohesion, modules, modular-design, design-principles]
x-unfold-questions:
  - "What is high cohesion?"
  - "My utils module holds date helpers, email code and database setup; what is wrong with it?"
  - "How do I decide which functions belong in the same module?"
  - "What does SWEBOK mean by the strength of association inside a module?"
  - "Is a module whose parts have nothing to do with each other a problem?"
  - "What is the difference between cohesion and coupling?"
  - "Should cohesion be kept as high as possible?"
  - "How do modular design, coupling and cohesion fit together?"
  - "What makes a module's insides belong together?"
  - "Why is a grab-bag helpers file a design smell?"
generated: { by: "claude-code/claude-opus-5-5", at: "2026-11-30T15:30:00Z" }
sources:
  - id: google-ch18
    resource: study notes, not published: google-book/raw-notes/ch18-build-systems-dependencies.md
    title: "Google ch. 18, \"Names\": modular design, low coupling, high cohesion"
  - id: swebok-ch3
    resource: study notes, not published: design/raw-notes/swebok-v4-ch3.md
    title: "SWEBOK v4 ch. 3, design principles (raw notes)"
x-unfold-trial-role: lookalike
x-unfold-lookalike-of: one-job-and-boundaries/low-coupling.md
---

## What it says

**High cohesion:** what is inside one unit belongs together.[^google-ch18] SWEBOK defines cohesion as the "strength of association of the elements within a module" and says to maximise it.[^swebok-ch3]

## How it fits with the other names

**Modular design** cuts a system into small units, each doing one job; **coupling** is how much units depend on each other, kept loose; **cohesion** is how well the inside of each unit hangs together, kept high.[^google-ch18][^swebok-ch3] A grab-bag module of unrelated helpers has low cohesion.

[^google-ch18]: Google ch. 18, "Names": modular design, low coupling, high cohesion
[^swebok-ch3]: SWEBOK v4 ch. 3, design principles (raw notes)
