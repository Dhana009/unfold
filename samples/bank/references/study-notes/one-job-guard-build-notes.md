---
type: Reference
title: "Study notes: build notes for the one-job guard"
description: "Use when checking what the case note The one-job guard and the ideas that use it cite about the guard. A cleaned excerpt of the author's build notes: what the guard does, the size limit and what is still open, its block message, checking every save, the rule-or-tip line, each rule's reason and kind, its README, the checking tools, what must never break, the two slow risks, what to do with the counts, the numbers chosen to watch, what could get worse, its rung on the CI ladder, and its front door."
tags: [study-notes, file-guard, one-job, build-notes]
generated: { by: "claude-code/claude-opus-5-5", at: "2026-11-30T19:30:00Z" }
sources:
  - id: private-notes
    resource: the author's own build notes for the one-job guard (not published; this file is the excerpt)
    title: Author's build notes for the one-job guard
---

# Study notes: build notes for the one-job guard

While studying *Software Engineering at Google*, the author wrote one build note per idea learned, each a rule or a
decision for a guard they were building. The guard checks the files a coding agent writes: each file should do one
job and stay under a size limit. Only the notes that the case note The one-job guard and the ideas that use it use are
published here; quotes are the author's own words.

## What the guard does (note 17)

On each save by the coding agent the guard runs four steps: listen (Claude Code's message), count (2,000 lines or
more blocks), ask (is the file still one job?), answer (a fixed message). A weekly walk over every file is a separate
unit (other time, other purpose). Only step 1 knows Claude Code; adding Codex changes only step 1. The author: "only 1
right".

## The size decision

A hard limit replaced an earlier "warn, don't block" rule for size. A file must be under 2,000 lines; at 2,000 or
more the guard blocks. The number lives in settings. One job is still checked: under the limit, a file with two jobs
gets a warning. When the limit was set (2026-11-16), the author: "let's not allow more than 2,000 lines… less than 2,000
not 2,000 exact okay"; the author confirmed "yes" after the teaching agent corrected its fact (Claude Code reads 2,000
lines per look by default and can read more in a second look). Later (2026-11-17), on why the limit stands for now, the
author: "2000 lines is something we see it is something like at max we can go, okay, so don't go more for now we don't
have the data, it is correct or not… you have to monitor it, then only we can think about it taking a decision".

## Still open for the build

- When the "still one job?" question is asked.
- "One job per file" is a rule (note 6), but the guard only warns on it. Decide at the build: should two jobs block?

## Note 3: Hyrum's Law, the block message

- The message the guard shows when it blocks, in the author's words: "split the work based on the one job per file not
  by line counts".
- The rule, which the author picked (option B of two the teaching agent wrote): "The guard shows a short message. Once
  it's out, we keep its wording fixed, because people will rely on it."
- **Decided 2026-11-17:** the message keeps its wording. "Not by line counts" says how to split: by job. The 2,000 is
  only the maximum a file may reach. The author: "See, we told not by lines counts… the message is not by line counts,
  means like that is not line counts, that's max aimum we can allow".

## Note 4: scale

- The author: "the guard check right automatically".
- Added by the teaching agent, from an earlier rule of the author's (not the author's line here): about 500 lines is the
  alarm that decides when to ask "still one job?", so the cost does not grow with every save.

## Note 5: the boiled frog

- The first stance: "if the file is having one job, even it is big, we don't matter… if a file is doing multiple jobs,
  then we split it… our file underlines, we just warn it, we don't block it." (Replaced for size by the decision above.)
- The two slow risks: "If the guard itself fails, and we don't know the guard, we are assuming the guard is fair
  passing", and "the agent assumes it is only one job" when the file does several.
