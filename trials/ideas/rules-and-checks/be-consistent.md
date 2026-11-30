---
type: Idea
title: "Be consistent"
description: "Use when choosing between equally good conventions such as naming, indentation or import order. Pick one answer, write it down and use it everywhere, because one answer is cheaper to read and keep; bend only for practical needs such as performance."
tags: [style-guide, consistency, conventions, bikeshedding]
x-unfold-questions:
  - "Why does consistency matter in a codebase?"
  - "Two-space or four-space indent: how do we stop arguing about it?"
  - "What is bikeshedding?"
  - "Should a small short-lived project follow the company-wide convention?"
  - "What does Parkinson's law of triviality say about naming debates?"
  - "When is it okay to break from the usual convention for performance or interoperability?"
  - "Why should naming and import order follow one convention when no option is technically better?"
  - "What does a foolish consistency is the hobgoblin of little minds mean for style guides?"
  - "Why did Google's Python guide first use two-space indents?"
  - "How does one answer for everything help readers who chunk code?"
generated: { by: "claude-code/claude-opus-5-5", at: "2026-11-30T15:30:00Z" }
sources:
  - id: google-ch8
    resource: study notes, not published: google-book/raw-notes/ch08-style-guides-and-rules.md
    title: "Google ch. 8, principle 3 \"Be consistent\", principle 5, and \"Building in consistency\""
x-unfold-trial-role: lookalike
x-unfold-lookalike-of: rules-and-checks/rule-vs-tip.md
---

## What it says

"Consistency is key." Experts read code in chunks; "It's the consistency of having one answer rather" than many that lets them see what code does, not its layout. As owners leave and projects merge, consistency keeps that cheap.[^google-ch8]

## Picking one answer

For naming, indentation and import order there is no clear technical winner, so pick one and move on: "we make and document a decision primarily to make and document a decision". Endless debate here is bikeshedding (Parkinson's law of triviality).[^google-ch8] Python once used two-space indents "to be consistent with our C++ code".[^google-ch8]

## When to bend

"A foolish consistency is the hobgoblin of little minds": performance and interoperability matter too. For small, short-lived work, internal consistency matters more.[^google-ch8]

[^google-ch8]: Google ch. 8, principle 3 "Be consistent", principle 5, and "Building in consistency"
