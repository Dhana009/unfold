---
type: Idea
title: "Continuous delivery and release candidates"
description: "Use when getting merged changes out to users. Continuous delivery builds release candidates and tests each whole candidate on its way to users, then keeps running the same checks against production as probers."
tags: [continuous-delivery, cd, release, probers, production]
x-unfold-questions:
  - "What is continuous delivery?"
  - "What is a release candidate and what is run against it?"
  - "How do we keep checking a service once it is live in production?"
  - "What is a prober?"
  - "What is the difference between continuous integration and continuous delivery?"
  - "Should the full suite run against the whole candidate before it reaches users?"
  - "After code is merged, what happens before users get it?"
  - "Can the same suite we run before release also run against the live system?"
  - "How are builds that go out to users different from builds tested after each merge?"
  - "What checks run on the way from main to our users?"
generated: { by: "claude-code/claude-opus-5-5", at: "2026-11-30T15:30:00Z" }
sources:
  - id: google-ch23
    resource: study notes, not published: google-book/raw-notes/ch23-continuous-integration.md
    title: "Google ch. 23, \"The core\" and section 1a, rungs 4 and 5"
x-unfold-trial-role: lookalike
x-unfold-lookalike-of: catching-early/ci-ladder.md
---

## What it says

**Continuous delivery (CD):** release candidates are built and tested on the way to users. It follows continuous integration, where every change is joined in and tested by a machine straight away.[^google-ch23]

## The last steps before users

1. **Release candidate:** a build of the whole system that may ship; "it will run larger tests against the entire candidate".[^google-ch23]
2. **Production:** "the same suite of tests against production", run as probers that keep checking the live service.[^google-ch23]

[^google-ch23]: Google ch. 23, "The core" and section 1a, rungs 4 and 5
