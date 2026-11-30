---
type: Idea
title: "Able to change"
description: "Use when the tools, technology or needs around your code may shift during its life. Code is sustainable when you are able to edit it so it works again after such a shift, without breaking everything, at a fair cost."
tags: [sustainability, sustainable-code, maintenance, adaptability]
x-unfold-questions:
  - "What does it mean for code to be able to change?"
  - "Claude Code may alter how it reports a file save; how do I keep my hook working after that?"
  - "After a framework upgrade our app stopped working and fixing it means rewriting everything; what did we miss?"
  - "Is sustainable code code that we must keep editing, or code we could edit if we needed to?"
  - "What does sustainability mean for a codebase?"
  - "What is the difference between choosing not to update code and being unable to update it?"
  - "Which things around my tool might shift within a year, such as its tools, the technology or what users need?"
  - "Why does an app nobody can update start crashing after a few phone OS releases?"
  - "How can I keep the cost of following an outside update fair, without breaking everything?"
generated: { by: "claude-code/claude-opus-5-5", at: "2026-11-30T15:30:00Z" }
sources:
  - id: map
    resource: study notes, not published: knowledge-map/change-over-time/able-to-change.md
    title: "Study notes, knowledge map: Able to change"
  - id: google-ch1
    resource: study notes, not published: google-book/raw-notes/ch01-what-is-software-engineering.md
    title: "Google ch. 1, lines 19–20 (TL;DR 3), 50–52 (capability), 101–111"
  - id: notes
    resource: study notes, not published: google-book/my-notes-and-review/my-notes-before-relearning.md
    title: "Study notes (\"Changes occurs in the system, adaptability\")"
x-unfold-trial-role: planted
---

**Everyday example:** your phone gets a new Android version every year. A banking app the bank can still update keeps
working; an app nobody can update starts crashing after a few updates.[^map]

## What it says

Over its life, everything around your code changes: the tools it uses, the technology, what people need from it. Code
is **sustainable** when you are able to edit it so it works again after such a change, without breaking everything, at
a fair cost. It is about being able to, not a duty to change: you may choose not to. Two parts: something outside
changes; you edit your code to follow, and it still works.[^map][^google-ch1][^notes]

## Applied: the one-job guard

Things around the guard that can change: Claude Code (how it tells us a file is about to be saved) and the rule itself.
The author: "the code must be sustainable even something outer to it changes, like the claude code changes how it read or tells
saving the file". The author's build note 2. How: only the "listen" step knows Claude Code (`../one-job-and-boundaries/low-coupling.md`).[^map]

## Worksheet question

| What may change around it within a year | The one part that would change |
|---|---|
| (example) Claude Code's save message | the guard's "listen" step |

## Connects to

- **is made possible by** [low coupling](../one-job-and-boundaries/low-coupling.md).
- **is protected by** tests (tests let code change).
- **is limited by** Hyrum's Law: what others rely on is hard to change.[^map]

[^map]: Study notes, knowledge map: Able to change
[^google-ch1]: Google ch. 1, lines 19–20 (TL;DR 3), 50–52 (capability), 101–111
[^notes]: Study notes ("Changes occurs in the system, adaptability")
