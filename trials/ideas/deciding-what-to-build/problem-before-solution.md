---
type: Idea
title: "Problem before solution"
description: "Use when someone asks for a feature or you write a requirement. A requirement says what must be true, not how; keep asking why until the real need shows, and write it so anyone can check it."
tags: [requirements, needs, why, implementation-free]
x-unfold-questions:
  - "Why put the problem before the solution when writing requirements?"
  - "A stakeholder asked for a drill; how do I find out what they really need?"
  - "We built exactly the feature that was asked for and it still did not help; what went wrong?"
  - "Should a requirement say how the system works, or only what must be true?"
  - "How does asking why again and again uncover the real need?"
  - "What is the difference between a need and a wish that already names an implementation?"
  - "How do I write a requirement so anyone, a person or an agent, can check it?"
  - "Someone says the plugin needs memory; what should I ask next?"
  - "When should I list what will change: per requirement or once for the whole set?"
  - "How do I keep implementation details out of a requirement?"
generated: { by: "claude-code/claude-opus-5-5", at: "2026-11-30T15:30:00Z" }
sources:
  - id: map
    resource: study notes, not published: knowledge-map/deciding-what-to-build/problem-before-solution.md
    title: "Study notes, knowledge map: Problem before solution"
  - id: readme
    resource: study notes, not published: requirements/raw-notes/README.md
    title: "README, \"Revision\", point 1"
  - id: nasa-appendix-c
    resource: study notes, not published: requirements/raw-notes/nasa-appendix-c.md
    title: "nasa-appendix-c, C.2 (keep out implementation)"
  - id: split-check
    resource: study notes, not published: requirements/teaching/split-check.md
    title: "split-check, rows 1–5, 35"
x-unfold-trial-role: planted
---

**Everyday example:** you ask a shop for a drill. Why? To make a hole. Why? To hang a photo. Now a sticky hook or a nail
would do: "a drill" was a solution; "hang a photo" was the need. A requirement is like a tailor's order slip:
measurements anyone can read.[^map]

## What it says

A requirement says what must be true, not how. Keep asking "why?" until the real need shows; a wish often arrives
already shaped as a solution ("why do you need the requirement?" may reveal the real one). Write it so anyone, a person or
an agent, can check it. Then list once, for the whole set, what will change.[^map][^readme][^nasa-appendix-c][^split-check]

## Applied: the plugin core (example, nothing decided)

"The plugin needs memory" is a drill. Why? It forgets corrections. Why does that hurt? It repeats a mistake you already
corrected. The need: "the agent never repeats a mistake you have already corrected"; the agent offered other ways (memory, a rule file
read before every task, a check that blocks the known mistake). The author's say-back: "you'll keep on asking the question, why questions, until a real need comes to you".[^map]

## Worksheet question

| The wish as said | Why? (until the need) | The need, with no solution in it |
|---|---|---|
| (example) the plugin needs memory | it forgets corrections → it repeats corrected mistakes | the agent never repeats a corrected mistake |

## Connects to

- **each need becomes** [one clear sentence](one-clear-sentence.md).[^map]

[^map]: Study notes, knowledge map: Problem before solution
[^readme]: README, "Revision", point 1
[^nasa-appendix-c]: nasa-appendix-c, C.2 (keep out implementation)
[^split-check]: split-check, rows 1–5, 35
