---
type: Idea
title: "Hand dependencies in"
description: "Use when a function or handler needs a database, an email sender or another outside part. Pass what it needs in (dependency injection) instead of letting it import or create it; one bootstrap place picks the real parts, and tests pass fakes."
tags: [dependency-injection, bootstrap, ports-and-adapters, composition-root]
x-unfold-questions:
  - "What is dependency injection?"
  - "My handler imports the email module directly; how do I make it receive the sender instead?"
  - "Where should the real database and email adapters be chosen when the app starts?"
  - "What is a bootstrap script or composition root?"
  - "Should a function grab its collaborators or receive them as arguments?"
  - "What is the difference between explicit and implicit dependencies?"
  - "Why is dependency injection viewed with suspicion in Python?"
  - "What is a port and what is an adapter?"
  - "Should the core of my app ever import the outside world?"
  - "How do I add a new adapter step by step?"
generated: { by: "claude-code/claude-opus-5-5", at: "2026-11-30T15:30:00Z" }
sources:
  - id: design-summary
    resource: study notes, not published: design/raw-notes/design-summary.md
    title: "Design summary, unit 4: the core and the outside (raw notes)"
  - id: cosmic-python
    resource: study notes, not published: design/raw-notes/cosmic-python.md
    title: "Cosmic Python, ch. 13: Dependency Injection (and Bootstrapping), raw notes"
x-unfold-trial-role: lookalike
x-unfold-lookalike-of: one-job-and-boundaries/low-coupling.md
---

## What it says

**Handing in (dependency injection):** a function receives what it needs instead of grabbing it.[^design-summary] The explicit version passes the unit of work or the email sender in; the implicit version imports `email` inside the handler and is tested with `mock.patch`.[^cosmic-python] "Dependency injection (DI) is regarded with suspicion in the Python world."[^cosmic-python]

## The bootstrap

One startup place picks the real parts once and plugs them in; tests pass fakes.[^design-summary] The core never imports the outside; it knows only the shape it needs (the port), and any adapter that fits plugs in.[^design-summary]

## Adding an adapter

Define the API (an ABC), implement the real thing, build a fake for unit tests, find a less fake version to test against, then plug it in at the bootstrap.[^cosmic-python]

[^design-summary]: Design summary, unit 4: the core and the outside (raw notes)
[^cosmic-python]: Cosmic Python, ch. 13: Dependency Injection (and Bootstrapping), raw notes
