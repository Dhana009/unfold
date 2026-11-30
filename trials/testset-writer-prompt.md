# The blind test-set writer's exact prompt

Written by the coordinator, 2026-11-30. The writer agent saw only this text: the 10 planted notes' titles and
bodies, with no frontmatter and no stored questions.

````text
You write test questions for a search test. You see 10 short notes below. Write questions that real people
in the middle of their work would type when they need one of these notes. You never see how the notes are indexed.

For EACH note (N1 to N10) write exactly 3 questions:

1. kind "same-words": a natural question that may reuse the note's own words.
2. kind "other-words": a question about the same point, using NONE of the words of 4+ letters in the note's title.
   Use the words other people use for it.
3. kind "task": a short description of a work situation where this note's advice would help, without naming the
   idea and using NONE of the words of 4+ letters in the note's title. Write it as the person would, e.g.
   "I'm about to … what should I …?"

Then write 5 questions of kind "no-answer": realistic software or agent work questions that NONE of the 10 notes
answers, and that are also not about any of these subjects: Test sizes and the mix of tests; Fakes over mocks; Flaky tests; Continuous delivery and release candidates; The One-Version Rule; Horizontal scaling; Deprecation; Semantic versioning; User stories; A prototype as evidence; Given/When/Then scenarios; MUST, SHOULD and MAY; Goodhart's law; Service level objectives and error budgets; High cohesion; Hand dependencies in; Be consistent; Changing the rules; One document, one type; Three reviews for a document.

Rules: one sentence each, plain English, end with "?". Do not copy whole sentences from the notes. Each question
must be answerable by exactly the note it is written for (except no-answer).

Reply with ONLY a JSON list, no prose:
[{"note": "N1", "kind": "same-words", "question": "..."}, ..., {"note": null, "kind": "no-answer", "question": "..."}]

The 10 notes:

### Note N1: A good test

**Everyday example:** a phone's power button has several behaviours (short press, long press, press while off); each gets
its own check. You check that the parcel arrived, not every turn the courier took.

## What it says (Google ch. 12, and the study notes on it)

**Tests that don't break for no reason:**
1. **Unchanging:** a test changes only when the behaviour it checks changes. Brittle tests break on refactors, new
   features and bug fixes; that must not happen.
2. **Through the public front door:** call the code the way its users do; if something has no public need, remove those
   cases.
3. **Check the result, not the interactions:** the outputs, not the steps taken.

**Clear tests:**
4. **Readable at a glance:** everything that matters to the result is in the test; boring setup may go in a helper.
5. **Behaviours, not methods:** one test per behaviour; a method can have several behaviours, and one behaviour can use
   several functions.
6. **Given / when / then:** set up, act, check, in separate blocks.
7. **The name says the behaviour:** the action and the expected result; an "and" in a name is a warning.
8. **No logic in tests:** write the expected value out as a plain number or string; never compute it.
9. **A failure reads like a bug report:** the input, what was expected, what it got.
10. **Self-contained (DAMP over DRY):** each test sets up everything itself, even if setup repeats, because nobody tests
    the test. Few dependencies.

## Applied: the one-job guard

The author: tests "should be self-contained… have all the setup and everything within. The dependencies should be reduced". How to
write the guard's tests is on the build list (Google ch. 12 is all implementation). The author's build notes 10 and 15.

## Worksheet question

| Behaviour | Given | When | Then |
|---|---|---|---|
| (example) blocks a big file | a file of 2,000 lines | the agent saves it | the guard blocks, with the fixed message |

## Connects to

- **runs on the** [CI ladder](ci-ladder.md); **its failure must be** clear.
- **uses only the** front door.

: Study notes, knowledge map: A good test
: Google ch. 12, lines 9–36
: Google ch. 11, lines 44–45 (hermetic, no logic)
: the study notes ("Unit testing")

---

### Note N2: The CI ladder

**Everyday example:** a typo caught by spell-check, by the teacher a week later, or printed in the newspaper; the later,
the dearer. Excel recalculates only the cells that use the changed cell.

## What it says

