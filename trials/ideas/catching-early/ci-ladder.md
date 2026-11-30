---
type: Idea
title: "The CI ladder"
description: "Use when deciding which automated checks run when: on your machine, before merge, after merge, at release, live. A bug costs more the later it is caught, so run fast reliable checks early and only the tests a change can reach."
tags: [ci, continuous-integration, presubmit, post-submit, dependency-graph]
x-unfold-questions:
  - "What is the CI ladder?"
  - "Which checks should run before a merge and which can wait until after it lands on main?"
  - "Our pre-merge pipeline takes an hour because it runs every slow end-to-end suite; how should we split it?"
  - "Should slow, less reliable checks block a pull request from merging?"
  - "What are presubmit and post-submit checks?"
  - "How much more does a bug cost when it is found in production instead of on my own machine?"
  - "If module A uses module B and I change B, which suites need to run?"
  - "Why does a bug cost so much more the later it is found?"
  - "Where should a hook that checks a file at save time sit among the other automated checks?"
  - "Does continuous integration matter more as a codebase gets older and bigger?"
generated: { by: "claude-code/claude-opus-5-5", at: "2026-11-30T15:30:00Z" }
sources:
  - id: map
    resource: study notes, not published: knowledge-map/catching-early/ci-ladder.md
    title: "Study notes, knowledge map: The CI ladder"
  - id: google-ch23
    resource: study notes, not published: google-book/raw-notes/ch23-continuous-integration.md
    title: "Google ch. 23, lines 7–49"
  - id: notes
    resource: study notes, not published: google-book/my-notes-and-review/my-notes-before-relearning.md
    title: "Study notes (\"Ci cd\")"
x-unfold-trial-role: planted
---

**Everyday example:** a typo caught by spell-check, by the teacher a week later, or printed in the newspaper; the later,
the dearer. Excel recalculates only the cells that use the changed cell.[^map]

## What it says

CI (continuous integration): a machine checks every change as early as possible, because a bug costs more the later it is
caught. **When, the ladder:** your own machine → before merge (presubmit: only fast, reliable tests) → after merge
(post-submit: all the relevant, slower tests) → release → live. **Which tests:** only what the change can reach, found
from a live dependency graph: if A uses B, a change to B runs A's and B's tests; a change to A runs only A's. Small,
focused changes reach fewer tests and finish sooner. CI matters more as code ages and grows.[^map][^google-ch23][^notes]

## Applied: the one-job guard

The guard sits on the very first rung: it catches the problem the moment a file is saved. The weekly walk sits after
merging and catches what slipped past (agreed with the author's "nxt"). The author: "the fast tests are run on the local machine… which
runs on the CAC [CI]"; "The dependencies should be reduced because if there are so many dependencies, if you make a
change, then A depends on B". Setting up CI is on the build list. The author's build note 15.[^map]

## Worksheet question

| Check | Where it sits: on save, before merge, after merge |
|---|---|
| (example) the guard | on save |

## Connects to

- **fed by** small PRs; **a failure must be** clear.
- **cheaper with** [low coupling](../one-job-and-boundaries/low-coupling.md): fewer tests reached.[^map]

[^map]: Study notes, knowledge map: The CI ladder
[^google-ch23]: Google ch. 23, lines 7–49
[^notes]: Study notes ("Ci cd")
