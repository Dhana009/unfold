---
type: Idea
title: "Deprecation"
description: "Use when removing an old API, library or system that others still use. A removal date alone does not scale: the owners move their users to the new version themselves, or update in place, backward-compatibly."
tags: [deprecation, migration, retirement, backward-compatibility]
x-unfold-questions:
  - "How do we deprecate an old API?"
  - "We want to delete the old Widget by August; how do we get every team off it?"
  - "Is announcing a removal date enough to retire an old library?"
  - "Should we update the old system in place, backward-compatibly, instead of deleting it?"
  - "How do we plan the end of life of an old internal library that other teams still depend on?"
  - "Why does a removal date cause build breaks across the company as it grows?"
  - "Who should migrate users off a retired system?"
  - "Why does forcing every team to react to a removal make each do a worse job?"
  - "How do we retire a shared component without breaking its users?"
  - "What is the Widget deprecation story?"
generated: { by: "claude-code/claude-opus-5-5", at: "2026-11-30T15:30:00Z" }
sources:
  - id: google-ch1
    resource: study notes, not published: google-book/raw-notes/ch01-what-is-software-engineering.md
    title: "Google ch. 1, \"Policies that don't scale\": Widget deprecation"
x-unfold-trial-role: lookalike
x-unfold-lookalike-of: change-over-time/able-to-change.md
---

## What it says

The memo "We'll delete the old Widget on August 15th; make sure you've converted to the new Widget" works when an organisation is small. As the dependency graph deepens, one build break hits a growing share of the company, and "forcing users to respond to churn means that every affected team does a worse job ramping up".[^google-ch1]

## What to do instead

The team that owns the old system does the work of moving its internal users to the new version, or updates in place, backward-compatibly. Experts learn the migration once.[^google-ch1]

[^google-ch1]: Google ch. 1, "Policies that don't scale": Widget deprecation
