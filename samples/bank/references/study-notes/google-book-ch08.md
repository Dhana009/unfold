---
type: Reference
title: "Study notes: Software Engineering at Google, ch. 8 and 23"
description: "Use when checking what the ideas Automatic checks, Rule vs tip, Pull its weight, Three kinds of rule and The CI ladder cite from the author's study notes on ch. 8 and 23. A cleaned excerpt: the author's lines on what rules are for, what becomes a rule, the three kinds of rule, making rules automatic to follow and CI, with the study card of each idea, and what the ideas they link to (scale, the CI ladder, pull its weight, small PRs, clear failures, low coupling) say on their own cards."
tags: [study-notes, automatic-checks, rule-vs-tip, pull-its-weight, three-kinds-of-rule, ci-ladder, static-analysis, rules, guidance, software-engineering-at-google]
generated: { by: "claude-code/claude-opus-5-5", at: "2026-11-30T19:30:00Z" }
sources:
  - id: swe-ch8
    resource: https://abseil.io/resources/swe-book/html/ch08.html#applying_the_rules
    title: "Software Engineering at Google (Titus Winters, Tom Manshreck, Hyrum Wright; O'Reilly, 2020), ch. 8 by Shaindel Schwartz, Style Guides and Rules: Applying the Rules. CC BY-NC-ND 4.0"
  - id: swe-ch8-rules
    resource: https://abseil.io/resources/swe-book/html/ch08.html#style_guides_and_rules
    title: "Software Engineering at Google (Titus Winters, Tom Manshreck, Hyrum Wright; O'Reilly, 2020), ch. 8 by Shaindel Schwartz, Style Guides and Rules: the chapter's opening (rules and guidance), Why Have Rules?, Creating the Rules and Guidance (the rule vs tip and pull its weight cards). CC BY-NC-ND 4.0"
  - id: swe-ch1
    resource: https://abseil.io/resources/swe-book/html/ch01.html
    title: "Software Engineering at Google (Titus Winters, Tom Manshreck, Hyrum Wright; O'Reilly, 2020), ch. 1 by Titus Winters, What Is Software Engineering? (the scale card). CC BY-NC-ND 4.0"
  - id: swe-ch23
    resource: https://abseil.io/resources/swe-book/html/ch23.html
    title: "Software Engineering at Google (Titus Winters, Tom Manshreck, Hyrum Wright; O'Reilly, 2020), ch. 23 by Rachel Tannenbaum, Continuous Integration (the CI ladder card). CC BY-NC-ND 4.0"
  - id: private-notes
    resource: the author's own study notes on the book (not published; this file is the excerpt)
    title: Author's study notes on ch. 8
---

# Study notes: Software Engineering at Google, ch. 8

