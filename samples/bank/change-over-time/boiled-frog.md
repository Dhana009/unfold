---
type: Idea
title: Boiled frog
description: "Use when a cost or a failure could grow slowly with no single moment that warns you, such as build time creeping up or a check that silently stops running. Name the slow numbers, decide in advance what you will do when each one moves, and look at them on a schedule, because no alarm will come."
tags: [change-over-time, monitoring, slow-failure, silent-failure, drift, creeping-cost, metrics]
x-unfold-questions:
  - "What is a boiled frog problem in software?"
  - "Which slow numbers should a team watch on purpose?"
  - "How do we notice creeping build time before it gets expensive?"
  - "Our checker quietly stopped running weeks ago and no one noticed; how do we catch that next time?"
  - "Our checker has shown zero blocks for a month; is that good news, or a slow, silent failure nobody noticed?"
  - "What number would show that a check has quietly stopped working?"
  - "How would we know if an agent keeps calling a file one job when it really does several?"
  - "Sudden outage or slow decay: which one needs a number watched on purpose?"
  - "Why did nothing warn us while our phone storage slowly filled up?"
  - "Before we start tracking a number, what should we decide about what we will do when it changes?"
  - "How often should someone look at these slow numbers, and who should decide what to do?"
generated: { by: "claude-code/claude-opus-5-5", at: "2026-11-30T18:45:00Z" }
sources:
  - id: swe-ch1
    resource: https://abseil.io/resources/swe-book/html/ch01.html#scale_and_efficiency
    title: "Software Engineering at Google (Titus Winters, Tom Manshreck, Hyrum Wright; O'Reilly, 2020), ch. 1 by Titus Winters, What Is Software Engineering?: Scale and Efficiency. CC BY-NC-ND 4.0"
  - id: swe-ch1-tldr
    resource: https://abseil.io/resources/swe-book/html/ch01.html#tlsemicolondr
    title: "Software Engineering at Google (Titus Winters, Tom Manshreck, Hyrum Wright; O'Reilly, 2020), ch. 1 by Titus Winters, What Is Software Engineering?: TL;DRs 5, 6 and 10. CC BY-NC-ND 4.0"
  - id: study-notes
    resource: /references/study-notes/google-book-ch01.md
    title: "Author's study notes on ch. 1, own words: the section Notes written from memory"
  - id: study-notes-corrected
    resource: /references/study-notes/google-book-ch01.md
    title: "Author's study notes on ch. 1: the section Notes after correction"
  - id: card
    resource: /references/study-notes/google-book-ch01.md
    title: "The author's study card for Boiled frog, in the ch. 1 study notes: the section Study card: Boiled frog (everyday example, what it says, applied to the guard)"
  - id: taught
    resource: /references/study-notes/google-book-ch01.md
    title: "The takeaway when Boiled frog was taught, in the ch. 1 study notes: the section How it landed when taught (the teaching's words, not the author's)"
  - id: guard-size
    resource: /references/study-notes/one-job-guard-build-notes.md
    title: "Author's build notes for the one-job guard: the section The size decision"
  - id: guard-n5
    resource: /references/study-notes/one-job-guard-build-notes.md
    title: "Author's build notes for the one-job guard: the section Note 5: the boiled frog"
  - id: guard-n12
    resource: /references/study-notes/one-job-guard-build-notes.md
    title: "Author's build notes for the one-job guard: the section Note 12: goal, signal, metric for the guard"
  - id: gsm
    resource: /references/study-notes/goal-signal-metric.md
    title: "Author's study notes on ch. 7: the section Study card: Goal, signal, metric"
  - id: act
    resource: /references/study-notes/goal-signal-metric.md
    title: "Author's study notes on ch. 7: the section Study card: Act on the count"
  - id: scale-card
    resource: /references/study-notes/google-book-ch01.md
    title: "The author's study card for Scale, in the ch. 1 study notes: the section Study card: Scale (connects to)"
  - id: rvt-card
    resource: /references/study-notes/google-book-ch08.md
    title: "The author's study card for Rule vs tip, in the ch. 8 study notes: the section Study card: Rule vs tip (everyday example, what it says)"
  - id: guard-n6
    resource: /references/study-notes/one-job-guard-build-notes.md
    title: "Author's build notes for the one-job guard: the section Note 6: rule or tip"
  - id: guard-intro
    resource: /references/study-notes/one-job-guard-build-notes.md
    title: "Author's build notes for the one-job guard: the introduction (a guard they were building)"
  - id: guard-n17
    resource: /references/study-notes/one-job-guard-build-notes.md
    title: "Author's build notes for the one-job guard: the section What the guard does (note 17)"
