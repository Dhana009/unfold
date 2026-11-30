---
type: Idea
title: "Semantic versioning"
description: "Use when releasing a new version of a library others depend on. A MAJOR.MINOR.PATCH number tells users what changed: MAJOR for incompatible API changes, MINOR for backward-compatible features, PATCH for backward-compatible fixes."
tags: [semver, versions, releases, compatibility]
x-unfold-questions:
  - "What is semantic versioning?"
  - "We removed a public function from our library; which part of the version number goes up?"
  - "What do MAJOR, MINOR and PATCH mean in a version like 2.4.1?"
  - "Should a bug fix that keeps the API the same be a minor or a patch release?"
  - "How do users know from a version number whether an upgrade will break them?"
  - "What is the difference between a major and a minor release?"
  - "What does version 0.y.z mean for API stability?"
  - "Must we declare a public API before numbering versions this way?"
  - "Can a released version's contents be altered after it is published?"
  - "We added a new optional parameter without breaking callers; what release is that?"
generated: { by: "claude-code/claude-opus-5-5", at: "2026-11-30T15:30:00Z" }
sources:
  - id: semver
    resource: https://semver.org/spec/v2.0.0.html
    title: "Semantic Versioning 2.0.0"
x-unfold-trial-role: lookalike
x-unfold-lookalike-of: change-over-time/able-to-change.md
---

## What it says

Software that uses Semantic Versioning must declare a public API. Its version is MAJOR.MINOR.PATCH:[^semver]

- **MAJOR** goes up for incompatible API changes;
- **MINOR** for functionality added in a backward-compatible way;
- **PATCH** for backward-compatible bug fixes.

## Rules worth knowing

- Major version zero (0.y.z) is for initial development: anything may change, and the public API is not stable.[^semver]
- Once a version is released, its contents must not be modified; any change is a new version.[^semver]

[^semver]: Semantic Versioning 2.0.0
