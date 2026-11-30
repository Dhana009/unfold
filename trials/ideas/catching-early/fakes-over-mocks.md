---
type: Idea
title: "Fakes over mocks"
description: "Use when a test needs a stand-in for storage, email or another outside part. Give the code a small fake that fits its port instead of patching a mock, and check what the fake recorded."
tags: [testing, fakes, mocks, test-doubles, ports]
x-unfold-questions:
  - "What is the difference between a fake and a mock?"
  - "My handler sends email; how do I check it without sending real mail?"
  - "Why does mock.patch make my code harder to change?"
  - "Should I patch the module the code imports, or pass the stand-in in?"
  - "How simple should a fake repository be, compared with a mock?"
  - "Can a unit check run without a real database at all?"
  - "If something is hard to fake, what does that say about the abstraction?"
  - "Should my fake record what it was asked to do so the check can look at it?"
  - "How do I assert on messages sent through a notifications stand-in?"
  - "Why do mocks that assert a call happened once break on harmless edits?"
generated: { by: "claude-code/claude-opus-5-5", at: "2026-11-30T15:30:00Z" }
sources:
  - id: cosmic-python
    resource: study notes, not published: design/raw-notes/cosmic-python.md
    title: "Cosmic Python, ch. 2 (fake repository) and ch. 13 (fakes and dependency injection), raw notes"
  - id: google-ch12
    resource: study notes, not published: google-book/raw-notes/ch12-unit-testing.md
    title: "Google ch. 12, line 16 (mocks that assert calls)"
x-unfold-trial-role: lookalike
x-unfold-lookalike-of: catching-early/a-good-test.md
---

## What it says

A **fake** is a small working stand-in for an outside part: a `FakeRepository` wraps a `set` with one-line methods, and "if it's hard to fake, the abstraction is" probably wrong.[^cosmic-python] Because the real part and the fake both fit the same port, the test hands the fake in, and the code under test never knows.[^cosmic-python]

A **mock** set up with `mock.patch` replaces a module where the code imports it. Mocks that assert "was called once" check interactions, not results, and break on harmless changes.[^google-ch12] *Cosmic Python* argues against `mock.patch` as a design shortcut.[^cosmic-python]

## Applied

A `FakeNotifications` records each message in a `defaultdict(list)`; the test then asserts on what was recorded. Unit tests use a `FakeUnitOfWork` and need no database.[^cosmic-python]

[^cosmic-python]: Cosmic Python, ch. 2 (fake repository) and ch. 13 (fakes and dependency injection), raw notes
[^google-ch12]: Google ch. 12, line 16 (mocks that assert calls)