---

**Everyday example:** your phone's storage fills by a few photos a day. No single day warns you. One morning the
camera won't open: storage full.[^card]

## Problem

Some costs and failures grow so slowly that no single moment raises an alarm; by the time anyone notices, the problem is
big and expensive.[^card] Our reasoning: each day looks like the one before, so nobody acts. The author's own note:
"Boiled frog problems, no single moment to warn us".[^study-notes]

*Software Engineering at Google* names three numbers that behave this way, because they "aren't actively monitored
and change at a slow pace": how long a full build takes, how long it takes to pull a fresh copy of the repository,
and how much it will cost to upgrade to a new language version. A build system or version control system whose cost
grows faster than the work can slow down until progress stalls, yet "it is far too easy for problems to worsen slowly
and never manifest as a singular moment of crisis."[^swe-ch1] The book's sixth summary point says the same: process
inefficiencies and other development tasks "tend to scale up slowly", so be careful about boiled-frog
problems.[^swe-ch1-tldr]

A check that silently stops running is the same problem in another form. Take a guard, a small program that checks
each file a coding agent saves and blocks a file that breaks a rule. The author's own slow risk: "If the guard itself
fails, and we don't know the guard, we are assuming the guard is fair passing".[^guard-n5] A broken guard shows zero
blocks, which looks perfect.[^card] Our reasoning: zero blocks looks exactly like a codebase that never breaks the
rule, so its silence looks like success.

## Solution

Do not wait for an alarm: none will come. Name the slow numbers on purpose and look at them
deliberately.[^study-notes-corrected] Step by step, as far as the sources go:

1. **List what could go wrong slowly and silently.** Our own advice: write one row for each in the worksheet below,
   and add your own, such as a check that could stop running. Start with the three numbers the book names (full build
   time, time to pull a fresh copy of the repository, cost of a language upgrade).[^swe-ch1]
