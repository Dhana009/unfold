---
type: Reference
title: "Study notes: Software Engineering at Google, ch. 1, 11 and 18"
description: "Use when checking the lines that the ideas Boiled frog, Hyrum's Law, Scale, Long-lived code, Able to change, Never break, One job and Front door cite from the author's study notes on ch. 1, 11 and 18 and on module design. A cleaned excerpt: only the author's own lines on these ideas, with the study card of each, and the cards of the ideas they link to (front door, able to change, never break, low coupling, tests let code change, a good test, label)."
tags: [study-notes, boiled-frog, hyrums-law, scale, long-lived-code, able-to-change, never-break, one-job, front-door, software-engineering-at-google]
generated: { by: "claude-code/claude-opus-5-5", at: "2026-11-30T19:30:00Z" }
sources:
  - id: swe-ch1
    resource: https://abseil.io/resources/swe-book/html/ch01.html#scale_and_efficiency
    title: "Software Engineering at Google (Titus Winters, Tom Manshreck, Hyrum Wright; O'Reilly, 2020), ch. 1 by Titus Winters: Scale and Efficiency. CC BY-NC-ND 4.0"
  - id: swe-ch1-hyrum
    resource: https://abseil.io/resources/swe-book/html/ch01.html#hyrumapostrophes_law
    title: "Software Engineering at Google (Titus Winters, Tom Manshreck, Hyrum Wright; O'Reilly, 2020), ch. 1 by Titus Winters: Hyrum's Law. CC BY-NC-ND 4.0"
  - id: swe-ch18
    resource: https://abseil.io/resources/swe-book/html/ch18.html
    title: "Software Engineering at Google (Titus Winters, Tom Manshreck, Hyrum Wright; O'Reilly, 2020), ch. 18 by Erik Kuefler, Build Systems and Build Philosophy (the front door card). CC BY-NC-ND 4.0"
  - id: swe-ch1-policies
    resource: https://abseil.io/resources/swe-book/html/ch01.html#policies_that_donapostrophet_scale
    title: "Software Engineering at Google (Titus Winters, Tom Manshreck, Hyrum Wright; O'Reilly, 2020), ch. 1 by Titus Winters: Policies That Don't Scale and Policies That Scale Well (the scale card). CC BY-NC-ND 4.0"
  - id: swe-ch11
    resource: https://abseil.io/resources/swe-book/html/ch11.html
    title: "Software Engineering at Google (Titus Winters, Tom Manshreck, Hyrum Wright; O'Reilly, 2020), ch. 11 by Adam Bender, Testing Overview (the never break card). CC BY-NC-ND 4.0"
  - id: swe-ch18-modules
    resource: https://abseil.io/resources/swe-book/html/ch18.html#dealing_with_modules_and_dependencies
    title: "Software Engineering at Google (Titus Winters, Tom Manshreck, Hyrum Wright; O'Reilly, 2020), ch. 18 by Erik Kuefler, Build Systems and Build Philosophy: Dealing with Modules and Dependencies (the notes on ch. 18, the one job and front door cards). CC BY-NC-ND 4.0"
  - id: ousterhout
    resource: https://web.stanford.edu/~ouster/cgi-bin/cs190-winter18/lecture.php?topic=modularDesign
    title: "John Ousterhout, Stanford CS 190 (Winter 2018) lecture notes, Modular Design (the one job and front door cards)"
  - id: parnas
    resource: https://cse.sc.edu/~mgv/csce330f24/ParnasCriteria.pdf
    title: "D. L. Parnas, On the Criteria To Be Used in Decomposing Systems into Modules, Communications of the ACM, 1972 (the one job and front door cards)"
  - id: private-notes
    resource: the author's own study notes on the book (not published; this file is the excerpt)
    title: Author's study notes on ch. 1
---

# Study notes: Software Engineering at Google, ch. 1

