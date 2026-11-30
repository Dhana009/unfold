---
type: Idea
title: "Scale"
description: "Use when a task is done again and again by people, such as reviews, checks or migrations. Human effort must not grow with the number of people or changes; let a rule or a tool do the checking."
tags: [scalability, churn-rule, beyonce-rule, automation, policies]
x-unfold-questions:
  - "What does it mean for a policy to scale?"
  - "We review every file by hand; how do we keep that work from growing as more people join?"
  - "Our reviewer is overwhelmed now that the team tripled; what went wrong in how we set up the checking?"
  - "When a shared library changes, should its owners migrate every user, or should each team move itself?"
  - "What are the Churn Rule and the Beyonce Rule?"
  - "Who should do the checking of something done again and again: a person or a tool?"
  - "A teammate's refactor broke my untested feature; under the Beyonce Rule, whose fault is it?"
  - "How do I tell whether a task's human effort will grow as fast as the work itself?"
  - "Why does a teacher who checks homework by hand break down with 3,000 students?"
generated: { by: "claude-code/claude-opus-5-5", at: "2026-11-30T15:30:00Z" }
sources:
  - id: map
    resource: study notes, not published: knowledge-map/change-over-time/scale.md
    title: "Study notes, knowledge map: Scale"
  - id: google-ch1
    resource: study notes, not published: google-book/raw-notes/ch01-what-is-software-engineering.md
    title: "Google ch. 1, lines 23–24 (TL;DR 5), 113–149 (policies; Churn Rule line 132; Beyoncé Rule line 142)"
  - id: notes
    resource: study notes, not published: google-book/my-notes-and-review/my-notes-before-relearning.md
    title: "Study notes (\"Moving things depend on who made it\")"
x-unfold-trial-role: planted
---

**Everyday example:** a teacher checks homework by hand. 30 students is fine; 3,000 and she never sleeps. Give each
student an answer key to check first, and her work stays the same however many join.[^map]

## What it says

Any task done again and again must not grow with the number of people or changes. If human effort grows as fast as the
work, it breaks one day; a rule or a tool that does the checking scales. Two of Google's policies:
- **The Churn Rule** (the author's note: "Moving things depend on who made it"): the team that changes something shared does the
  work of moving everyone over, instead of every user team doing it badly alone.
- **The Beyoncé Rule:** "If you liked it, you should have put a test on it"; a change that breaks something untested is
  not the changer's fault (`../catching-early/never-break.md`).[^map][^google-ch1][^notes]

## Applied: the one-job guard

The guard checks every save automatically; the author: "the guard check right automatically". It must not ask an AI "still one
job?" on every save either, since that cost grows with the work too; when it asks is an open decision for the build. The
old rule's answer (record T183): about 500 lines was the alarm that decides when to ask, so small files pass without
asking. The author's build note 4.[^map]

## Worksheet question

| What it does again and again | Who checks it: a person or a tool? |
|---|---|
| (example) a file is saved | the guard, automatically |

## Connects to

- **needs** automatic checks.
- **if ignored, becomes** a boiled frog.[^map]

[^map]: Study notes, knowledge map: Scale
[^google-ch1]: Google ch. 1, lines 23–24 (TL;DR 5), 113–149 (policies; Churn Rule line 132; Beyoncé Rule line 142)
[^notes]: Study notes ("Moving things depend on who made it")
