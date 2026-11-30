---
type: Idea
title: "Rule vs tip"
description: "Use when deciding whether something must be a rule everyone follows or only advice. Something becomes a rule only when its cost applies everywhere; every rule costs memory, so the rest stays a tip."
tags: [rules, guidance, style-guide, resilience]
x-unfold-questions:
  - "What is the difference between a rule and a tip?"
  - "Our team wants to require a 2,000 line limit; should it block or just advise?"
  - "We have so many must-follow conventions that nobody remembers them; how do we decide which deserve to be mandatory?"
  - "Should splitting a file when it does more than one job be mandatory or just guidance?"
  - "What is the difference between laws and shoulds in a style guide?"
  - "Red light versus safe distance: which kind of guidance is enforced and which is advice?"
  - "When does a coding convention deserve to be enforced everywhere with no exceptions?"
  - "Do mandatory conventions cost anything, even when they are good?"
  - "How does a convention keep code working as the team and time grow?"
  - "How do I decide on a hard maximum file size when we don't yet have data?"
generated: { by: "claude-code/claude-opus-5-5", at: "2026-11-30T15:30:00Z" }
sources:
  - id: map
    resource: study notes, not published: knowledge-map/rules-and-checks/rule-vs-tip.md
    title: "Study notes, knowledge map: Rule vs tip"
  - id: google-ch8
    resource: study notes, not published: google-book/raw-notes/ch08-style-guides-and-rules.md
    title: "Google ch. 8, lines 27–41 (rules vs guidance; why have rules)"
  - id: notes
    resource: study notes, not published: google-book/my-notes-and-review/my-notes-before-relearning.md
    title: "Study notes (purpose of rules; resilience; \"cost of it applies everywhere\")"
  - id: the-decision
    resource: study notes, not published: file guard build notes
    title: "The decision, \"Open for the build stage\""
x-unfold-trial-role: planted
---

**Everyday example:** "stop at a red light" is a rule: everyone, everywhere, no exceptions, and you are stopped if you
break it. "Keep a safe distance" is a tip: good advice, nobody blocks you.[^map]

## What it says

Rules exist to encourage good behaviour and discourage bad behaviour. Google: "Rules are laws"; guidance is the "shoulds".
Something becomes a rule only when its cost applies everywhere, so everyone must remember and follow it; the rest stays a
tip. A rule earns its place when it keeps the code working as the team and time grow (the author's word: resilience). Every rule
costs something: people must remember it.[^map][^google-ch8][^notes][^the-decision]

## Applied: the one-job guard

The author's rules: "a rule is less than 2000 lines and also one job per file is a rule". The tip, fixed with the author's "ok": split
only when a file does more than one job (not "whenever possible": split by secret, not by size). Decided 2026-11-16: a
hard limit; a file must be under 2,000 lines, and at 2,000 or more the guard blocks; the author: "let's not allow more than 2,000
lines". The author, 2026-11-17, why it stands for now: "2000 lines is something we see it is something like at max we can go, okay, so don't go more for now we don't have the data, it is correct or not… you have to monitor it, then only we can think about it taking a decision". The author's build note 6.[^map]

## Worksheet question

| Rule (always followed) | Tip (advice) |
|---|---|
| (example) a file is under 2,000 lines | split only when a file does more than one job |

## Connects to

- **a rule must** pull its weight.[^map]

[^map]: Study notes, knowledge map: Rule vs tip
[^google-ch8]: Google ch. 8, lines 27–41 (rules vs guidance; why have rules)
[^notes]: Study notes (purpose of rules; resilience; "cost of it applies everywhere")
[^the-decision]: The decision, "Open for the build stage"
