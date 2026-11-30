---
type: Reference
title: "Study notes: goal, signal, metric"
description: "Use when checking what the ideas Boiled frog, Goal, signal, metric, Act on the count and Balance cite about choosing what to count, deciding what to do with it, and watching the other sides. A cleaned excerpt of the author's study notes on Software Engineering at Google, ch. 7: measure only when the result is actionable, answer four questions first, go from goal to signal to metric, look at the result, not the tool, and watch the five QUANTS sides together, with each study card and what the ideas they link to (balance, ask people) say on their own cards."
tags: [study-notes, goal-signal-metric, act-on-the-count, balance, quants, metrics, software-engineering-at-google]
generated: { by: "claude-code/claude-opus-5-5", at: "2026-11-30T19:30:00Z" }
sources:
  - id: swe-ch7
    resource: https://abseil.io/resources/swe-book/html/ch07.html
    title: "Software Engineering at Google (Titus Winters, Tom Manshreck, Hyrum Wright; O'Reilly, 2020), ch. 7 by Ciera Jaspan, Measuring Engineering Productivity. CC BY-NC-ND 4.0"
  - id: private-notes
    resource: the author's own study notes on the book (not published; this file is the excerpt)
    title: Author's study notes on ch. 7
---

# Study notes: goal, signal, metric

The author studied chapter 7 of *Software Engineering at Google*, free online at
[abseil.io](https://abseil.io/resources/swe-book/html/ch07.html) under CC BY-NC-ND 4.0, and wrote notes in their own
words. Only the lines about deciding whether to count, and choosing what to count, are published here, with what the
card of the idea the Goal, signal, metric card links to says. The book's own words are not copied; read the chapter's
sections "Triage: Is It Even Worth Measuring?" and "Selecting Meaningful Metrics with Goals and Signals" for them.

## Notes after correction

- Before you measure the productivity ask the results are actionable (will do something with the results):
  - What result are you expecting and why
  - If yes what action you do
  - If no what action you do
  - And when you are taking that action
- Pick what to count, in this order: goal (the desired end result) → signal (what you'd see if it's achieved) →
  metric (the number you can measure). Never start from the number (lines of code won't do).

## Summary when relearned

- Go from goal → signal → metric, and look at the result, not at the tool's own activity (check the shops, not the
  guard).

## Study card: Goal, signal, metric

- **Everyday example:** goal: get fit. Signal: you can climb three floors without panting. Metric: seconds to climb
  three floors, timed each Sunday. A mall's guard: you don't know no thief got in by counting whom the guard stopped (a
  sleeping guard stops nobody and that looks perfect); you check the shops for missing stock.
- **What it says:** go in order, never from the number backwards. Goal: the end result, with no number in it. Signal:
  how you'd know you got there. Metric: the number you can count, standing in for the signal. Look at the result
  itself, not at the tool's own activity.
- **Applied to the one-job guard:** the signal took three tries; it landed with "check the shops, not the guard", and
  the teaching agent filled the table. Goal: files stay one job, under 2,000 lines. Signal: a weekly walk over every
  file, separate from the guard, finds every file under the limit and every job sayable without "and". Metric: files at
  2,000+ lines (0); files whose job needs an "and" (0 or falling); guard checks per day (0 while agents work means the
  guard is down). (The author's words on why blocks are a bad metric are in the build notes, note 12.)
- **Worksheet question:**

| Goal | Signal (look at the result) | Metric |
|---|---|---|
| (example) see the guard above | | |

- **Connects to:** it catches the boiled frog; then check the balance. (What balance says is below, from the author's
  study card for it.)

## Study card: Act on the count

- **Everyday example:** weighing yourself every morning is wasted if no number would ever change what you eat.
- **What it says:** measure only when a concrete decision will be made from the result. Before measuring, answer four
  questions: (1) what result do you expect, and why? (2) if the data agrees, what will you do? (3) if it disagrees,
  what will you do? (4) who decides, and when? Google promised in advance to end its slow readability reviews if the
  data showed no gain. If you would do the same either way, don't measure; that's OK.
- **Applied to the one-job guard:** count the guard's refusals and why; if the agent keeps doing the same thing, it
  should be told. The author decides and the agent acts. When the count is looked at is not set yet. (The author's
  words are in the build notes, note 11.)
- **Worksheet question:**

| What we'd count | Expect | If yes, we… | If no, we… | Who decides, when |
|---|---|---|---|---|
| (example) the guard's refusals | few | fix it ("if dat agress we will fix it") | change the approach or remove it | the author; when: open |

- **Connects to:** then pick the goal, signal and metric.

## The idea the Goal, signal, metric card links to

The Goal, signal, metric card links to one idea that has no note of its own here yet; what that card says is copied
here, in the card's own words.

- **Balance** (a card from the book's ch. 7): when you push one number up, check that another didn't quietly go down.
  Google's five sides to watch together (QUANTS): quality of the code, attention (flow, deep focus), intellectual
  complexity (cognitive load), tempo and velocity (speed), and satisfaction (how happy people are). The courier who
  pushes for faster deliveries sees delivery time drop and broken parcels rise, because drivers rush.

## Notes written from memory: QUANTS

- "Quants"
  - "Quality of the code"
  - "Attention ( flow state)"
  - "Cogitive load"
  - "Tempo and velocity"
  - "safistication"
  - "For example readability has parts like - quality, speed, cognitive load, satisfaction"
  - "We have to make sure if one goes up the others are not going down, balancing is imp"

## Study card: Balance

- **Everyday example:** a courier pushes for faster deliveries; delivery time drops, and broken parcels rise because
  drivers rush. Watching one number hid the damage.
- **What it says:** when you push one number up, check that another didn't quietly go down. Google's five sides to
  watch together (QUANTS): quality of the code · attention (flow, deep focus) · intellectual complexity (cognitive
  load) · tempo and velocity (speed) · satisfaction (how happy people are; the author's note says "safistication").
  Example: readability has parts like quality, speed, cognitive load and satisfaction.
- **Applied to the one-job guard:** pushing for small, one-job files could make things worse: the code quality, the
  mental load and focus, because many small things must be held in the head at one time. So the weekly walk also
  watches for many tiny files holding half a job each: split only when there are two jobs. (The author's words are in
  the build notes, note 13.)
- **Worksheet question:**

| We push this up | What could quietly get worse | How we'd see it |
|---|---|---|
| (example) small, one-job files | mental load: too many tiny files | the weekly walk counts tiny files |

- **Connects to:** numbers miss things, so also ask people. It ties to one job: split by job, not size.

## The ideas the Balance card links to

The Balance card links to one idea that has no note of its own here yet; what that card says is copied here, in the
card's own words.

- **Ask people** (a card from the book's ch. 7): asking people is a measure too: numbers give scale, but no context or
  story. Use both; if they disagree, suspect the number first.
