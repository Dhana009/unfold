---
type: Idea
title: Docs rot
description: Use when writing, changing or relying on a document, such as a README or a design page. Documents without owners go stale, so change them with the code in the same PR, give each an owner and a last-checked date, review them, and delete or mark the dead ones.
tags: [writing-it-down, documentation, stale, owner, freshness, obsolete, readme]
x-unfold-questions:
  - "What does docs rot mean?"
  - "I'm changing how a script works; when should I update its README?"
  - "Our README describes steps that no longer work and people keep following them; how do we stop this?"
  - "Should I delete an old design page that nobody updates, or leave it where it is?"
  - "How do we keep documentation from going stale or out of date?"
  - "Is a short 'this no longer works' note on an old page better than saying nothing?"
  - "Who should own a document, and how do we record when it was last checked?"
  - "How long can a page go untouched before someone should review it?"
  - "Why does an agent follow outdated instructions in a README without questioning them?"
  - "What reviews should a new document get before people rely on it?"
generated: { by: "claude-code/claude-opus-5-5", at: "2026-11-30T18:45:00Z" }
sources:
  - id: swe-ch10-like-code
    resource: https://abseil.io/resources/swe-book/html/ch10.html#documentation_is_like_code
    title: "Software Engineering at Google (Titus Winters, Tom Manshreck, Hyrum Wright; O'Reilly, 2020), ch. 10 by Tom Manshreck, Documentation: Documentation Is Like Code. CC BY-NC-ND 4.0"
  - id: swe-ch10-reviews
    resource: https://abseil.io/resources/swe-book/html/ch10.html#documentation_reviews
    title: "Software Engineering at Google (Titus Winters, Tom Manshreck, Hyrum Wright; O'Reilly, 2020), ch. 10 by Tom Manshreck, Documentation: Documentation Reviews. CC BY-NC-ND 4.0"
  - id: swe-ch10-when
    resource: https://abseil.io/resources/swe-book/html/ch10.html#whocomma_whatcomma_whencomma_wherecomma
    title: "Software Engineering at Google (Titus Winters, Tom Manshreck, Hyrum Wright; O'Reilly, 2020), ch. 10 by Tom Manshreck, Documentation: WHO, WHAT, WHEN, WHERE, and WHY. CC BY-NC-ND 4.0"
  - id: swe-ch10-deprecating
    resource: https://abseil.io/resources/swe-book/html/ch10.html#deprecating_documents
    title: "Software Engineering at Google (Titus Winters, Tom Manshreck, Hyrum Wright; O'Reilly, 2020), ch. 10 by Tom Manshreck, Documentation: Deprecating Documents. CC BY-NC-ND 4.0"
  - id: study-notes
    resource: /references/study-notes/google-book-ch10.md
    title: "Author's study notes on ch. 10: Documents rot, the section Notes written from memory"
  - id: card
    resource: /references/study-notes/google-book-ch10.md
    title: "The author's study card for Docs rot, in the ch. 10 study notes: the section Study card: Docs rot (everyday example, what it says, applied to the guard, worksheet, connects to)"
  - id: doc-notes
    resource: /references/study-notes/doc-templates.md
    title: "Author's study notes on document templates: the section Revision: keeping documents alive"
  - id: guard-intro
    resource: /references/study-notes/one-job-guard-build-notes.md
    title: "Author's build notes for the one-job guard: the introduction (a guard they were building)"
  - id: guard-size
    resource: /references/study-notes/one-job-guard-build-notes.md
    title: "Author's build notes for the one-job guard: the section The size decision"
  - id: guard-n21
    resource: /references/study-notes/one-job-guard-build-notes.md
    title: "Author's build notes for the one-job guard: the section Note 21: the guard's README"
  - id: map-notes
    resource: /references/study-notes/google-book-ch10.md
    title: "The author's study card for the idea the Docs rot card links to (docs next to code): the section The idea the Docs rot card links to, in the ch. 10 study notes"
  - id: guard-n17
    resource: /references/study-notes/one-job-guard-build-notes.md
    title: "Author's build notes for the one-job guard: the section What the guard does (note 17)"
