---
status: "superseded by ADR-0027 for new topics; existing pages keep this form"
date: 2026-11-30
decision-makers: the owner
consulted: Claude (coordinator), a fresh reviewer agent
informed: builders of Unfold
---

# Every idea's body uses the short pattern form

## Context and Problem Statement

The first converted note (Boiled frog) kept the learning-note layout: everyday example, what it says, applied,
worksheet. It never labelled the problem or the solution. The owner: "they should be self-contained… they actually
state the problem, the solution, like there will be some format standard form." Review 2 (`docs/review.md`) found the
solution too vague, and "why it works" and "other options" missing.

## Decision Drivers

* A reader finds the problem and the solution at once
* A proven, standard form, not one we invent
* Short: the owner, "we don't need to make it too much"

## Considered Options

* Short pattern form: Everyday example, Problem, Solution, Why it works, Other options and limits, In practice, Related, sources
* Keep the learning-note layout
* The full Gang-of-Four pattern template

## Decision Outcome

Chosen option: "Short pattern form: Everyday example, Problem, Solution, Why it works, Other options and limits, In practice, Related, sources", because problem, context and solution are the agreed core of every pattern tradition, and the form fits on one page.

### Consequences

* Good, because every note answers "what is the problem, what do I do, why" the same way
* Bad, because existing notes must be rearranged, keeping their meaning

### Confirmation

The writer skill's Idea template has these headings in this order; a check fails when an idea lacks Problem or Solution.

## Pros and Cons of the Options

### Short pattern form

* Good, because it is the Portland and Coplien core of Alexander's form, as Fowler describes it
* Good, because the existing everyday example is Alexander's "picture" and the "Use when" line is the context
* Bad, because rearranging takes work

### Keep the learning-note layout

* Good, because no work
* Bad, because the problem and the solution are never labelled

### The full Gang-of-Four template

* Good, because very complete
* Bad, because far too heavy for one idea

## More Information

Evidence: Martin Fowler, *Writing Software Patterns* (https://martinfowler.com/articles/writingPatterns.html), quoting
Christopher Alexander's form; Diátaxis, explanation (https://diataxis.fr/explanation/). Agreed by the owner, 2026-11-30:
"agreed".

**Refined 2026-11-30, after the first note in this form.** The owner: "keep the solution enough. Don't make the solution
so short… keep the every section self-contained, which means don't summarize… If you summarize too much, you'll lose so
many details"; "Is it exactly what is the intent of that notes?… the intent should not be gone away." So: no length
limit; every section complete in itself; every point of the original note kept; a separate coverage check (every point
of the original found in the new note, after the atomic-facts method of FActScore, Min et al., EMNLP 2023) before a
note counts as converted.

**Rule added 2026-11-30: complete and exactly pointed.** The owner: "The knowledge should be complete, and when it
needs, it points exactly at what it needs" ("yes"). Every note is complete on its own, and every pointer resolves: each
claim to a source by chapter and section or a saved excerpt, and each related idea to its idea file. "Not yet in this
bank" is allowed only while notes are being converted; once all notes are converted, a check fails if any remains or
if any link does not resolve. After Matuschak, *Evergreen notes* ("atomic", "densely linked").

**Rule added 2026-11-30: split by idea, not by size.** The owner: "if the notes are too big… a knowledge base has to be
broken down… you tell me, what is the right approach?"; then "yes, split by idea, with one line plus an exact link to
the other ideas". A note holds one idea, in full. The test is the owner's "and" test: say what the note is about in one
sentence; an "and" joining two ideas means two notes. When a note uses another idea, it gives a one-line explanation and
an exact link to that idea's note, which holds the details once. A worked example used by several notes (such as the
file guard) is its own "case" note, linked from each. Length alone is never a reason to split. Why: word search (BM25)
ranks long mixed documents lower for each of their ideas; an agent pays to read what it does not need; and each piece
keeps its context ("Use when" line, one-line explanations), which Anthropic's Contextual Retrieval found cuts failed
lookups by a third.
