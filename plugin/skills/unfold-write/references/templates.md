# OKF v0.3 templates

<!-- From the Open Knowledge Format skills by Google, Apache-2.0. Modified for Unfold, 2026-11-30: cut the asset and database templates; added x-unfold-questions; the idea template follows Unfold (description starts "Use when"; the body in the pattern form of decision 0020, refined: full self-contained sections, no summarizing; sources are public https URLs or files under /references/, decision 0019; split by idea: one line plus an exact link for another idea, a Case template for shared worked examples); index files are built by scripts/build_index.py. -->

Copy a template, replace each `<placeholder>`, and delete each line that you cannot fill from a source. The templates follow the v0.3 examples: timestamps and actors are quoted, path fields in the bank start with `/`, every source is a public `https://` URL, a file inside the bank under `/references/`, or `library:<path inside the library>` for a private source (never a path on anyone's machine), and links in the body are relative to the file. `x-unfold-questions` holds the questions the idea answers; write them by [questions.md](questions.md) and the examples in [question-examples.md](question-examples.md).

Do not write the root index or a directory index by hand: `scripts/build_index.py` writes them in the shapes below. Write only the root frontmatter.

## Idea (v2)

Since v2 (decision 0027) the model writes only the top block; `build_pages.py` writes the whole body from
`x-unfold-quotes`, copying each quote word for word from the library into its section (What to do, Evidence,
Examples, Limits, Disagreements, in that order; only sections with quotes appear), with a footnote per source. Never
write or edit the body by hand: change the quotes and rebuild (validate.py warns U208). No everyday example.

````markdown
---
type: Idea
title: <Idea name>
description: Use when <the situation in which an agent needs the idea>. <What the idea says, in one sentence.>
tags: [<tag>, <other word for it>]
x-unfold-claim: "<1-2 lines, no stronger than the quotes>"
x-unfold-quotes:
  - source: <paper>                # a sources[].id below
    file: <path inside the library>/<source>.txt
    sentences: [41, 42]            # or "41-42"
    section: what-to-do            # what-to-do | evidence | examples | limits | disagreements
  - source: <paper>
    file: <path inside the library>/<source>.txt
    sentences: "88-89"
    section: evidence
x-unfold-questions:
  - "<About 10 questions, written by references/questions.md>?"
generated: { by: "<tool>/<model>", at: "<YYYY-MM-DDTHH:MM:SSZ>" }
sources:
  - id: <paper>
    resource: https://<public page of the source>
    title: "<Title> (<author>, <year>). <Licence, when it limits use>"
---

<!-- unfold: built by build_pages.py from x-unfold-quotes; do not edit by hand; sha256:<hash> -->

**Claim:** <the claim>

## What to do

> <sentences 41-42, word for word>[^<paper>]

## Evidence

> <sentences 88-89, word for word>[^<paper>]

[^<paper>]: <Title> (<author>, <year>), https://<public page of the source>
````

## Idea (v1)

Pages written before v2 keep this form; new topics use "Idea (v2)" above. The body uses the pattern form (decision 0020), in this order: the everyday example as a bold lead line with no
heading, then `## Problem`, `## Solution`, `## Why it works`, `## Other options and limits`, `## In practice`,
`## Related`, then the footnotes. There is no length limit. Do not summarize: keep every point, example, number, rule,
reason and quote of the source note and of the sources it cites that the idea needs; a section may be long. Each
section is self-contained: it can be read alone and still makes sense, so say what a thing is where you use it. When the
note uses another idea, explain it in one line where it is used and link to that idea's note; the details live there
once. Every stored question is answered somewhere in the body. No check script covers v1 pages: after editing one, have a
different agent read the page against its stored questions and list any left unanswered.

````markdown
---
type: Idea
title: <Idea name>
description: Use when <the situation in which an agent needs the idea>. <What to do, and why, in one sentence.>
tags: [<tag>, <other word for it>]
x-unfold-questions:
  - "<A question that names the idea>?"
  - "<A task in work words, from someone who does not know the idea's name>?"
  - "<A problem that person hit>?"
  - "<A doubt or decision>?"
  - "<Other people's words for the same thing>?"
  - "<A comparison with a near idea, or between two options>?"
  - "<More, about 10 in all (8-12), covering every part of the idea>?"
generated: { by: "<tool>/<model>", at: "<YYYY-MM-DDTHH:MM:SSZ>" }
sources:
  - id: <book>
    resource: https://<public page>#<section anchor>
    title: "<Title> (<author>): <section>. <Licence, when it limits use, such as CC BY-NC-ND 4.0>"
  - id: <notes>
    resource: /references/study-notes/<excerpt>.md
    title: "Author's study notes on <subject>"
---

**Everyday example:** <a situation everyone has lived that shows the idea.>[^<notes>]

## Problem

<What goes wrong, and when: the situation and the forces in it, with every example and number the sources give.>[^<book>]

## Solution

<What to do, concretely enough to act on, step by step where the sources give steps.>[^<book>]

1. <What to look at, and how to choose it.>[^<book>]
2. <How often, and who looks: as far as the sources say; where they do not say, write that they do not.>[^<notes>]
3. <What to do when it moves or fails.>[^<notes>]

<The source note's worksheet or table, as a tool the reader can fill in, with its example row.>[^<notes>]

## Why it works

<The reason the solution answers the problem, with the sources' own reasons and numbers.>[^<notes>]

## Other options and limits

- **<Another way people try.>** <Why it falls short, or when it is the better choice.>[^<book>]

## In practice

<One real case where the idea was applied: what was done, what was decided and why, the person's own words, and the numbers. Say again what each thing is, so the section reads alone.>[^<notes>]

## Related

- **[<Idea in this bank>](../<topic>/<idea>.md)** <how it relates.>
- **<Idea not in this bank>** <how it relates>: <a one-line definition, so the reader needs nothing else>. (Not yet in
  this bank.)

[^<book>]: <Title>, <section>
[^<notes>]: Author's study notes on <subject>
````

## Case

A worked example that several ideas use is its own case note, so the story lives in one place (decision 0020, "split
by idea"). It uses the same pattern form, adapted: the situation, what was done, what happened, and which ideas it
shows. Each idea that uses the case keeps a short "In practice" in its own words and links here.

````markdown
---
type: Case
title: <The case, named by what was built or done>
description: Use when you want a worked example of <the ideas it shows>. <What was done and what happened, in one sentence.>
tags: [case, <tag>]
x-unfold-questions:
  - "<About 10 questions this case answers (8-12), written as in references/questions.md>?"
generated: { by: "<tool>/<model>", at: "<YYYY-MM-DDTHH:MM:SSZ>" }
sources:
  - id: <notes>
    resource: /references/study-notes/<excerpt>.md
    title: "Author's build notes for <the case>"
---

**In one line:** <what was built or done, and why it is worth reading.>[^<notes>]

## The situation

<What existed, what the problem was, and the forces in it. Say what each thing is.>[^<notes>]

## What was done

<The steps and decisions, in order, with the person's own words and the numbers.>[^<notes>]

## What happened

<The result: what worked, what did not, what was changed afterwards, and what is still open.>[^<notes>]

## Ideas it shows

- **[<Idea>](../<topic>/<idea>.md)** <which part of the case shows it, in one line.>

[^<notes>]: Author's build notes for <the case>
````

## Deprecated concept

Use this template to retire a concept, or to keep a short concept at the old path after a move.

````markdown
---
type: Idea
title: <Old name>
description: <One sentence that says the concept is retired and what replaces it.>
status: deprecated
superseded_by: /<topic>/<replacement>.md
generated: { by: "<tool>/<model>", at: "<YYYY-MM-DDTHH:MM:SSZ>" }
---

This concept is retired. Use [<replacement title>](<replacement>.md). <The reason for the change.>
````

## Procedure

````markdown
---
type: Procedure
title: "<Task>: <situation>"
description: Use when <the situation>. <What the procedure achieves.>
tags: [<tag>]
x-unfold-questions:
  - "<About 10 questions this procedure answers (8-12), written as in references/questions.md>?"
generated: { by: "<tool>/<model>", at: "<YYYY-MM-DDTHH:MM:SSZ>" }
sources:
  - id: <note>
    resource: <a public https:// URL, or /references/study-notes/<excerpt>.md>
    title: <Source title>
---

# Trigger

<The event or condition that starts the procedure.>

# Steps

1. <Step.>[^<note>]
2. <Step.>

[^<note>]: <Note title>
````

## Reference (study-notes excerpt)

A study-notes excerpt lives under `/references/study-notes/` and holds only the lines that ideas cite, cleaned: no
chat ids, no paths on anyone's machine, no personal names (decisions 0019 and 0021). Its `type` is `Reference`, so
OKF tools read it as a concept and the validator checks it like any other file.

````markdown
---
type: Reference
title: "Study notes: <subject>"
description: Use when checking what <idea title> cites from the author's study notes. <What the excerpt holds.>
tags: [study-notes, <tag>]
generated: { by: "<tool>/<model>", at: "<YYYY-MM-DDTHH:MM:SSZ>" }
sources:
  - id: <original>
    resource: https://<the public page the notes were written on, when there is one>
    title: "<Title> (<author>). <Licence>"
  - id: private-notes
    resource: the author's own study notes (not published; this file is the excerpt)
    title: Author's study notes
---

# Study notes: <subject>

<One paragraph: what the notes were written on, by whom ("the author"), and that only the lines below are published.>

## <Section name, so ideas can cite it by section>

- <A line of the notes, in the author's words.>
````

## Root index

````markdown
---
okf_version: "0.3"
title: <Bundle name>
description: <One sentence that states the scope of the bundle and when to use it.>
license: <SPDX expression, such as CC-BY-4.0>
---

# <Bundle name>

## Topics

* [Change over time](change-over-time/index.md) - <The folder's purpose from topics.yaml.>
* [Writing it down](writing-it-down/index.md) - <The folder's purpose from topics.yaml.>
````

## Directory index

An `index.md` below the bundle root has no frontmatter.

````markdown
# Change over time

<The folder's purpose from topics.yaml.>

## Idea

* [Hyrum's Law](hyrums-law.md) - Use when changing anything users or agents can see. People rely on all visible behaviour.
````

## Log

A `log.md` has no frontmatter.

````markdown
# Bank history

## <YYYY-MM-DD>

* **Creation**: Added [Hyrum's Law](change-over-time/hyrums-law.md) from the author's study notes.
````