---

**Everyday example:** an old notice still on the board misleads everyone who reads it.[^card]

## Problem

Documents go stale. *Software Engineering at Google*: "Documents without owners become stale and difficult to
maintain"[^swe-ch10-like-code], and over time "documents become stale, obsolete, or (often)
abandoned."[^swe-ch10-deprecating] The author's own note is two words: "Documents rot".[^study-notes]

Our own reasoning, not the book's words: a stale document can be worse than none, because it still looks right. The book
warns against "leaving something that seems authoritative but no longer works".[^swe-ch10-deprecating] Agents make this
worse: in the study notes, "Agents trust stale docs completely". This point is the study notes', not the
book's.[^doc-notes] Our reasoning from it: an agent that reads a README follows its steps as written.

## Solution

Keep each document alive the way you keep code alive: it changes with the code, someone owns it, it carries a date, it
is reviewed, and it is removed or marked when it dies.[^card] Step by step, as far as the sources go:

1. **Update the document with the code, in the same change (the same PR).** The author's note: "Avoid by updating the
   readme with code".[^study-notes] The book lists, among the ways documentation should be treated as code, that it
   should "change with the code it documents".[^swe-ch10-like-code]
2.  **Give each document an owner.** The book: "Like code, documents should also have owners."[^swe-ch10-like-code] The
   author's note: "Add owners and dates".[^study-notes]
3.  **Write on the document when it was last checked.** The book's WHEN: if the date is not recorded for you, "make sure
   to note the date on which the document was written (or last revised) on the document itself."[^swe-ch10-when] The
   book on freshness dates, in its own words: "At Google, we often attach “freshness dates” to documentation. Such
   documents note the last time a document was reviewed, and metadata in the documentation set will send email reminders
   when the document hasn’t been touched in, for example, three months." The book's example line is ``freshness: {
   owner: `username` reviewed: '2019-02-27' }``.[^swe-ch10-deprecating]
4. **Have it reviewed three ways.** A technical review, for accuracy, usually by a subject expert such as a teammate; an
   audience review, for clarity, by someone unfamiliar with the domain, such as someone new to the team; a writing
   review, for consistency, often by a technical writer or a volunteer. Even one reviewer is better than
   none.[^swe-ch10-reviews]
5.  **Delete dead documents, or mark them obsolete.** When a document no longer serves any purpose, "either remove it or
   identify it as obsolete (and, if available, indicate where to go for new information)." Even for a document nobody
   owns, a note that "This no longer works!" is more helpful than saying nothing.[^swe-ch10-deprecating] The author's
   note: "Delete the unwanted files".[^study-notes]

