---
type: Idea
title: Automatic checks
description: Use when deciding how a rule will be kept, such as a code style or one job per file. A rule people must remember gets forgotten; a rule a tool checks (formatter, linter, import sorter, type checker) is followed every time.
tags: [rules-and-checks, static-analysis, linter, formatter, type-checker, import-sorter, enforcement, presubmit]
x-unfold-questions:
  - "What are automatic checks for code rules?"
  - "I want every file to follow our code style without reminding people; how do I do that?"
  - "We wrote a style rule in the README but people keep breaking it; why, and what fixes it?"
  - "Should our guard fix the file itself like auto-correct, or only point out the problem like a spell-checker?"
  - "What is static analysis, and which tools do it?"
  - "What is the difference between a formatter and a linter?"
  - "Which tool catches type errors without running the code?"
  - "Which tool keeps the imports in a Python file in order?"
  - "How do I make sure a rule is followed every time instead of relying on memory?"
  - "Which tool flags a dangerous pattern like a mutable default argument, def f(x=[])?"
  - "Which rules should stay with human reviewers instead of a tool?"
generated: { by: "claude-code/claude-opus-5-5", at: "2026-11-30T18:45:00Z" }
sources:
  - id: swe-ch8
    resource: https://abseil.io/resources/swe-book/html/ch08.html#applying_the_rules
    title: "Software Engineering at Google (Titus Winters, Tom Manshreck, Hyrum Wright; O'Reilly, 2020), ch. 8 by Shaindel Schwartz, Style Guides and Rules: Applying the Rules. CC BY-NC-ND 4.0"
  - id: swe-ch8-style-guide
    resource: https://abseil.io/resources/swe-book/html/ch08.html#the_style_guide
    title: "Software Engineering at Google (Titus Winters, Tom Manshreck, Hyrum Wright; O'Reilly, 2020), ch. 8 by Shaindel Schwartz, Style Guides and Rules: The Style Guide. CC BY-NC-ND 4.0"
  - id: swe-ch8-error-checkers
    resource: https://abseil.io/resources/swe-book/html/ch08.html#error_checkers
    title: "Software Engineering at Google (Titus Winters, Tom Manshreck, Hyrum Wright; O'Reilly, 2020), ch. 8 by Shaindel Schwartz, Style Guides and Rules: Error Checkers. CC BY-NC-ND 4.0"
  - id: swe-ch8-formatters
    resource: https://abseil.io/resources/swe-book/html/ch08.html#code_formatters
    title: "Software Engineering at Google (Titus Winters, Tom Manshreck, Hyrum Wright; O'Reilly, 2020), ch. 8 by Shaindel Schwartz, Style Guides and Rules: Code Formatters. CC BY-NC-ND 4.0"
  - id: swe-ch8-tldr
    resource: https://abseil.io/resources/swe-book/html/ch08.html#tlsemicolondrs-id00109
    title: "Software Engineering at Google (Titus Winters, Tom Manshreck, Hyrum Wright; O'Reilly, 2020), ch. 8 by Shaindel Schwartz, Style Guides and Rules: TL;DR 5. CC BY-NC-ND 4.0"
  - id: study-notes
    resource: /references/study-notes/google-book-ch08.md
    title: "Author's study notes on ch. 8: three kinds of rule, make it automatic to follow; the section Notes written from memory"
  - id: card
    resource: /references/study-notes/google-book-ch08.md
    title: "The author's study card for Automatic checks, in the ch. 8 study notes: the section Study card: Automatic checks (everyday example, what it says, the four tools, applied to the guard, worksheet, connects to)"
  - id: guard-intro
    resource: /references/study-notes/one-job-guard-build-notes.md
    title: "Author's build notes for the one-job guard: the introduction (a guard they were building)"
  - id: guard-n17
    resource: /references/study-notes/one-job-guard-build-notes.md
    title: "Author's build notes for the one-job guard: the section What the guard does (note 17)"
  - id: guard-n9
    resource: /references/study-notes/one-job-guard-build-notes.md
    title: "Author's build notes for the one-job guard: the section Note 9: make rules automatic"
  - id: map-notes
    resource: /references/study-notes/google-book-ch08.md
    title: "The author's study cards for the ideas the Automatic checks card links to (scale, the CI ladder): the section The ideas the Automatic checks card links to, in the ch. 8 study notes"
  - id: ruff
    resource: https://docs.astral.sh/ruff/
    title: "Ruff documentation (Astral): a Python linter and formatter, with parity with Flake8, isort and Black"
  - id: black
    resource: https://black.readthedocs.io/en/stable/
    title: "Black documentation: the uncompromising code formatter"
  - id: pylint
    resource: https://pylint.readthedocs.io/en/stable/user_guide/messages/warning/dangerous-default-value.html
    title: "Pylint documentation: dangerous-default-value / W0102"
  - id: isort
    resource: https://isort.readthedocs.io/en/latest/
    title: "isort documentation (PyCQA): sorts Python imports"
  - id: mypy
    resource: https://mypy.readthedocs.io/en/stable/
    title: "mypy documentation: a static type checker for Python"
  - id: pyright
    resource: https://github.com/microsoft/pyright
    title: "Pyright (Microsoft): a static type checker for Python"
  - id: guard-size
    resource: /references/study-notes/one-job-guard-build-notes.md
    title: "Author's build notes for the one-job guard: the section The size decision"