- The follow-up (added by the teaching agent, not the author's line): watch the slow numbers, such as checks and
  warnings per day.

## Note 11: act on the count for the guard

- The author: "we should only measure if we can act on the results".
- What to count: "how many times the refusals are being happening" (the guard's blocks), and why; "if it is doing so
  many times, which means that the agent is doing the same action again, it should be told".
- What happens when the number comes in, in the author's words: "if dat agress we will fix it or else we will chagne
  the approach or remove it, i decide and you will take".
- When the count is looked at was not set in this note.

## Note 12: goal, signal, metric for the guard

- The signal took three tries: an open question; then "check the shops, not the guard"; then the teaching agent filled
  the table.
- **Goal:** files do one job and stay under 2,000 lines.
- **Signal:** a weekly walk over every file, separate from the guard: lines counted, and each file's job said in one
  sentence without "and".
- **Metrics:** files at 2,000 lines or more (should be 0); files whose job needs an "and" (0 or falling); guard checks
  per day (0 while agents work means the guard is down).
- Why not count blocks, in the author's words: "the blocker can also fail to do it… when this number increases, which
  tells that the blocker is not acting or somewhere there is a gap in the system".

## Note 6: rule or tip

- The author: "a rule is less than 2000 lines and also one job per file is a rule and tips are like write the coding
  make it split when ever possible and split it it the file is dooing mulitple jobs".
- The tip, fixed with the author's "ok": "split only when a file does more than one job" (split by secret, not size).

## Note 9: make rules automatic

- The author: "spell checker, the agent will fix it". The guard points out the problem; it does not fix the file.
- On the build list: set up the formatter (auto-correct), the linter (spell-checker), the import sorter and the type
  checker. The author: "I never use these tools… I don't have context about these tools" (so they are taught at the
  build).

## Note 16: the "and" test

- The guard's test for one job, in the author's words: "if we say and write, it does and then it is two jobs doing. So
  that should be a part of the guard itself".
- That is: a file's job is said in one sentence; an "and" between two unrelated jobs means the file does two jobs.

## Note 21: the guard's README

- Why the guard's README matters, in the author's words: "if you want your code to be maintained… all your files will
  be… doing one job and you get maintenance… [the guard] automatically block them; they don't write too big files".
- The author's question, answered yes: a README is "the document of that particular module" (what it does; its front
  door, the one entry point others use; its label, the list of what it needs; its owner; the top README points to
  each).
- On the build list: the guard's README, with a top that says who, what, why, when and where, then its front door and
  its label.

## Note 1: a steel door

- The author on the guard: "because this guard what we are built is a steel door which last longer and whaterver we
  built will go through it".
- What follows, in the author's words: "must validate the things when we are building itself".

## Note 2: able to change

- The author: "the code must be sustainable even something outer to it changes, like the claude code changes how it
  read or tells saving the file".

## Note 7: a rule pulls its weight

- The author: "under 2000 lines it solves the file length and agents can read it easily in one go today that is an
  assumption we dont know yet, and one job per file it solves maintaince and readlity because all the funcitons of that
  will be one place less load on the brain".
- The author flagged the assumption: check it at the build.

## Note 8: three kinds of rule

- The author: "currently, it's just a rule… there is no argument. That's a consistent… two jobs in one file is really
  worse… that's a bit practice, but it has to be followed right".
- Agreed: one job per file is best practice; the 2,000 number is consistency (any near number works; one is picked so
  nobody argues); every rule is followed, whatever its kind. It took two tries; it landed with the test "does the choice
  matter, or only that everyone agrees?"

## Note 10: never break

- The author's three never-break items: "a file should only contain one job… it should never contain two jobs which
  are unrelevant"; "it should never cross a 2000 lines… less than that"; "the guard should work all the times… If the
  guard is broken, we should be knowing immediately".
- The tests, in the author's words: automated, "a unit testing only mostly", "small tests".

## Note 13: balance

- What could get worse, in the author's words: "the code quality… the mental load, and focus… Because we have to hold
  so many small things in head at one time, and you have to continue shift on focus".
- Agreed: the weekly walk also watches for many tiny files holding half a job each (split only when there are two
  jobs).

## Note 15: the CI ladder

- The author: "the fast tests are run on the local machine… which runs on the CAC [CI]"; "the failure when something
  fails; all the details have to be with it so that debugging becomes very easy"; tests "should be self-contained… have
  all the setup and everything within"; "The dependencies should be reduced because if there are so many dependencies,
  if you make a change, then A depends on B".
- The ladder, agreed with the author's "nxt": the guard is the first rung, at the moment of saving; the weekly walk
  sits after merging.
- On the build list: set up CI (fast tests before merge, the rest after; failures carry their details).

## Note 18: one front door

- Folders: `guard/` (front door `check(file)` → allow, warn or block; inside: listen, count, ask, answer) and
  `weekly_walk/` (front door `walk(project)` → the numbers). Others use only the front door.
- The author linked it to design: "we'll have one front door. The front door is something we keep it very small".
