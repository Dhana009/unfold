---
type: Idea
title: "One clear sentence: EARS"
description: "Use when writing a requirement down. EARS writes each one as one sentence in a fixed order: optional preconditions, an optional trigger, the system, then shall and the response, in one of five shapes (always, When, While, If-then, Where)."
tags: [ears, requirements, syntax, when-while-if-where, shall]
x-unfold-questions:
  - "What is EARS, the one-sentence format for requirements?"
  - "How do I write a requirement for what happens when a user presses mute?"
  - "Our requirements are vague and every team reads them differently; how do we make them uniform?"
  - "Should this requirement start with When or While?"
  - "What is the Easy Approach to Requirements Syntax?"
  - "What is the difference between a When requirement and an If-then requirement?"
  - "How do I phrase a requirement for an optional feature that only some products have?"
  - "Where does the word shall go in a requirement, and what order do the parts follow?"
  - "Can one requirement combine a state that lasts with a trigger?"
  - "How do I write an If-then requirement for unwanted behaviour, like a wrong card number being typed?"
generated: { by: "claude-code/claude-opus-5-5", at: "2026-11-30T15:30:00Z" }
sources:
  - id: map
    resource: study notes, not published: knowledge-map/deciding-what-to-build/one-clear-sentence.md
    title: "Study notes, knowledge map: One clear sentence: EARS"
  - id: ears
    resource: study notes, not published: requirements/raw-notes/ears.md
    title: "ears"
  - id: readme
    resource: study notes, not published: requirements/raw-notes/README.md
    title: "README, \"Revision\", point 3, and \"How it landed\""
  - id: split-check
    resource: study notes, not published: requirements/teaching/split-check.md
    title: "split-check, rows 7, 9, 17, 20–31"
x-unfold-trial-role: planted
---

**Everyday example:** a cheque has one fixed layout (date, name, amount, signature), so any bank reads any cheque without
guessing.[^map]

## What it says

**EARS** (Easy Approach to Requirements Syntax; Mavin, Rolls-Royce, 2009): a gentle limit on how a requirement is written: one
sentence per requirement, always in the same order, everyday words, "shall" before the response: "When [something happens], the [system] shall [do something]."
Why: plain sentences are vague, their authors often untrained, and a vague line spreads mistakes into everything built
from it, adding risk and cost; EARS needs no special tool and little training, and helps writers whose first language isn't English. Structure: zero or more preconditions,
zero or one trigger, one system, one or more responses. Five shapes:[^map][^ears][^readme][^split-check]

| Starts with | Use it for | Everyday example |
|---|---|---|
| (nothing) | always true | The phone shall weigh under a set limit |
| **When** | a moment, something happens | When mute is pressed, the laptop shall stop all sound |
| **While** | a state that lasts | While no card is in, the ATM shall show "insert card" |
| **If … then** | something goes wrong | If a wrong card number is typed, then the site shall ask again |
| **Where** | an optional feature | Where a car has a sunroof, the door shall have its switch |

They combine: "While on the ground, when reverse thrust is commanded, the engine control shall enable it." Background:
first used for a jet engine control system; used by Airbus, Bosch, Dyson, Honeywell, Intel, NASA, Siemens; taught in
universities. Teach it as the one sentence first,
with everyday examples, no optional parts (the author, 2026-11-15: "don't make it complicated").

## Applied: the plugin core (example)

"If the agent is about to repeat a mistake you corrected, then the plugin shall stop it and show your correction" (If…then:
something going wrong). The author's say-back: "a format making sure all the requirements in the same format… Five shapes". When and While were a little
mixed; sharpened with the ATM: When is a moment, While is a state that lasts.[^map]

## Worksheet question

| Need | Shape (always, When, While, If…then, Where) | The sentence |
|---|---|---|
| (example) never repeat a corrected mistake | If…then | If the agent is about to repeat…, then the plugin shall stop it… |

## Connects to

- **comes from** [problem before solution](problem-before-solution.md); **is checked by** checking one line.[^map]

[^map]: Study notes, knowledge map: One clear sentence: EARS
[^ears]: ears
[^readme]: README, "Revision", point 3, and "How it landed"
[^split-check]: split-check, rows 7, 9, 17, 20–31