The author studied chapter 1 of *Software Engineering at Google*, free online at
[abseil.io](https://abseil.io/resources/swe-book/html/ch01.html) under CC BY-NC-ND 4.0, and wrote notes in their own
words. Only the lines about the boiled frog, Hyrum's Law and scale are published here, with what the cards of the ideas
the Hyrum's Law and Scale cards link to say; and, from later study (ch. 11 and 18, and reading on module design), the
cards for long-lived code, able to change, never break, one job and front door, with the author's lines they use. The book's own words are not copied; read the chapter for them.

## Notes written from memory

- "Whatever codes does people will rely on it, so only show what they want"
- "Boiled frog problems, no single moment to warn us"
- "Moving things depend on who made it"
- "Programming vs software engineering"
- "Short lived vs long lived code ( how careful you design it, — paper plate vs steel plate)"
- "Changes occurs in the system, adaptability"

## Notes after correction

- Boiled-frog problems grow slowly; no single moment warns us, so watch the slow numbers on purpose.

## Study card: Boiled frog

- **Everyday example:** your phone's storage fills a few photos a day. No single day warns you. One morning the camera
  won't open: storage full.
- **What it says:** some problems grow so slowly that no single moment raises an alarm; by the time you notice, they
  are big and expensive. So you watch the slow numbers on purpose.
- **Applied to the one-job guard:** the author found two slow, silent dangers: the guard itself failing unnoticed, and
  the agent taking a file for one job when it does several. (The author's words are in the build notes, note 5.) A
  broken guard shows zero blocks, which looks perfect.

## How it landed when taught

- "Nothing will warn you, so you have to look for slow growth on purpose." Example: test time that grows by one minute
  a week is about an hour longer after a year.

## Study card: Hyrum's Law

The author's study card for the first group of ideas in their knowledge map (code that has to live for years), checked
2026-11-17.

- **Everyday example:** a shop gives a free carry bag with every purchase. It was never promised. Customers stop
  bringing bags; the day the shop stops, people are angry, though nothing promised was broken.
- **What it says:** with enough users, people rely on everything your code does, not only what you promised. So any
  behaviour they can see becomes hard to change later. Show only what users need and keep the rest hidden.
- **Applied to the one-job guard:** what the guard shows when it blocks is its message. If an agent or another add-on
  learns to look for those words, rewording them breaks it. (The decision is in the build notes, note 3.)
- **Worksheet question:**

| What it shows its users | Will someone rely on it? | So we keep fixed… |
|---|---|---|
| (example) the block message | yes, agents read it | its wording |

- **Connects to:** it is why the front door is kept small. It limits able to change. (What each linked idea says is
  below, from the author's study card for it.)

## The ideas the Hyrum's Law card links to

The author keeps one study card per idea in their knowledge map. The Hyrum's Law card links to two ideas that have no
note of their own here yet; what each of those two cards says is copied here, in the cards' own words.

- **Front door** (a card from the book's ch. 18 and the author's design reading): others use a part only through one
  small door. Everything else stays private, so the inside can change freely. Whatever shows at the door, people will
  rely on, so keep the door small (Hyrum's Law).
- **Able to change** (a card from the book's ch. 1): over its life, everything around your code changes: the tools it
  uses, the technology, what people need from it. Code is sustainable when you are able to edit it so it works again
  after such a change, without breaking everything, at a fair cost. It is about being able to, not a duty to change:
  you may choose not to. It is limited by Hyrum's Law: what others rely on is hard to change.

## Study card: Scale

The author's study card for the first group of ideas in their knowledge map (code that has to live for years), checked
2026-11-17.

- **Everyday example:** a teacher checks homework by hand. 30 students is fine; 3,000 and she never sleeps. Give each
  student an answer key to check first, and her work stays the same however many join.
- **What it says:** any task done again and again must not grow with the number of people or changes. If human effort
  grows as fast as the work, it breaks one day; a rule or a tool that does the checking scales. Two of Google's
  policies:
  - **The Churn Rule** (the author's note: "Moving things depend on who made it"): the team that changes something
    shared does the work of moving everyone over, instead of every user team doing it badly alone.
  - **The Beyoncé Rule:** "If you liked it, you should have put a test on it"; a change that breaks something untested
    is not the changer's fault (the never break card, below).
- **Applied to the one-job guard:** the guard checks every save automatically. It must not ask an AI "still one job?"
  on every save either, since that cost grows with the work too; when it asks is an open decision for the build. The
  answer of an earlier rule of the author's: about 500 lines was the alarm that decides when to ask, so small files pass
  without asking. (The author's words are in the build notes, note 4.)
- **Worksheet question:**

| What it does again and again | Who checks it: a person or a tool? |
|---|---|
| (example) a file is saved | the guard, automatically |

- **Connects to:** it needs automatic checks. If ignored, it becomes a boiled frog.

## The idea the Scale card links to

The Scale card links to one idea that has no note of its own here yet; what that card says is copied here, in the
card's own words.

- **Never break** (a card from the book's ch. 11 and ch. 1): insure what you cannot afford to lose. The Beyoncé Rule:
  "If you liked it, you should have put a test on it." Anything you don't want broken needs a test; if someone's change
  breaks something that had no test, it is not their fault. Coverage misleads: a line that ran is not a result that was
  checked. It is a policy that makes scale work.

## Study card: Long-lived code

The author's study card for the first group of ideas in their knowledge map (code that has to live for years), checked
2026-11-17.

- **Everyday example:** paper plates for a one-day party; nobody cares if they last. A steel plate you will use for 20
  years: you choose it carefully, because it must survive years of washing and new kinds of food.
- **What it says:** programming is writing code that works today. Software engineering is programming plus keeping
  that code working as things change, for as long as it is used. Google's line: "Software engineering is programming
  integrated over time." How long code lives varies by a factor of about 100,000, from minutes to decades, so first
  ask: how long will this code live? A one-off script is a paper plate. Code others depend on for years is a steel
  plate and needs more care. If you don't know, treat it as long-lived.
- **Applied to the one-job guard:** the guard is a steel plate; the author called it a steel door. So it is checked
  while it is built, not after. (The author's words are in the build notes, note 1.)
- **Worksheet question:**

| The feature | Paper or steel? | So, while building, we must… |
|---|---|---|
| (example) the guard | steel | check it while we build it, not after |

- **Connects to:** it needs able to change: a long life means many changes around it.

## Study card: Able to change

The author's study card for the first group of ideas in their knowledge map (code that has to live for years), checked
2026-11-17.

- **Everyday example:** your phone gets a new Android version every year. A banking app the bank can still update keeps
  working; an app nobody can update starts crashing after a few updates.
- **What it says:** over its life, everything around your code changes: the tools it uses, the technology, what people
  need from it. Code is sustainable when you are able to edit it so it works again after such a change, without
  breaking everything, at a fair cost. It is about being able to, not a duty to change: you may choose not to. Two
  parts: something outside changes; you edit your code to follow, and it still works.
- **Applied to the one-job guard:** things around the guard that can change: Claude Code (how it tells the guard a
  file is about to be saved) and the rule itself. How: only the "listen" step knows Claude Code (low coupling). (The
  author's words are in the build notes, note 2.)
- **Worksheet question:**

| What may change around it within a year | The one part that would change |
|---|---|
| (example) Claude Code's save message | the guard's "listen" step |

- **Connects to:** it is made possible by low coupling. It is protected by tests (tests let code change). It is limited
  by Hyrum's Law: what others rely on is hard to change.

## Notes on ch. 11, written from memory

The author also studied chapter 11 of the book, Testing Overview, free online at
[abseil.io](https://abseil.io/resources/swe-book/html/ch11.html) under CC BY-NC-ND 4.0. Only these lines are published.

- "Automated tests enables software changes sustainable to changes confidently"
- "Test everything you don't want to be break"

## Study card: Never break

The author's study card for the fourth group of ideas in their knowledge map (catching problems early), checked
2026-11-17, from the book's ch. 11 and ch. 1.

- **Everyday example:** insure what you cannot afford to lose.
- **What it says:** the Beyoncé Rule: "If you liked it, you should have put a test on it." Anything you don't want
  broken needs a test; if someone's change breaks something that had no test, it is not their fault. Coverage misleads:
  a line that ran is not a result that was checked.
- **Applied to the one-job guard:** the author's three never-break items: one job per file, never 2,000 lines or more,
  and the guard always working. Each gets small, automatic tests. (The author's words are in the build notes, note 10.)
- **Worksheet question:**

| What must never break | Its test |
|---|---|
| (example) a file of 2,000+ lines is never saved | a small test: a 2,000-line file → the guard blocks |

- **Connects to:** each item is written as a good test. It is a policy that makes scale work.

## Notes on ch. 18, written from memory

The author also studied the section "Dealing with Modules and Dependencies" of chapter 18, Build Systems and Build
Philosophy, free online at [abseil.io](https://abseil.io/resources/swe-book/html/ch18.html) under CC BY-NC-ND 4.0, and
read on module design (John Ousterhout's Stanford CS190 notes, Parnas 1972). Only these lines are published.

- "Modularity design ( the code is split into small units each doing one job )"
  - "Low coupling ( how one unit depends on other ) -> modules"
  - "High cohension ( how well things inside one unit belong together ) -> dependencies"
  - "One folder = one unit = one label"
  - "Minizing the visibility of the access to the unit, we will provide one public unit to access the things it is
    allowed to use"

## Notes on ch. 18, after correction

- Modularity design (code split into small units, each doing one job).
- Low coupling: each unit depends on few others (the dependencies between units: few and listed).
- High cohesion: what's inside one unit belongs together.
- One folder = one unit = one label (the label lists what the unit uses).
- Minimize visibility: one public front door per folder (`__init__.py`); the rest stays private.

## Study card: One job

The author's study card for the second group of ideas in their knowledge map (one job and boundaries), checked
2026-11-17, from the book's ch. 18, 9, 10 and 12, Parnas and Ousterhout.

- **Everyday example:** a kitchen drawer holds spoons, forks and knives: one job, eating. Put a screwdriver in it, and
  you search past it every time you want a spoon. Tea and toast made by two people is a good split; three people making
  one cup of tea is a bad one.
- **What it says:** a part does one job, and everything inside it belongs together. That is called high cohesion.
  Split a part only when it does two jobs. Do not split it just to make it small: every extra part is one more door to
  learn. Ousterhout calls the opposite mistake classitis, and says size matters less than people think.
- **The "and" test:** say the part's job in one sentence. An "and" between two unrelated jobs means two jobs. Google
  uses the same test on test names: an "and" in a name is a warning.
- **Where it shows up:**

| Thing | One job means | Source |
|---|---|---|
| A file or unit | it does one job | Google ch. 18 |
| A PR | every line serves its first line's task | Google ch. 9 |
| A document | one purpose | Google ch. 10 |
| A test | one behaviour | Google ch. 12 |
| A module | one secret: one decision likely to change | Parnas |

- **Applied to the one-job guard:** the guard checks every saved file for one job, with the "and" test, and blocks any
  file of 2,000 lines or more. The guard's own code passes the same test: "checks each file the agent saves" is its one
  job; the weekly report is another job, so it is a separate unit, the weekly walk. (The author's words are in the
  build notes, notes 16 and 17.)
- **The author's own rule, quoted on the card:** "it's not 500 lines… it's about doing one job".
- **Worksheet question:** write each part's job in one sentence. Which sentence has an "and"?

| Part | Its job, in one sentence | An "and"? |
|---|---|---|
| (example) the guard | checks each file the agent saves | no |

- **Connects to:** it makes low coupling possible: a part with one job has fewer reasons to touch other parts. It is
  reached through a front door.

## How one job landed when taught

- Splitting first missed, then landed with breakfast: tea and toast made by two people is a good split; three people
  making one cup of tea is a bad one. The author's earlier 500-line file rule was set against "split by secret, not
  size".

## Study card: Front door

The author's study card for the second group of ideas in their knowledge map (one job and boundaries), checked
2026-11-17, from the book's ch. 18, Ousterhout, Parnas, the Mercurial chapter of *The Architecture of Open Source
Applications* and *Cosmic Python*.

- **Everyday example:** a shop. You buy at the counter and never walk into the storeroom. A car gives you a steering
  wheel and pedals, not the engine.
- **What it says:** others use a part only through one small door. Everything else stays private, so the inside can
  change freely. A small door over a lot of work is a deep module (Ousterhout); a big door over little work is
  shallow. Behind the door, hide each decision that is likely to change: one module, one secret (Parnas). Whatever
  shows at the door, people will rely on, so keep the door small (Hyrum's Law).
- **Applied to the one-job guard:** `guard/` has one front door, `check(file)`, which answers allow, warn or block;
  listen, count, ask and answer stay inside. `weekly_walk/` has its own door, `walk(project)`. A new add-on that wants
  to know if a file is too long calls `check(file)`, never the count step. The author made the link to design. (The author's words are in the build notes, note 18.)
- **Worksheet question:** for each part: what is its front door, and what stays inside?

| Part | Front door | Stays inside |
|---|---|---|
| (example) the guard | `check(file)` → allow, warn or block | listen, count, ask, answer |

- **Connects to:** it keeps low coupling true: nobody reaches inside. It is listed in the label of every part that
  uses it. It is relied on (Hyrum's Law): what shows at the door becomes a promise.

## The ideas these cards link to

The Long-lived code, Able to change, Never break, One job and Front door cards link to ideas that have no note of their
own here yet; what each of those cards says is copied here, in the cards' own words.

- **Low coupling** (a card from the book's ch. 18): coupling is how much one part breaks when another part changes.
  Keep it low: each part depends on few others, and they are listed. A part uses another only through its front door,
  never its inside. The direction matters too: if A uses B, a change to B reaches A's tests as well; a change to A
  reaches only A's.
- **Tests let code change** (a card from the book's ch. 11): tests give the confidence to change code. Google's web
  server had no automated tests; releases carried bugs and engineers were afraid to change it. Once tests were required
  for every change, emergency fixes fell by about half while changes got faster.
- **A good test** (a card from the book's ch. 12): a test changes only when the behaviour it checks changes; it calls
  the code through its public front door, checks the result, not the steps taken, and is readable at a glance: one test
  per behaviour, its name says the behaviour, no logic in it, and a failure reads like a bug report.
- **Label** (a card from the book's ch. 18): each part lists what it uses from outside itself. If A uses C, A lists C
  itself, even when B already lists it; otherwise A breaks the day B drops C.