---

**Everyday example:** a speed-limit sign alone, and people speed; a speed camera, and nearly everyone slows down. A
spell-checker underlines the mistake and you fix it; auto-correct changes the word for you.[^card]

## Problem

A rule that people must remember gets forgotten; a rule that a tool checks is followed every time.[^card]
*Software Engineering at Google* gives the reasons a remembered rule fails. New people join and may not know all the
rules yet. Rules change over time, and even with good communication not everyone remembers the current state of
everything. Projects grow, and rules that did not apply before suddenly do. "An engineer checking for rule compliance
depends on either memory or documentation, both of which can fail."[^swe-ch8]

Rules checked by people also drift apart: each person reads a rule through their own biases, so leaving enforcement
to people "is likely to see inconsistent interpretation and application of the rules".[^swe-ch8] Our reasoning: checking
by people costs more as the organisation grows, since the book says that with tools, if the company doubles in size,
the effort to enforce all rules "doesn't double".[^swe-ch8]

## Solution

Make the rule automatic to follow: let a tool check it, without running the code (static analysis).[^study-notes] The
book: "we strongly prefer to automate enforcement with tooling"[^swe-ch8], and its fifth summary point is "Automate
enforcement when possible."[^swe-ch8-tldr] Step by step, as far as the sources go:

1.  **Name the kind of rule.** The book sorts all style-guide rules into roughly three kinds: rules to avoid dangers,
   rules to enforce best practices, and rules to ensure consistency.[^swe-ch8-style-guide] In the author's words: kind
   1, avoid danger, "if this breaks the program itself, not just ugly code reading"; kind 2, best practices, the program
   runs "but readability breaks"; kind 3, build consistency, "stop arguing".[^study-notes]
2. **Pick the tool that serves that kind.** Four kinds of tool check Python code without running it:[^card]

   | Tool | Like | Does | Rule kind |
   |---|---|---|---|
   | Formatter (Ruff format, Black) | auto-correct | rewrites the layout | 3, consistency |
   | Linter (Ruff, pylint) | spell-checker | flags bad patterns, e.g. `def f(x=[])` | 1 and 2, danger and best practice |
   | Import sorter (isort, Ruff) | auto-correct | orders the imports | 3, consistency |
   | Type checker (mypy, pyright) | spell-checker | checks types without running code | 1, danger |

   Ruff is both a linter and a formatter, with "Drop-in parity with Flake8, isort, and Black".[^ruff] Black calls itself
   "The uncompromising code formatter".[^black] Pylint's check `dangerous-default-value` (W0102) fires when "a mutable
   value as list or dictionary is detected in a default value for an argument", as in `def f(x=[])`.[^pylint] isort
   sorts the imports.[^isort] mypy and Pyright are static type checkers for Python.[^mypy] [^pyright]
3. **Decide whether the tool fixes the problem or points it out.** A spell-checker points out the mistake and someone
   fixes it; auto-correct changes it for you. Write down who fixes each problem in the worksheet below.[^card]
4. **Run the check where it cannot be skipped.** At Google, formatters are enforced with presubmit checks: before code
   can be submitted, a service checks whether running the formatter would change anything; if it would, the submit is
   rejected "with instructions on how to run the formatter to fix the code".[^swe-ch8-formatters] Error checkers show
   their warnings, many with a suggested fix, during code review.[^swe-ch8-error-checkers]
5. **Keep the tools in step with the rules.** Automatic checks keep rules applied "As long as our tooling stays up to
   date, in sync with our rule changes".[^swe-ch8]

**Worksheet: each check, and who fixes what it finds.** Fill one row per check; the example row is the study card's
own.[^card]

| Check | Spell-checker or auto-correct? | Who fixes the problem? |
|---|---|---|
| (example) the one-job guard | spell-checker | the agent |

## Why it works

A tool does not forget. Automated enforcement "ensures that rules are not dropped or forgotten as time passes or as an
organization scales up".[^swe-ch8] It checks every input against "a single, unchanging definition of the rule",[^swe-ch8] so
there is no room for each person's reading of it. It scales: one team writes a tool the whole company uses, and if the
company doubles in size the effort to enforce the rules "doesn't double".[^swe-ch8] It also makes following the rules
cheap: when deprecated functions were flagged with the warning and the fix in place, new uses "disappeared almost
overnight", and "Keeping the cost of compliance down makes it more likely for engineers to happily follow
through."[^swe-ch8-error-checkers]

