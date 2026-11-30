---
type: Idea
title: "A good test"
description: "Use when writing or reviewing tests. A good test changes only when the behaviour it checks changes: it goes through the public front door, checks results not interactions, tests one behaviour, reads at a glance and sets up everything itself."
tags: [testing, unit-tests, damp, given-when-then, brittle-tests]
x-unfold-questions:
  - "What makes a good unit test?"
  - "I'm writing checks for a function with three behaviours; should each behaviour get its own case?"
  - "Every time I refactor, dozens of my unit tests go red even though the behaviour did not change; what is wrong with them?"
  - "Should I assert that the mock was called once, or assert on the returned value?"
  - "What does DAMP over DRY mean when writing specs?"
  - "Is it better to share setup in a helper or repeat it inside each case?"
  - "How should I lay out a single case so setup, action and assertion sit in separate blocks?"
  - "When a check fails, how do I make the failure message read like a bug report?"
  - "Is it fine to compute the expected value with a loop inside the check?"
  - "How do I name a case so the name says the behaviour and the expected result?"
  - "Should my checks call private helper functions directly or go through the public interface?"
generated: { by: "claude-code/claude-opus-5-5", at: "2026-11-30T15:30:00Z" }
sources:
  - id: map
    resource: study notes, not published: knowledge-map/catching-early/a-good-test.md
    title: "Study notes, knowledge map: A good test"
  - id: google-ch12
    resource: study notes, not published: google-book/raw-notes/ch12-unit-testing.md
    title: "Google ch. 12, lines 9–36"
  - id: google-ch11
    resource: study notes, not published: google-book/raw-notes/ch11-testing-overview.md
    title: "Google ch. 11, lines 44–45 (hermetic, no logic)"
  - id: notes
    resource: study notes, not published: google-book/my-notes-and-review/my-notes-before-relearning.md
    title: "Study notes (\"Unit testing\")"
x-unfold-trial-role: planted
---

**Everyday example:** a phone's power button has several behaviours (short press, long press, press while off); each gets
its own check. You check that the parcel arrived, not every turn the courier took.[^map]

## What it says (Google ch. 12, and the study notes on it)

**Tests that don't break for no reason:**
1. **Unchanging:** a test changes only when the behaviour it checks changes. Brittle tests break on refactors, new
   features and bug fixes; that must not happen.
2. **Through the public front door:** call the code the way its users do; if something has no public need, remove those
   cases.
3. **Check the result, not the interactions:** the outputs, not the steps taken.[^map][^google-ch12][^google-ch11][^notes]

**Clear tests:**
4. **Readable at a glance:** everything that matters to the result is in the test; boring setup may go in a helper.
5. **Behaviours, not methods:** one test per behaviour; a method can have several behaviours, and one behaviour can use
   several functions.
6. **Given / when / then:** set up, act, check, in separate blocks.
7. **The name says the behaviour:** the action and the expected result; an "and" in a name is a warning.
8. **No logic in tests:** write the expected value out as a plain number or string; never compute it.
9. **A failure reads like a bug report:** the input, what was expected, what it got.
10. **Self-contained (DAMP over DRY):** each test sets up everything itself, even if setup repeats, because nobody tests
    the test. Few dependencies.

## Applied: the one-job guard

The author: tests "should be self-contained… have all the setup and everything within. The dependencies should be reduced". How to
write the guard's tests is on the build list (Google ch. 12 is all implementation). The author's build notes 10 and 15.[^map]

## Worksheet question

| Behaviour | Given | When | Then |
|---|---|---|---|
| (example) blocks a big file | a file of 2,000 lines | the agent saves it | the guard blocks, with the fixed message |

## Connects to

- **runs on the** [CI ladder](ci-ladder.md); **its failure must be** clear.
- **uses only the** front door.[^map]

[^map]: Study notes, knowledge map: A good test
[^google-ch12]: Google ch. 12, lines 9–36
[^google-ch11]: Google ch. 11, lines 44–45 (hermetic, no logic)
[^notes]: Study notes ("Unit testing")
