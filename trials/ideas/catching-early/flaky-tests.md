---
type: Idea
title: "Flaky tests"
description: "Use when a test sometimes passes and sometimes fails with no code change. A test everyone ignores when red is worth nothing: make tests hermetic and small, keep the less deterministic ones out of the pre-merge checks, and fix a failure at once."
tags: [testing, flaky, nondeterministic, hermetic]
x-unfold-questions:
  - "What is a flaky test?"
  - "A check fails one run in ten with no code change; what should we do about it?"
  - "Why do people stop trusting a red build?"
  - "Should a nondeterministic end-to-end run block merges?"
  - "What does hermetic mean for a check, and why does it reduce random failures?"
  - "Is it worth keeping a randomly failing check that everyone has learned to ignore?"
  - "Why does shared state between checks make them fail in some orders?"
  - "What happens when a red result is ignored by everyone?"
  - "Our two-hour runs fail randomly; are slow browser checks to blame?"
  - "Should a failing check be fixed at once or left for later?"
generated: { by: "claude-code/claude-opus-5-5", at: "2026-11-30T15:30:00Z" }
sources:
  - id: google-ch11
    resource: study notes, not published: google-book/raw-notes/ch11-testing-overview.md
    title: "Google ch. 11, sections 2, 3 and \"Pitfalls of a large test suite\""
  - id: google-ch23
    resource: study notes, not published: google-book/raw-notes/ch23-continuous-integration.md
    title: "Google ch. 23, TL;DR 3"
x-unfold-trial-role: lookalike
x-unfold-lookalike-of: catching-early/ci-ladder.md
---

## What it says

An automated test has three parts: write it, run it, and react when it fails; a failing test gets fixed at once. A test everyone ignores when red is worth nothing.[^google-ch11]

Tests that fail for reasons other than the code are a pitfall of a large suite: a test that breaks for unrelated reasons, or slows every run, costs more than it protects.[^google-ch11] Slow, mostly end-to-end suites (the ice cream cone) are slow and flaky.[^google-ch11]

## How to keep tests steady

- **Hermetic:** each test sets up everything it needs; order does not matter; no shared state with other tests.[^google-ch11]
- **Small:** smaller tests are faster and more deterministic.[^google-ch11]
- **Placed by reliability:** quicker, more reliable tests run before the merge; slower, less deterministic tests run after it.[^google-ch23]

[^google-ch11]: Google ch. 11, sections 2, 3 and "Pitfalls of a large test suite"
[^google-ch23]: Google ch. 23, TL;DR 3
