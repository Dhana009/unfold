---
type: Idea
title: "The One-Version Rule"
description: "Use when several parts of a codebase want different versions of the same third-party library. Keep one version of each library for the whole codebase, so two parts never pull in clashing copies (the diamond problem)."
tags: [dependencies, third-party, diamond-problem, versions]
x-unfold-questions:
  - "What is the One-Version Rule?"
  - "Two of our services need different releases of the same library; what should we do?"
  - "What is the diamond dependency problem?"
  - "Should each team pick its own version of a shared package?"
  - "Why does Google keep a single copy of each external library?"
  - "What goes wrong when one program pulls in two versions of the same package?"
  - "Is it okay for our monorepo to vendor two copies of requests?"
  - "How is keeping a single copy of each library different from pinning an exact release in a lock file?"
  - "How do we stop several copies of a third-party package from spreading across the codebase?"
generated: { by: "claude-code/claude-opus-5-5", at: "2026-11-30T15:30:00Z" }
sources:
  - id: google-ch18
    resource: study notes, not published: google-book/raw-notes/ch18-build-systems-dependencies.md
    title: "Google ch. 18, TL;DR 5 and \"4. Pin external versions\""
x-unfold-trial-role: lookalike
x-unfold-lookalike-of: change-over-time/scale.md
---

## What it says

Google keeps a One-Version Rule: one version of each third-party library in the whole codebase, to avoid the diamond problem.[^google-ch18] In the diamond, two parts of one program depend on the same library at different versions, and the program cannot have both.

## How it relates to pinning

Pinning writes an exact version (`requests==2.32.3` or a lock file) so builds are reproducible; the One-Version Rule says there is only one such version for everyone.[^google-ch18]

[^google-ch18]: Google ch. 18, TL;DR 5 and "4. Pin external versions"