How long a document may go untouched before a review: the book gives three months as its own example ("for example,
three months"), not as a fixed rule.[^swe-ch10-deprecating] The author's study card reads it as "Google sends a
reminder after three months untouched".[^card] Our own check of the sources this note cites: they set no other period.

**Worksheet: each document, its owner and its date.** Fill one row per document; the example row is the study
card's own.[^card]

| Document | Owner | Last checked | Updated when |
|---|---|---|---|
| (example) the one-job guard's README | the author | the date | in every PR that changes the guard |

## Why it works

An owner and a date give someone a reason, and a reminder, to look again. The book: owners of a dated document "have an
incentive to keep that freshness date current", which makes it "a low-cost means to ensure that a document is looked
over from time to time"; adding the owner to the date as a "Last reviewed by..." line led more teams to use
it.[^swe-ch10-deprecating] Our own reasoning: changing the document in the same change as the code keeps it from falling
behind the code. Tied into the engineering workflow, documentation "will often improve over time": its readers use it
and report when it does not work.[^swe-ch10-reviews] Our reasoning, from the book's point that even "This no longer
works!" helps more than saying nothing[^swe-ch10-deprecating] and the study notes' point that agents trust stale docs
completely[^doc-notes]: a dead document that is removed or marked obsolete stops misleading readers, people and agents
alike.

## Other options and limits

- **Leave documents unowned, in one shared place anyone may edit.** Google tried this with its internal wiki: with no
  true owners, many documents became obsolete. When Google moved important documentation under the same source
  control as the code, with owners, the documentation "began to dramatically improve" (see Related, Docs next to
  code).[^swe-ch10-like-code]
- **Leave a dead document where it is.** It still looks authoritative and misleads everyone who reads it, like the old
  notice on the board.[^swe-ch10-deprecating] [^card]
- **Let only the writer check the document.** The book: if you want to "test" whether your documentation works, "you
  should generally have someone else review it."[^swe-ch10-reviews]
- **Limits of this idea:** documents with different owners can still conflict; then pick one canonical document and
  merge or deprecate the others. Tools to measure a document's accuracy or freshness "have still not caught up". And
  updating code and its documentation in the same change is, even at Google, "a practice for which we're still trying
  to improve adoption".[^swe-ch10-like-code]

## In practice: the one-job guard's README

The one-job guard is a small program the author was building that checks each file a coding agent saves: each file
should do one job (the guard warns when a file has two) and stay under 2,000 lines (the guard blocks at 2,000 or
more).[^guard-intro] [^guard-n17] [^guard-size] The author's study card applies the idea to it: the guard's README carries an owner and a last-checked date, and is
updated in the same PR as the guard.[^card]

Why the README matters, in the author's words: "if you want your code to be maintained… all your files will be… doing
one job and you get maintenance… [the guard] automatically block them; they don't write too big files". The author
asked whether a README is "the document of that particular module": yes. It says what the module does, its front door
(the one entry point others use), its label (the list of what it needs) and its owner, and the top README points to
each. On the build list: the guard's README, with a top that says who, what, why, when and where.[^guard-n21]

## Related

- **Docs next to code** prevents docs rot.[^card] Docs next to code: documentation lives in source control beside
  the code it describes, with owners and reviews, and changes in the same PR as that code.[^map-notes]
  (Not yet in this bank.)

[^swe-ch10-like-code]: Software Engineering at Google, ch. 10, Documentation Is Like Code
[^swe-ch10-reviews]: Software Engineering at Google, ch. 10, Documentation Reviews
[^swe-ch10-when]: Software Engineering at Google, ch. 10, WHO, WHAT, WHEN, WHERE, and WHY
[^swe-ch10-deprecating]: Software Engineering at Google, ch. 10, Deprecating Documents
[^study-notes]: Author's study notes on ch. 10: Documents rot, [Notes written from memory](/references/study-notes/google-book-ch10.md#notes-written-from-memory)
[^card]: The author's study card for Docs rot, in the ch. 10 study notes: [Study card: Docs rot](/references/study-notes/google-book-ch10.md#study-card-docs-rot)
[^doc-notes]: Author's study notes on document templates, [Revision: keeping documents alive](/references/study-notes/doc-templates.md#revision-keeping-documents-alive)
[^guard-intro]: Author's build notes for the one-job guard, [the introduction](/references/study-notes/one-job-guard-build-notes.md#study-notes-build-notes-for-the-one-job-guard)
[^guard-size]: Author's build notes for the one-job guard, [The size decision](/references/study-notes/one-job-guard-build-notes.md#the-size-decision)
[^guard-n21]: Author's build notes for the one-job guard, [Note 21: the guard's README](/references/study-notes/one-job-guard-build-notes.md#note-21-the-guards-readme)
[^map-notes]: The author's study card for docs next to code, in the ch. 10 study notes: [The idea the Docs rot card links to](/references/study-notes/google-book-ch10.md#the-idea-the-docs-rot-card-links-to)
[^guard-n17]: Author's build notes for the one-job guard, [What the guard does (note 17)](/references/study-notes/one-job-guard-build-notes.md#what-the-guard-does-note-17)