The author studied chapter 8 of *Software Engineering at Google*, free online at
[abseil.io](https://abseil.io/resources/swe-book/html/ch08.html) under CC BY-NC-ND 4.0, and wrote notes in their own
words. Only the lines about what rules are for, what becomes a rule, the kinds of rule and checking rules automatically
(and, from chapter 23, continuous integration) are published here, with what the cards of the ideas the Automatic checks and Rule vs tip cards link to say. The book's
own words are not copied; read the chapter for them.

## Notes written from memory

- "Purpose of having rules is to encourage  good behaviors and discourage bad behaviors. Rule is strict and guidance is
  good to have."
  - "A rule will earn it place only when it helps the code is still working as the team and the time passes.
    (Resilience)"
- "We can make somethings as a rule only when the cost of it applies everywhere like remember it and using it is must or
  mandatory, remaining all stays as a tip"
- "Reasons behind the rules are being captured when the reason changes the rules must change"
- "What becomes a rule:"
  - "Pull its weight( not everything becomes a style guide). Whats the necessity of this rule? Why it exits? What's it
    solves? If nothing then it is extra weight to remember"
  - "Optimize it for the readers than the writers, because we read often the writing. Say your intent out."
  - "Decide based on what already exists around you, even it is not technically good one, ( be consistent)"
  - "Avoid the surprising code, if a feature make it hard to see what it makes, make it a rule"
  - "Allow practical exceptions where is there is clear gain, we must plan for the exceptions too"
- "Three types of rules"
  - "Avoid danger ( if this breaks the program itself, not just ugly code reading ). list=[] , none"
  - "Best practices ( if this breaks the program runs but readability breaks to next one)"
  - "Build consistency ( stop arguing)"
- "Make it automatic to follow ( static analysis - without running the code( linter and type checkers)"
  - "Formatter ( kind 3)"
  - "Linter ( kind 1 and 2)"
  - "Import sorter"
  - "Type checkers"

## How it landed when taught

- Kind 1 against kind 2: the program breaks (a mutable default argument, `def f(x=[])`) against only harder to read
  (docstrings, names).
- The Python tools for each kind were taught from the tools' own pages, not from the book.

## Study card: Automatic checks

The author's study card for the third group of ideas in their knowledge map (rules and checks), checked 2026-11-17.

- **Everyday example:** a speed-limit sign alone, and people speed; a speed camera, and nearly everyone slows down. A
  spell-checker underlines the mistake and you fix it; auto-correct changes the word for you.
- **What it says:** a rule people must remember gets forgotten; a rule a tool checks is followed every time. These
  tools check code without running it (static analysis). The four, and the kind of rule each serves:

| Tool | Like | Does | Rule kind |
|---|---|---|---|
| Formatter (Ruff format, Black) | auto-correct | rewrites the layout | 3, consistency |
| Linter (Ruff, pylint) | spell-checker | flags bad patterns, e.g. `def f(x=[])` | 1 and 2, danger and best practice |
| Import sorter (isort, Ruff) | auto-correct | orders the imports | 3, consistency |
| Type checker (mypy, pyright) | spell-checker | checks types without running code | 1, danger |

- **Applied to the one-job guard:** the guard is a spell-checker: it points out the problem; it does not fix the file.
  (The author's words are in the build notes, note 9.)
- **Worksheet question:**

| Check | Spell-checker or auto-correct? | Who fixes the problem? |
|---|---|---|
| (example) the guard | spell-checker | the agent |

- **Connects to:** it is how scale is reached for rules. It runs on the CI ladder. (What each linked idea says is below,
  from the author's study card for it.)

## The ideas the Automatic checks card links to

The author keeps one study card per idea in their knowledge map. The Automatic checks card links to two ideas that
have no note of their own here yet; what each of those two cards says is copied here, in the cards' own words.

- **Scale** (a card from the book's ch. 1): any task done again and again must not grow with the number of people or
  changes. If human effort grows as fast as the work, it breaks one day; a rule or a tool that does the checking
  scales.
- **The CI ladder** (a card from the book's ch. 23): CI (continuous integration): a machine checks every change as
  early as possible, because a bug costs more the later it is caught. The ladder: your own machine, before merge
  (presubmit), after merge (post-submit), release, live.

## Study card: Rule vs tip

The author's study card for the third group of ideas in their knowledge map (rules and checks), checked 2026-11-17.

- **Everyday example:** "stop at a red light" is a rule: everyone, everywhere, no exceptions, and you are stopped if you
  break it. "Keep a safe distance" is a tip: good advice, nobody blocks you.
- **What it says:** rules exist to encourage good behaviour and discourage bad behaviour. Google: "Rules are laws";
  guidance is the "shoulds". Something becomes a rule only when its cost applies everywhere, so everyone must remember
  and follow it; the rest stays a tip. A rule earns its place when it keeps the code working as the team and time grow
  (the author's word: resilience). Every rule costs something: people must remember it.
- **Applied to the one-job guard:** two rules, a file under 2,000 lines and one job per file; one tip, split only when a
  file does more than one job. (The author's words and the size decision are in the build notes, note 6 and The size
  decision.)
- **Worksheet question:**

| Rule (always followed) | Tip (advice) |
|---|---|
| (example) a file is under 2,000 lines | split only when a file does more than one job |

- **Connects to:** a rule must pull its weight. (What that idea says is below, from the author's study card for it.)

## The idea the Rule vs tip card links to

The Rule vs tip card links to one idea that has no note of its own here yet; what that card says is copied here, in the
card's own words.

- **Pull its weight** (a card from the book's ch. 8): every rule must answer: what problem does it solve? If nothing, it
  is extra weight. Google's five checks for a rule: pull its weight; optimize for the reader, not the writer; be
  consistent with what already exists around you; avoid surprising code; allow practical exceptions where there is a
  clear gain. Keep the reason with the rule: when the reason changes, the rule must change.

## Study card: Pull its weight

The author's study card for the third group of ideas in their knowledge map (rules and checks), checked 2026-11-17.

- **Everyday example:** a school makes every student carry an ID card. If the gate guard checks it, it stops strangers:
  it pulls its weight. If nobody ever checks it, it is one more thing to remember.
- **What it says:** every rule must answer: what problem does it solve? If nothing, it is extra weight. Google's five
  checks for a rule:
  1. **Pull its weight:** what is its necessity, why does it exist, what does it solve?
  2. **Optimize for the reader,** not the writer: code is read far more often than written; say your intent.
  3. **Be consistent** with what already exists around you, even if it is not technically the best.
  4. **Avoid surprising code:** if a feature makes it hard to see what code does, make a rule about it.
  5. **Allow practical exceptions** where there is a clear gain, and plan for them.

  **Keep the reason with the rule.** When the reason changes, the rule must change.
- **Applied to the one-job guard:** each of the guard's two rules has a reason, and part of one reason is only an
  assumption. The 2,000's reason, corrected by the teaching agent: Claude Code reads 2,000 lines per look by default
  and can read more in a second look; check the assumption at the build. The old "500" was agreed on 2026-10-30 as the
  alarm that asks "still one job?", but no reason for the number was ever recorded; the author: "That number is not something I wrote… I
  don't have a reason to give you." (The author's words on the two rules are in the build notes, note 7.)
- **Worksheet question:**

| Rule | The problem it solves | Which part is only an assumption? |
|---|---|---|
| (example) under 2,000 lines | an agent can read a file in one go | "in one go": check at the build |

- **Connects to:** it comes after rule vs tip; then name its kind (three kinds of rule).

## Study card: Three kinds of rule

The author's study card for the third group of ideas in their knowledge map (rules and checks), checked 2026-11-17.

- **Everyday example:** a kitchen. "turn off the gas" avoids danger (break it and the house burns); "wash the
  vegetables" is best practice (dinner still happens, but worse); "spoons go in the left drawer" is consistency (either
  drawer works, only sameness matters).
- **What it says:**
  1. **Avoid danger:** break it and the program itself breaks, not just reads badly. The author's examples: `list=[]`
     as a default value, `None`.
  2. **Best practice:** break it and the program runs, but it is harder to read and change.
  3. **Build consistency:** no clear winner, so pick one and stop arguing (formatting, naming, import order).

  **The test that tells 2 from 3:** does the choice matter, or only that everyone agrees? **Every rule is followed,
  whatever its kind;** the kind only says why it exists.
- **Applied to the one-job guard:** one job per file is best practice (two jobs in one file really is worse). The
  number 2,000 itself is consistency (1,900 or 2,100 would work as well; one is picked so nobody argues); the teaching
  agent added (not in the author's note): the idea behind it, files small enough to read, is best practice. It took two
  tries and landed with the test above. (The author's words are in the build notes, note 8.)
- **Worksheet question:**

| Rule | Danger, best practice or consistency? | Does the choice matter, or only that everyone agrees? |
|---|---|---|
| (example) one job per file | best practice | the choice matters |

- **Connects to:** each kind has its tool (automatic checks).

## Notes on ch. 23, written from memory

The author also studied chapter 23 of the book, Continuous Integration, free online at
[abseil.io](https://abseil.io/resources/swe-book/html/ch23.html) under CC BY-NC-ND 4.0. Only these lines are published.

- "Ci cd"
  - "Machine should check every change as early as possible"
  - "Pre submit (push) and post submit (merge to main)"
  - "Make small and focused changes, so the test runs will be smaller"
  - "Have a real time file dependency global dependency graph and run all the downstream of it"
  - "A clear failure is important on ci cd"

## Study card: The CI ladder

The author's study card for the fourth group of ideas in their knowledge map (catching problems early), checked
2026-11-17, from the book's ch. 23.

- **Everyday example:** a typo caught by spell-check, by the teacher a week later, or printed in the newspaper; the
  later, the dearer. Excel recalculates only the cells that use the changed cell.
- **What it says:** CI (continuous integration): a machine checks every change as early as possible, because a bug
  costs more the later it is caught. **When, the ladder:** your own machine → before merge (presubmit: only fast,
  reliable tests) → after merge (post-submit: all the relevant, slower tests) → release → live. **Which tests:** only
  what the change can reach, found from a live dependency graph: if A uses B, a change to B runs A's and B's tests; a
  change to A runs only A's. Small, focused changes reach fewer tests and finish sooner. CI matters more as code ages
  and grows.
- **Applied to the one-job guard:** the guard sits on the very first rung: it catches the problem the moment a file is
  saved. The weekly walk sits after merging and catches what slipped past. Setting up CI is on the build list. (The
  author's words are in the build notes, note 15.)
- **Worksheet question:**

| Check | Where it sits: on save, before merge, after merge |
|---|---|
| (example) the guard | on save |

- **Connects to:** it is fed by small PRs; a failure must be clear (clear failures). It is cheaper with low coupling:
  fewer tests reached.

## The ideas the CI ladder card links to

The CI ladder card links to ideas that have no note of their own here yet; what each of those cards says is copied
here, in the cards' own words.

- **Small PRs** (a card from the book's ch. 9): a change is one thing (every line serves the first line's task),
  self-contained (it works when merged alone, and its tests come with it) and small (a reader can follow it in one
  sitting, about 200 lines); a feature is a chain of small PRs.
- **Clear failures** (a card from the book's ch. 23): a failure must say clearly what broke and where, with the details
  in the message itself.
- **Low coupling** (a card from the book's ch. 18): coupling is how much one part breaks when another part changes.
  Keep it low: each part depends on few others, and they are listed. If A uses B, a change to B reaches A's tests as
  well; a change to A reaches only A's.
