---
status: "accepted"
date: 2026-12-03
decision-makers: the owner
consulted: Claude (coordinator), fresheyes reviewers (design review unfold-v2-design, passed round 4)
informed: builders of Unfold
---

# The model selects sentences; code copies them; the model never retypes knowledge

## Context and Problem Statement

Writing a 12-idea topic took 21 minutes after the speed fixes, almost all of it a model typing 13–18 KB pages, and a
checker found 22 claims stronger than their sources in one topic ([issue](../../issues/2026-12-02-writing-a-topic-is-slow.md)).
Decision 0020 had made the model retype every note into seven sections; the first design said "the text stays the
owner's". How should a source become a bank page so that it scales and never says more than the source?

## Decision Drivers

* Pages never stronger than their sources
* Writing time that grows with what is chosen, not with page length
* Changing the page layout later must not mean retyping every page

## Considered Options

* Select: the model marks sentence numbers; code copies the sentences into the page
* Keep 0020: the model retypes each note into seven sections
* Summaries: the model writes a short summary per idea

## Decision Outcome

Chosen option: "Select", because rewriting is where the errors and the time came from, and every source we found
says to extract before writing. The model's own words are only the title, the "Use when" line, a 1–2 line claim and
the questions. The page body is built by code from the quotes, in fixed sections: What to do, Evidence, Examples,
Limits, Disagreements; no everyday example (the owner, 2026-12-03: "Drop everyday example, we don't need"). This
supersedes [0020](0020-idea-body-pattern-form.md) for new topics; existing pages keep the 0020 form.

### Consequences

* Good, because a quote cannot be stronger than its source, and the claim line is checked against its quotes
* Good, because a new page layout is one script change and a rebuild
* Bad, because pages read as evidence, not as a story; the pilot's agent test checks agents answer as well

### Confirmation

`validate.py` checks that every v2 page body matches its quotes; the v2.4 pilot (plan.md) compares agent answers
with today's pages on the same 16 questions.

## Pros and Cons of the Options

### Select

* Good, because Cochrane ch. 5: "Avoid asking data extractors to summarize data into uncoded text, no matter how short it is"
* Good, because an extraction step before writing improves faithfulness "by a large margin" (S1154)
* Bad, because a quote cut from its context can mislead (Zhang 2022), so the claim check reads claim and quotes together

### Keep 0020

* Good, because pages read well
* Bad, because 21 minutes per 12 ideas and 22 overstated claims

### Summaries

* Good, because short
* Bad, because a general summary drops what a question needs (S1162) and still invents

## More Information

Design: [design-v2.md](../../design/design-v2.md). Sources: S1154, S1155, S1159, S1164 in [searches.md](../../searches.md).