The book's numbers: an informal survey of the C++ style guide in mid-2018 estimated that "roughly 90% of its rules could
be automatically verified".[^swe-ch8-error-checkers] For formatting, "The robots are better on average than the humans
by a significant amount", and "When formatting is done the same way every time, it becomes a non-issue during code
review".[^swe-ch8-formatters]

## Other options and limits

- **Teach the rules and check them by hand** (training, documentation, code review). Some training is always needed:
  people must learn the rules to follow them. But checking by memory fails as people come and go, and each reviewer
  reads the rule differently.[^swe-ch8]
- **Rules that need judgement stay with people.** Some technical rules "explicitly call for human judgment", such as
  "Avoid complicated template metaprogramming."; for these, tooling "can't (yet!)" take the place of
  judgement.[^swe-ch8]
- **Social rules stay with people.** "It is often unwise to solve social problems with a technical solution." The
  book's example is the size of a change: a one-line update repeated across hundreds of files can be easy to review,
  while a 20-line change can be hard, so Google has no tool that rejects a change past a line limit; reviewers push
  back when they judge a change too large.[^swe-ch8]
- **Some flexibility is allowed.** Most tools enforce absolute rules that everybody must follow; for best practices with
  more room, the tools have opt-out mechanisms so projects can adjust.[^swe-ch8-error-checkers] Where domain expertise
  matters, such as laying out a matrix, a person formats better than a general-purpose formatter.[^swe-ch8-formatters]
- **Limit of this idea:** our own reasoning, from the book's condition in step 5 that tools keep rules applied "As
  long as our tooling stays up to date, in sync with our rule changes"[^swe-ch8]: a check is only as good as its fit
  with the current rules; when a rule changes, its tool must change too.

## In practice: the one-job guard

The one-job guard is a small program the author was building that checks each file a coding agent saves: each file
should do one job (the guard warns when a file has two) and stay under 2,000 lines (the guard blocks at 2,000 or
more).[^guard-intro] [^guard-n17] [^guard-size] The guard is a spell-checker, not
auto-correct. The author: "spell checker, the agent will fix it". It points out the problem; it does not fix the
file.[^guard-n9]

Setting up the four Python tools (the formatter as auto-correct, the linter as spell-checker, the import sorter and the
type checker) is on the guard's build list. The author: "I never use these tools… I don't have context about these
tools", so they are taught when the guard is built.[^guard-n9]

## Related

- **Scale:** automatic checks are how scale is reached for rules.[^card] Scale: a task
  done again and again must not grow with the number of people or changes, and a rule or a tool that does the checking
  scales.[^map-notes]
  (Not yet in this bank.)
- **The CI ladder** is where automatic checks run.[^card] The CI ladder: a machine checks every change as early as
  possible, from your own machine, before merge, after merge, to release and live, because a bug costs more the later
  it is caught.[^map-notes]
  (Not yet in this bank.)

[^swe-ch8]: Software Engineering at Google, ch. 8, Applying the Rules
[^swe-ch8-style-guide]: Software Engineering at Google, ch. 8, The Style Guide
[^swe-ch8-error-checkers]: Software Engineering at Google, ch. 8, Error Checkers
[^swe-ch8-formatters]: Software Engineering at Google, ch. 8, Code Formatters
[^swe-ch8-tldr]: Software Engineering at Google, ch. 8, TL;DRs, fifth point
[^study-notes]: Author's study notes on ch. 8: three kinds of rule, make it automatic to follow; [Notes written from memory](/references/study-notes/google-book-ch08.md#notes-written-from-memory)
[^card]: The author's study card for Automatic checks, in the ch. 8 study notes: [Study card: Automatic checks](/references/study-notes/google-book-ch08.md#study-card-automatic-checks)
[^guard-intro]: Author's build notes for the one-job guard, [the introduction](/references/study-notes/one-job-guard-build-notes.md#study-notes-build-notes-for-the-one-job-guard)
[^guard-n17]: Author's build notes for the one-job guard, [What the guard does (note 17)](/references/study-notes/one-job-guard-build-notes.md#what-the-guard-does-note-17)
[^guard-n9]: Author's build notes for the one-job guard, [Note 9: make rules automatic](/references/study-notes/one-job-guard-build-notes.md#note-9-make-rules-automatic)
[^map-notes]: The author's study cards for scale and the CI ladder, in the ch. 8 study notes: [The ideas the Automatic checks card links to](/references/study-notes/google-book-ch08.md#the-ideas-the-automatic-checks-card-links-to)
[^ruff]: Ruff documentation, home page
[^black]: Black documentation, home page
[^pylint]: Pylint documentation, dangerous-default-value / W0102
[^isort]: isort documentation, home page
[^mypy]: mypy documentation, home page
[^pyright]: Pyright, project page
[^guard-size]: Author's build notes for the one-job guard, [The size decision](/references/study-notes/one-job-guard-build-notes.md#the-size-decision)
