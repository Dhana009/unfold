---
type: Idea
title: "Changing the rules"
description: "Use when an existing coding rule no longer fits, people keep working around it, or someone asks for an exception. Keep each rule's reasoning beside it, change it through a proposal backed by real code, and grant waivers rarely."
tags: [style-guide, waivers, exceptions, arbiters]
x-unfold-questions:
  - "How do we change a rule in our style guide?"
  - "People keep working around one of our conventions; what does that tell us?"
  - "Who decides when a style guide changes?"
  - "Should a proposal to change a convention show real cases or hypothetical risks?"
  - "What are style arbiters?"
  - "When should we grant an exception or waiver to a coding rule?"
  - "Why did Google's Python style guide change its CamelCase naming rule to allow snake_case?"
  - "Why should each rule keep its reasoning written next to it?"
  - "What should we do when many people ask for the same near-miss exception?"
  - "What events should make us revisit an old convention?"
generated: { by: "claude-code/claude-opus-5-5", at: "2026-11-30T15:30:00Z" }
sources:
  - id: google-ch8
    resource: study notes, not published: google-book/raw-notes/ch08-style-guides-and-rules.md
    title: "Google ch. 8, \"Changing the rules\""
x-unfold-trial-role: lookalike
x-unfold-lookalike-of: rules-and-checks/rule-vs-tip.md
---

## What it says

Triggers to revisit a rule: a new language version; a rule people keep working around; enforcement tools growing too complex. Keep the reasoning with every rule, so you can see when conditions change.[^google-ch8]

## The process

A proposal names a real problem shown by patterns in existing code, "not hypothetical examples of things that could go wrong"; the community discusses it; style arbiters, long-time language experts, decide by consensus. "Changes are not made according to personal preference; they're trade-off judgments."[^google-ch8]

## Exceptions

"Waivers are not granted lightly": only when it is "more beneficial to permit the rule-breaking than to avoid it". Repeated near-miss requests can mean the rule needs clarifying.[^google-ch8] Case: Python's CamelCase rule became snake_case allowed, file-wide, once snake_case was already leaking in with third-party libraries.[^google-ch8]

[^google-ch8]: Google ch. 8, "Changing the rules"
