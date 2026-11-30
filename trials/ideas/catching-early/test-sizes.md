---
type: Idea
title: "Test sizes and the mix of tests"
description: "Use when deciding how many unit, integration and end-to-end tests a project needs, or what a test may touch. Size is the resources a test may use, scope is how much code it checks; aim for a pyramid of mostly small, fast tests."
tags: [testing, test-pyramid, unit, integration, end-to-end]
x-unfold-questions:
  - "What are small, medium and large tests?"
  - "Our suite is mostly browser end-to-end runs and takes two hours; how should we rebalance it?"
  - "May a unit check touch the network or the disk?"
  - "What is the test pyramid, and what is the ice cream cone?"
  - "What is the difference between a test's size and its scope?"
  - "Roughly what share of our checks should be unit, integration and end-to-end?"
  - "Is a check that starts a local database still small?"
  - "We have many unit and many end-to-end checks but almost nothing in between; what shape is that?"
  - "Why are smaller checks faster and more deterministic?"
  - "Does high line coverage mean we have enough checks?"
generated: { by: "claude-code/claude-opus-5-5", at: "2026-11-30T15:30:00Z" }
sources:
  - id: google-ch11
    resource: study notes, not published: google-book/raw-notes/ch11-testing-overview.md
    title: "Google ch. 11, sections 3 (size and scope) and 4 (coverage)"
x-unfold-trial-role: lookalike
x-unfold-lookalike-of: catching-early/a-good-test.md
---

## What it says

**Size** is the resources a test may use. A small test runs in one process with no network, no disk and no sleeping; a medium test stays on one machine and may use localhost, such as a local database; a large test may use many machines and real remote systems. Smaller tests are faster and more deterministic.[^google-ch11]

**Scope** is how much code a test checks: unit (one small piece), integration (a few pieces together) or end-to-end (the whole system).[^google-ch11]

## The mix

Google aims for about 80% unit, 15% integration and 5% end-to-end tests: a pyramid. Two bad shapes: the ice cream cone (mostly slow manual and end-to-end tests, few unit tests) and the hourglass (many unit and end-to-end tests, few in the middle).[^google-ch11]

Coverage misleads: a line that ran is not a result that was checked, so high coverage does not mean enough tests.[^google-ch11]

[^google-ch11]: Google ch. 11, sections 3 (size and scope) and 4 (coverage)
