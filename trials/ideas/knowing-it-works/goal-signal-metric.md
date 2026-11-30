---
type: Idea
title: "Goal → signal → metric"
description: "Use when choosing what to count to know whether something works. Go in order: the goal (no number), the signal (how you would know), then the metric that stands in for the signal; look at the result, not the tool's own activity."
tags: [measurement, gsm, metrics, productivity]
x-unfold-questions:
  - "How do I go from a goal to a signal to a metric?"
  - "I need a number that shows whether our guard actually works; where do I start?"
  - "Our dashboard shows zero blocks every day, but files still grow too big; what are we counting wrong?"
  - "Should we count how many times the tool acted, or look at the result itself?"
  - "What is Google's GSM framework for measuring productivity?"
  - "Why is lines of code a poor number for engineering output?"
  - "Before choosing a number to track, what must I write down first?"
  - "How would I know I got fitter, and what would I time each week?"
  - "A sleeping security guard stops nobody and the record looks perfect; how should we check instead?"
  - "Is an easy-to-count number useful if it doesn't show what we want?"
generated: { by: "claude-code/claude-opus-5-5", at: "2026-11-30T15:30:00Z" }
sources:
  - id: map
    resource: study notes, not published: knowledge-map/knowing-it-works/goal-signal-metric.md
    title: "Study notes, knowledge map: Goal → signal → metric"
  - id: google-ch7
    resource: study notes, not published: google-book/raw-notes/ch07-measuring-productivity.md
    title: "Google ch. 7, lines 33–40"
  - id: notes
    resource: study notes, not published: google-book/my-notes-and-review/my-notes-before-relearning.md
    title: "Study notes (\"Pick what to count\")"
x-unfold-trial-role: planted
---

**Everyday example:** goal: get fit. Signal: you can climb three floors without panting. Metric: seconds to climb three
floors, timed each Sunday. A mall's guard: you don't know no thief got in by counting whom the guard stopped (a sleeping
guard stops nobody and that looks perfect); you check the shops for missing stock.[^map]

## What it says

Go in order, never from the number backwards. **Goal:** the end result, with no number in it. **Signal:** how you'd know
you got there. **Metric:** the number you can count, standing in for the signal. Google: "lines of code won't do"; an easy
number that doesn't show the goal is useless. Look at the result itself, not at the tool's own activity.[^map][^google-ch7][^notes]

## Applied: the one-job guard

The signal took three tries; it landed with "check the shops, not the guard", and the agent filled the table below.[^map]

| | The guard |
|---|---|
| Goal | files stay one job, under 2,000 lines |
| Signal | a weekly walk over every file, separate from the guard, finds every file under the limit and every job sayable without "and" |
| Metric | files at 2,000+ lines (0) · files whose job needs an "and" (0 or falling) · guard checks per day (0 while agents work = the guard is down) |

Why "blocks" is a bad metric, the author: "the blocker can also fail to do it… when this number increases, which tells that the
blocker is not acting or somewhere there is a gap in the system". The author's build note 12.

## Worksheet question

| Goal | Signal (look at the result) | Metric |
|---|---|---|
| (example) see the table above | | |

## Connects to

- **catches the** boiled frog; **then check the** balance.[^map]

[^map]: Study notes, knowledge map: Goal → signal → metric
[^google-ch7]: Google ch. 7, lines 33–40
[^notes]: Study notes ("Pick what to count")