2. **For each risk, choose the number that would show it, by going from goal to signal to metric.** Name the end
   result, then what you would see if it were met, then the number that stands for it, and look at the result rather
   than at the tool's own activity; that is the idea Goal, signal, metric.[^gsm]
   (Not yet in this bank.) For a check, this means counting whether it ran (the one-job guard's checks per day),
   not only what it blocked.[^guard-n12]
3. **Before you start counting, decide what you will do when each number moves.** Measure only when a decision will
   follow, and answer four questions first: what you expect, what you do if the data agrees, what you do if it
   disagrees, who decides and when; that is the idea Act on the count.[^act] (Not yet in this bank.)
4. **Look on a schedule.** The sources do not fix one schedule for every number. The examples they give are a weekly
   look (the fitness example times its climb each Sunday; the one-job guard's walk over every file runs weekly) and a
   daily count (the guard's checks per day).[^gsm] [^guard-n12] The "when" is part of the fourth question, so it
   belongs to whoever decides.[^act]
5. **Make watching them everyone's job.** The book's answer for these slow numbers is the whole organisation: "Only
   with an organization-wide awareness and commitment to scaling are you likely to keep on top of these
   issues."[^swe-ch1] For each number, name who decides and when they will look.[^act]
6. **When a number moves, do what you decided in step 3.** Change direction when the data changes, as the book's
   tenth summary point says: "Being data driven over time implies the need to change directions when the data changes
   (or when assumptions are dispelled)."[^swe-ch1-tldr] For the one-job guard, its checks per day falling to 0 while
   agents work means the guard is down.[^guard-n12] Our reasoning: the same holds for any count of something that
   should be running; a count that falls to 0 while people are working means the thing it counts has stopped, so treat
   it as broken, not as quiet.

**Worksheet: what could go wrong slowly and silently.** Fill one row per risk; the first rows are the book's
examples and the last is the study card's own example.[^swe-ch1] [^card]

| What could go wrong slowly and silently | The number that would show it | If it moves, we… | Who decides, and when we look |
|---|---|---|---|
| Builds get slower | time for a full build[^swe-ch1] | | |
| Getting the code gets slower | time to pull a fresh copy of the repository[^swe-ch1] | | |
| Upgrades get dearer | cost of moving to a new language version[^swe-ch1] | | |
| (example) the guard quietly stops working | guard checks per day falls to 0 while agents work[^guard-n12] | | |

## Why it works

The book's point is that these problems never show "a singular moment of crisis".[^swe-ch1] Our reasoning from it: a
sudden outage raises its own alarm and a slow decay never does, so the slow decay is the one that needs a number watched
on purpose; a slow trend contains no single event that anyone could notice, so only a deliberate, repeated look at a
number makes it visible. Small steps add up: in the takeaway when this idea was taught (the teaching's words, not the
author's), "nothing will warn you, so you have to look for slow growth on purpose", and test time that grows by one
minute a week is about an hour longer after a year.[^taught] Choosing each number from its goal keeps a broken tool from
looking like success (Goal, signal, metric)[^gsm], and deciding in advance what each number
will trigger makes the look worth doing (Act on the count).[^act] (Not yet in this bank.)

## Other options and limits

- **Wait until something breaks.** This fails by definition: a boiled-frog problem never shows "a singular moment of
  crisis", so the moment you wait for does not come.[^swe-ch1]
- **Count what a check blocks.** Misleading as a sign that the check works: a guard that checks each file a coding
  agent saves blocks nothing when it is broken, and zero blocks looks perfect.[^card] Count whether the check ran, and
  look at the result itself; choosing that number is
  Goal, signal, metric.[^gsm] [^guard-n12] (Not yet in this bank.)
- **Pick whatever number is easy to count, or measure everything just in case.** An easy number that does not show the
  goal is useless (Goal, signal, metric), and a number whose result would not change what you do
  is not worth taking (Act on the count).[^gsm] [^act] (Not yet in this bank.)
- **Limit of this idea:** it tells you to watch the slow numbers and to decide in advance what you will do, not what
  the right number, limit or schedule is; the sources leave the schedule to whoever decides.[^act] A limit set before
  there is data stays open to change: the one-job guard's 2,000-line limit stands only until monitoring gives data. In
  the author's words: "you have to monitor it, then only we can think about it taking a decision".[^guard-size]

## In practice: the one-job guard's slow, silent dangers

The one-job guard is a small program the author was building that checks each file a coding agent saves: each file
should do one job (the guard warns when a file has two) and stay under 2,000 lines (the guard blocks at 2,000 or
more).[^guard-intro] [^guard-n17] [^guard-size]

When the author studied this idea, the guard's rule for big files was to warn, not block: "if the file is having one
job, even it is big, we don't matter… if a file is doing multiple jobs, then we split it…" and "…we just warn it, we
don't block it."[^guard-n5] For size, that rule was later replaced by a hard limit, under 2,000 lines and blocked at 2,000 or
more; why a limit is a rule and not a tip is the idea Rule vs tip.[^guard-size] (Not yet in this bank.)

The author then found two dangers that grow slowly and silently: "If the guard itself fails, and we don't know the
guard, we are assuming the guard is fair passing", and "the agent assumes it is only one job" when a file does
several.[^guard-n5] A broken guard shows zero blocks, which looks perfect.[^card] The teaching agent's follow-up (not
the author's line) was to watch the slow numbers, such as checks and warnings per day.[^guard-n5]

So each danger got a number, chosen by going from goal to signal to metric: guard checks per day (0 while agents work
means the guard is down) catches the first; files whose job needs an "and", counted by a weekly walk over every file
that runs separately from the guard, catch the second (0 or falling).[^guard-n12] How those numbers were chosen is the idea Goal, signal, metric; what happens when the count of
blocks comes in is the idea Act on the count. (Not yet in this bank.)

## Related

- **Goal, signal, metric** catches a boiled frog: name the end result,
  then how you would see it, then the number that stands for it, and look at the result rather than at the
  tool.[^gsm]
  (Not yet in this bank.)
- **Act on the count** decides what each number is for: measure only when a
  decision will follow, and answer four questions first (what you expect, what you do if it agrees, what you do if it
  disagrees, who decides and when).[^act]
  (Not yet in this bank.)
- **Scale** feeds a boiled frog when it is ignored: every task done again and again must not grow with the
  number of people or changes, or its cost creeps up.[^scale-card] The book's fifth summary point: "Every task your
  organization has to do repeatedly should be scalable (linear or better) in terms of human input."[^swe-ch1-tldr]
  (Not yet in this bank.)
- **Rule vs tip** explains the size decision in the practice above: a rule is a
  strict "must" everyone follows; a tip is advice.[^rvt-card] The guard's limit, under 2,000 lines and blocked at 2,000
  or more, is a rule.[^guard-n6] [^guard-size] The earlier "warn, don't block" rule for size[^guard-size] treated the
  limit as advice (our reading).
  (Not yet in this bank.)
- **The one-job guard** is the worked example: the guard, its rules, and the numbers chosen to watch it.
  (Not yet in this bank.)

[^swe-ch1]: Software Engineering at Google, ch. 1, [Scale and Efficiency](https://abseil.io/resources/swe-book/html/ch01.html#scale_and_efficiency)
[^swe-ch1-tldr]: Software Engineering at Google, ch. 1, [TL;DRs](https://abseil.io/resources/swe-book/html/ch01.html#tlsemicolondr), points 5, 6 and 10
[^study-notes]: Author's study notes on ch. 1, [Notes written from memory](/references/study-notes/google-book-ch01.md#notes-written-from-memory)
[^study-notes-corrected]: Author's study notes on ch. 1, [Notes after correction](/references/study-notes/google-book-ch01.md#notes-after-correction)
[^card]: The author's study card for Boiled frog, in the ch. 1 study notes: [Study card: Boiled frog](/references/study-notes/google-book-ch01.md#study-card-boiled-frog)
[^taught]: The takeaway when it was taught (not the author's words), in the ch. 1 study notes: [How it landed when taught](/references/study-notes/google-book-ch01.md#how-it-landed-when-taught)
[^guard-size]: Author's build notes for the one-job guard, [The size decision](/references/study-notes/one-job-guard-build-notes.md#the-size-decision)
[^guard-n5]: Author's build notes for the one-job guard, [Note 5: the boiled frog](/references/study-notes/one-job-guard-build-notes.md#note-5-the-boiled-frog)
[^guard-n12]: Author's build notes for the one-job guard, [Note 12: goal, signal, metric for the guard](/references/study-notes/one-job-guard-build-notes.md#note-12-goal-signal-metric-for-the-guard)
[^gsm]: Author's study notes on ch. 7, [Study card: Goal, signal, metric](/references/study-notes/goal-signal-metric.md#study-card-goal-signal-metric)
[^act]: Author's study notes on ch. 7, [Study card: Act on the count](/references/study-notes/goal-signal-metric.md#study-card-act-on-the-count)
[^scale-card]: The author's study card for Scale, in the ch. 1 study notes: [Study card: Scale](/references/study-notes/google-book-ch01.md#study-card-scale)
[^rvt-card]: The author's study card for Rule vs tip, in the ch. 8 study notes: [Study card: Rule vs tip](/references/study-notes/google-book-ch08.md#study-card-rule-vs-tip)
[^guard-n6]: Author's build notes for the one-job guard, [Note 6: rule or tip](/references/study-notes/one-job-guard-build-notes.md#note-6-rule-or-tip)
[^guard-intro]: Author's build notes for the one-job guard, [the introduction](/references/study-notes/one-job-guard-build-notes.md#study-notes-build-notes-for-the-one-job-guard)
[^guard-n17]: Author's build notes for the one-job guard, [What the guard does (note 17)](/references/study-notes/one-job-guard-build-notes.md#what-the-guard-does-note-17)