CI (continuous integration): a machine checks every change as early as possible, because a bug costs more the later it is
caught. **When, the ladder:** your own machine → before merge (presubmit: only fast, reliable tests) → after merge
(post-submit: all the relevant, slower tests) → release → live. **Which tests:** only what the change can reach, found
from a live dependency graph: if A uses B, a change to B runs A's and B's tests; a change to A runs only A's. Small,
focused changes reach fewer tests and finish sooner. CI matters more as code ages and grows.

## Applied: the one-job guard

The guard sits on the very first rung: it catches the problem the moment a file is saved. The weekly walk sits after
merging and catches what slipped past (agreed with the author's "nxt"). The author: "the fast tests are run on the local machine… which
runs on the CAC [CI]"; "The dependencies should be reduced because if there are so many dependencies, if you make a
change, then A depends on B". Setting up CI is on the build list. The author's build note 15.

## Worksheet question

| Check | Where it sits: on save, before merge, after merge |
|---|---|
| (example) the guard | on save |

## Connects to

- **fed by** small PRs; **a failure must be** clear.
- **cheaper with** [low coupling](../one-job-and-boundaries/low-coupling.md): fewer tests reached.

: Study notes, knowledge map: The CI ladder
: Google ch. 23, lines 7–49
: the study notes ("Ci cd")

---

### Note N3: Scale

**Everyday example:** a teacher checks homework by hand. 30 students is fine; 3,000 and she never sleeps. Give each
student an answer key to check first, and her work stays the same however many join.

## What it says

Any task done again and again must not grow with the number of people or changes. If human effort grows as fast as the
work, it breaks one day; a rule or a tool that does the checking scales. Two of Google's policies:
- **The Churn Rule** (the author's note: "Moving things depend on who made it"): the team that changes something shared does the
  work of moving everyone over, instead of every user team doing it badly alone.
- **The Beyoncé Rule:** "If you liked it, you should have put a test on it"; a change that breaks something untested is
  not the changer's fault (`../catching-early/never-break.md`).

## Applied: the one-job guard

The guard checks every save automatically; the author: "the guard check right automatically". It must not ask an AI "still one
job?" on every save either, since that cost grows with the work too; when it asks is an open decision for the build. The
old rule's answer (record T183): about 500 lines was the alarm that decides when to ask, so small files pass without
asking. The author's build note 4.

## Worksheet question

| What it does again and again | Who checks it: a person or a tool? |
|---|---|
| (example) a file is saved | the guard, automatically |

## Connects to

- **needs** automatic checks.
- **if ignored, becomes** a boiled frog.

: Study notes, knowledge map: Scale
: Google ch. 1, lines 23–24 (TL;DR 5), 113–149 (policies; Churn Rule line 132; Beyoncé Rule line 142)
: the study notes ("Moving things depend on who made it")

---

### Note N4: Able to change

**Everyday example:** your phone gets a new Android version every year. A banking app the bank can still update keeps
working; an app nobody can update starts crashing after a few updates.

## What it says

Over its life, everything around your code changes: the tools it uses, the technology, what people need from it. Code
is **sustainable** when you are able to edit it so it works again after such a change, without breaking everything, at
a fair cost. It is about being able to, not a duty to change: you may choose not to. Two parts: something outside
changes; you edit your code to follow, and it still works.

## Applied: the one-job guard

Things around the guard that can change: Claude Code (how it tells us a file is about to be saved) and the rule itself.
The author: "the code must be sustainable even something outer to it changes, like the claude code changes how it read or tells
saving the file". The author's build note 2. How: only the "listen" step knows Claude Code (`../one-job-and-boundaries/low-coupling.md`).

## Worksheet question

| What may change around it within a year | The one part that would change |
|---|---|
| (example) Claude Code's save message | the guard's "listen" step |

## Connects to

- **is made possible by** [low coupling](../one-job-and-boundaries/low-coupling.md).
- **is protected by** tests (tests let code change).
- **is limited by** Hyrum's Law: what others rely on is hard to change.

: Study notes, knowledge map: Able to change
: Google ch. 1, lines 19–20 (TL;DR 3), 50–52 (capability), 101–111
: the study notes ("Changes occurs in the system, adaptability")

---

### Note N5: Problem before solution

**Everyday example:** you ask a shop for a drill. Why? To make a hole. Why? To hang a photo. Now a sticky hook or a nail
would do: "a drill" was a solution; "hang a photo" was the need. A requirement is like a tailor's order slip:
measurements anyone can read.

## What it says

A requirement says what must be true, not how. Keep asking "why?" until the real need shows; a wish often arrives
already shaped as a solution ("why do you need the requirement?" may reveal the real one). Write it so anyone, a person or
an agent, can check it. Then list once, for the whole set, what will change.

## Applied: the plugin core (example, nothing decided)

"The plugin needs memory" is a drill. Why? It forgets corrections. Why does that hurt? It repeats a mistake you already
corrected. The need: "the agent never repeats a mistake you have already corrected"; the agent offered other ways (memory, a rule file
read before every task, a check that blocks the known mistake). The author's say-back: "you'll keep on asking the question, why questions, until a real need comes to you".

## Worksheet question

| The wish as said | Why? (until the need) | The need, with no solution in it |
|---|---|---|
| (example) the plugin needs memory | it forgets corrections → it repeats corrected mistakes | the agent never repeats a corrected mistake |

## Connects to

- **each need becomes** [one clear sentence](one-clear-sentence.md).

: Study notes, knowledge map: Problem before solution
: README, "Revision", point 1
: nasa-appendix-c, C.2 (keep out implementation)
: split-check, rows 1–5, 35

---

### Note N6: One clear sentence: EARS

**Everyday example:** a cheque has one fixed layout (date, name, amount, signature), so any bank reads any cheque without
guessing.

## What it says

**EARS** (Easy Approach to Requirements Syntax; Mavin, Rolls-Royce, 2009): a gentle limit on how a requirement is written: one
sentence per requirement, always in the same order, everyday words, "shall" before the response: "When [something happens], the [system] shall [do something]."
Why: plain sentences are vague, their authors often untrained, and a vague line spreads mistakes into everything built
from it, adding risk and cost; EARS needs no special tool and little training, and helps writers whose first language isn't English. Structure: zero or more preconditions,
zero or one trigger, one system, one or more responses. Five shapes:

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
mixed; sharpened with the ATM: When is a moment, While is a state that lasts.

## Worksheet question

| Need | Shape (always, When, While, If…then, Where) | The sentence |
|---|---|---|
| (example) never repeat a corrected mistake | If…then | If the agent is about to repeat…, then the plugin shall stop it… |

## Connects to

- **comes from** [problem before solution](problem-before-solution.md); **is checked by** checking one line.

: Study notes, knowledge map: One clear sentence: EARS
: ears
: README, "Revision", point 3, and "How it landed"
: split-check, rows 7, 9, 17, 20–31

---

### Note N7: Goal → signal → metric

**Everyday example:** goal: get fit. Signal: you can climb three floors without panting. Metric: seconds to climb three
floors, timed each Sunday. A mall's guard: you don't know no thief got in by counting whom the guard stopped (a sleeping
guard stops nobody and that looks perfect); you check the shops for missing stock.

## What it says

Go in order, never from the number backwards. **Goal:** the end result, with no number in it. **Signal:** how you'd know
you got there. **Metric:** the number you can count, standing in for the signal. Google: "lines of code won't do"; an easy
number that doesn't show the goal is useless. Look at the result itself, not at the tool's own activity.

## Applied: the one-job guard

The signal took three tries; it landed with "check the shops, not the guard", and the agent filled the table below.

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

- **catches the** boiled frog; **then check the** balance.

: Study notes, knowledge map: Goal → signal → metric
: Google ch. 7, lines 33–40
: the study notes ("Pick what to count")

---

### Note N8: Low coupling

**Everyday example:** a TV and its remote. The remote only presses buttons. The maker can redesign every circuit inside
the TV, and the remote still works.

## What it says

**Coupling** is how much one part breaks when another part changes. Keep it low: each part depends on few others, and
they are listed. A part uses another only through its front door, never its inside. The direction matters too: if A uses
B, a change to B reaches A's tests as well; a change to A reaches only A's.

## Applied: the one-job guard

On each save the guard does four steps: 1 listen (read Claude Code's message), 2 count (2,000 or more blocks), 3 ask
("still one job?"), 4 answer (the fixed message). Only step 1 knows how Claude Code talks. When Claude Code changes, or
Codex is added, only step 1 changes; the author: "only 1 right". The weekly walk is a separate unit: delete it, and the guard
still works. The author's build notes 2 and 17.

## Worksheet question

An outside tool changes, or a new one is added. Which one step changes?

| Outside change | The one step that changes |
|---|---|
| (example) Codex is added | 1, listen |

## Connects to

- **needs** a front door: low coupling only holds if others never reach inside.
- **feeds** [the CI ladder](../catching-early/ci-ladder.md): fewer links means a change reaches fewer tests.
- **feeds** [able to change](../change-over-time/able-to-change.md): when the world outside changes, only the part that talks to it changes.

: Study notes, knowledge map: Low coupling
: Google ch. 18, lines 26–27 (low coupling)
: Google ch. 23, section "1b. Which" (the direction of a change)
: Cosmic Python, unit 4, lines 37–39 (the core never imports the outside; ports)
: the study notes, lines 99–101
: the study notes as pasted 2026-11-16

---

### Note N9: Rule vs tip

**Everyday example:** "stop at a red light" is a rule: everyone, everywhere, no exceptions, and you are stopped if you
break it. "Keep a safe distance" is a tip: good advice, nobody blocks you.

## What it says

Rules exist to encourage good behaviour and discourage bad behaviour. Google: "Rules are laws"; guidance is the "shoulds".
Something becomes a rule only when its cost applies everywhere, so everyone must remember and follow it; the rest stays a
tip. A rule earns its place when it keeps the code working as the team and time grow (the author's word: resilience). Every rule
costs something: people must remember it.

## Applied: the one-job guard

The author's rules: "a rule is less than 2000 lines and also one job per file is a rule". The tip, fixed with the author's "ok": split
only when a file does more than one job (not "whenever possible": split by secret, not by size). Decided 2026-11-16: a
hard limit; a file must be under 2,000 lines, and at 2,000 or more the guard blocks; the author: "let's not allow more than 2,000
lines". The author, 2026-11-17, why it stands for now: "2000 lines is something we see it is something like at max we can go, okay, so don't go more for now we don't have the data, it is correct or not… you have to monitor it, then only we can think about it taking a decision". The author's build note 6.

## Worksheet question

| Rule (always followed) | Tip (advice) |
|---|---|
| (example) a file is under 2,000 lines | split only when a file does more than one job |

## Connects to

- **a rule must** pull its weight.

: Study notes, knowledge map: Rule vs tip
: Google ch. 8, lines 27–41 (rules vs guidance; why have rules)
: the study notes (purpose of rules; resilience; "cost of it applies everywhere")
: The decision, "Open for the build stage"

---

### Note N10: Two readers

**Everyday example:** a shop sign for someone who knows what they want; a store map for someone just looking around.

## What it says

Write for your audience, not for yourself: they stand where you once stood, without your knowledge. **Seekers** know what
they want: give them consistency, the same place for the same thing. **Stumblers** are not sure what they want: give them
the purpose first, in plain words. Keep it short.

## Applied: the one-job guard

The guard's README starts with its purpose in one plain line (for stumblers), then the front door and label in the same
place every module README puts them (for seekers).

## Worksheet question

| Reader | What they need first |
|---|---|
| (example) a stumbler opening the guard's README | its purpose, in one plain line |

## Connects to

- **shapes** the top of a doc.

: Study notes, knowledge map: Two readers
: Google ch. 10, lines 52–59
: the study notes ("Audiences")

````

## Follow-up, same writer

Q10 (N4, same-words) was too close to a stored question, so the same writer was asked, still blind:
"Please write 3 more, different 'same-words' questions for note N4 (Able to change), same rules as before. Make each a full, natural question from someone at work, not a definition question."
The first of the 3 that passes the check is used.
