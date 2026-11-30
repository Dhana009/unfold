---
type: Idea
title: Hyrum's Law
description: Use when changing anything users or agents can see, such as a message, an output or a format. People rely on all visible behaviour, so keep it fixed or keep it hidden.
tags: [change-over-time, interfaces, compatibility, promises, observable-behaviour, implicit-dependencies, hash-ordering]
x-unfold-questions:
  - "What is Hyrum's Law?"
  - "I want to reword an error message my tool prints; is that safe if other scripts or agents read it?"
  - "We changed an output format slightly and someone's script broke, though we never promised that format; why?"
  - "Users will depend on any behaviour they can observe, promised or not; should a new tool expose its internal details?"
  - "Why do users depend on behaviour we never documented or promised?"
  - "What is the difference between what my code promises and what people actually rely on?"
  - "Once a block message is out, can we still reword it, or will people already rely on its exact words?"
  - "With many users relying on whatever my code visibly does, how do I keep its inside free to change?"
  - "Why are customers angry when a shop stops a free extra it never promised?"
  - "Will an agent that relies on the exact words of a guard's block message break if we reword it?"
  - "Can my program rely on the order in which a hash set or dictionary gives back its items?"
generated: { by: "claude-code/claude-opus-5-5", at: "2026-11-30T18:45:00Z" }
sources:
  - id: swe-ch1
    resource: https://abseil.io/resources/swe-book/html/ch01.html#hyrumapostrophes_law
    title: "Software Engineering at Google (Titus Winters, Tom Manshreck, Hyrum Wright; O'Reilly, 2020), ch. 1 by Titus Winters, What Is Software Engineering?: Hyrum's Law. CC BY-NC-ND 4.0"
  - id: swe-ch1-hash
    resource: https://abseil.io/resources/swe-book/html/ch01.html#example_hash_ordering
    title: "Software Engineering at Google (Titus Winters, Tom Manshreck, Hyrum Wright; O'Reilly, 2020), ch. 1 by Titus Winters, What Is Software Engineering?: Example: Hash Ordering. CC BY-NC-ND 4.0"
  - id: study-notes
    resource: /references/study-notes/google-book-ch01.md
    title: "Author's study notes on ch. 1: Hyrum's Law, the section Notes written from memory"
  - id: card
    resource: /references/study-notes/google-book-ch01.md
    title: "The author's study card for Hyrum's Law, in the ch. 1 study notes: the section Study card: Hyrum's Law (everyday example, what it says, applied to the guard, worksheet, connects to)"
  - id: guard-intro
    resource: /references/study-notes/one-job-guard-build-notes.md
    title: "Author's build notes for the one-job guard: the introduction (a guard they were building)"
  - id: guard-size
    resource: /references/study-notes/one-job-guard-build-notes.md
    title: "Author's build notes for the one-job guard: the section The size decision"
  - id: guard-n3
    resource: /references/study-notes/one-job-guard-build-notes.md
    title: "Author's build notes for the one-job guard: the section Note 3: Hyrum's Law, the block message"
  - id: map-notes
    resource: /references/study-notes/google-book-ch01.md
    title: "The author's study cards for the ideas the Hyrum's Law card links to (front door, able to change): the section The ideas the Hyrum's Law card links to, in the ch. 1 study notes"
  - id: swe-ch1-tldr
    resource: https://abseil.io/resources/swe-book/html/ch01.html#tlsemicolondr
    title: "Software Engineering at Google (Titus Winters, Tom Manshreck, Hyrum Wright; O'Reilly, 2020), ch. 1 by Titus Winters, What Is Software Engineering?: TL;DR 4. CC BY-NC-ND 4.0"
  - id: guard-n17
    resource: /references/study-notes/one-job-guard-build-notes.md
    title: "Author's build notes for the one-job guard: the section What the guard does (note 17)"
---

**Everyday example:** a shop gives a free carry bag with every purchase. It was never promised. Customers stop
bringing bags; the day the shop stops, people are angry, though nothing promised was broken.[^card]

## Problem

When many people use your code, they rely on everything it does that they can see, not only on what you promised. So any
behaviour they can see becomes hard to change later, even if you never promised it.[^card] Such behaviour includes a
message that an agent learns to look for[^card] and the order in which a hash-based set gives back its
items[^swe-ch1-hash]; an output format is our own example. The author's own note: "Whatever codes does people will rely
on it, so only show what they want".[^study-notes]

*Software Engineering at Google* calls this Hyrum's Law: "With a sufficient number of users of an API, it does not
matter what you promise in the contract: all observable behaviors of your system will be depended on by
somebody."[^swe-ch1] The same words are the book's fourth summary point.[^swe-ch1-tldr] The book compares it to entropy: it can be reduced, but "it can never be eradicated". Even good
engineers, good intentions and code review do not make users keep only to the published contract. Being clear about
what an interface promises gives its owner some freedom, but how hard a change is also depends on how useful users
find some behaviour they can observe. "Given enough time and enough users, even the most innocuous change will break
something".[^swe-ch1]

The book's example is the order of a hash-based set. Put the words apple, banana, carrot, durian and eggplant into a
Python set and print them: they come out as durian, carrot, apple, eggplant, banana, an order nobody chose. Most
programmers know that a hash table's order is not obvious; few know whether their hash table means to keep that order
forever.
There are good reasons to change it: attacks that flood a hash table with chosen data (hash flooding) make an
unpredictable order safer, and better hash algorithms change the order. Yet, by Hyrum's Law, programmers will write
programs that depend on the order if they can. Code can even pass the dependency on without knowing it: a library that
puts values into the reply of a remote call (an RPC) in hash order leaves its callers depending on that
order.[^swe-ch1-hash]

## Solution

Show users only what they need and keep everything else hidden.[^card] Our reasoning, from the card's worksheet
("So we keep fixed…") and the guard's rule for its message: treat whatever they can see as something you will
keep.[^card] [^guard-n3] Step by step, as far as the sources go:

1.  **List what your code shows its users.** This step is our own reasoning from the law itself: "all observable
   behaviors of your system will be depended on by somebody".[^swe-ch1] So count every behaviour someone can observe,
   promised or not. The book's example of such behaviour is the order of results from a hash table[^swe-ch1-hash]; the
   card's example is the guard's message[^card]; output formats are our own example. Users are not only people: a coding
   agent or another program that reads your output relies on it too.[^card]
2. **Hide what users do not need.** Our reasoning: a behaviour nobody can see cannot be relied on, so it stays free to change. The
   book: "If users cannot depend on such things, your API will be easy to change."[^swe-ch1] The author's words: "only
   show what they want".[^study-notes]
3. **Keep what you show fixed.** For each visible thing that someone will rely on, decide to keep it as it is: the
   card's worksheet asks this for each thing the code shows ("So we keep fixed…"), and the guard's rule does it for
   its message ("Once it's out, we keep its wording fixed").[^card] [^guard-n3] Our own addition: write the decision
   down. Fill in the worksheet below, one row per visible thing.
4.  **When a change is worth making anyway, count what it will break.** Sooner or later something makes a change
   valuable: efficiency, security, or room for later changes. Then weigh that value against the pain of breaking your
   users.[^swe-ch1-hash] The book says your analysis of the change "must incorporate the difficulty in investigating,
   identifying, and resolving those breakages."[^swe-ch1]
5. **Do not build on behaviour you were never promised, unless your code is short-lived.** The book's answer to "Can I assume a particular output
   sequence for my hash container?": for short-lived code, with no change to the hardware, the language runtime or the
   data structure, the assumption is fine; if you do not know how long your code will live, or cannot promise that
   nothing you depend on will change, it is wrong.[^swe-ch1-hash]

Who keeps the list of visible behaviour, and how often it is reviewed, the sources do not say.

**Worksheet: what your code shows its users, and what you keep fixed.** The example row is the study card's
own.[^card]

| What it shows its users | Will someone rely on it? | So we keep fixed… |
|---|---|---|
| (example) the one-job guard's block message | yes, agents read it | its wording |

## Why it works

Our reasoning: users can rely only on what they can see, and hiding the rest takes it out of their reach, so the inside
stays free to change. The book says that if users cannot depend on a behaviour, the interface "will be easy to
change".[^swe-ch1] Our reasoning again: keeping visible behaviour fixed prevents the breakage instead of finding it
later. Hyrum's Law says the breakage would come: "all observable behaviors of your system will be depended on by
somebody", and with enough time and users "even the most innocuous change will break something".[^swe-ch1] The shop's
free bag shows the same thing: nothing promised was broken, yet people were angry, because they had come to rely on what
they saw.[^card]

## Other options and limits

- **Rely on the written promise (the contract) alone.** Not enough: with enough users "it does not matter what you
  promise in the contract". Clear promises still help: they give the owner "some flexibility and freedom", but they do
  not stop people relying on the rest.[^swe-ch1]
- **Make the behaviour random, so nobody can depend on it.** Some languages shuffle hash order between library
  versions, or even between runs of the same program. This still leaves surprises: some code uses the shuffled order
  as a poor random-number generator, and removing the shuffle would break it.[^swe-ch1-hash]
- **Depend on unpromised behaviour anyway.** For a short-lived program this causes no technical problem. For code meant
  to last it is a risk: "given enough time, something will make it valuable to change" that behaviour. The book's
  saying: "It's programming if 'clever' is a compliment, but it's software engineering if 'clever' is an
  accusation."[^swe-ch1-hash]
- **Limit of this idea:** Hyrum's Law can be reduced, never removed: "We can mitigate it, but we know that it can never
  be eradicated."[^swe-ch1] Our own reasoning, not the sources': the idea says to keep visible behaviour fixed or
  hidden; it does not say which behaviour a given tool should show. That stays a decision for each tool.

## In practice: the one-job guard's block message

The one-job guard is a small program the author was building that checks each file a coding agent saves: each file
should do one job (the guard warns when a file has two) and stay under 2,000 lines (the guard blocks at 2,000 or
more).[^guard-intro] [^guard-n17] [^guard-size] What the guard
shows when it blocks is its message, in the author's words:
"split the work based on the one job per file not by line counts".[^guard-n3] If an agent or another add-on learns to
look for those words, rewording them breaks it.[^card]

The rule, which the author picked from two that the teaching agent wrote: "The guard shows a short message. Once it's
out, we keep its wording fixed, because people will rely on it."[^guard-n3]

**Decided 2026-11-17:** the wording stays. "Not by line counts" is about how to split a file: by job. The 2,000 is only
the size limit, not a way to split.[^guard-n3] On the message, the author: "See, we told not by lines counts… the message is not by line counts, means like that is not
line counts, that's max aimum we can allow".[^guard-n3]

## Related

- **Front door:** Hyrum's Law is why the front door is kept small.[^card] The front door: others use a part only
  through one small door, and everything else stays private, so the inside can change freely; whatever shows at the
  door, people will rely on.[^map-notes]
  (Not yet in this bank.)
- **Able to change** is what Hyrum's Law limits.[^card] Code is sustainable when you can edit it so it works again
  after something around it changes, without breaking everything, at a fair cost; what others rely on is hard to
  change.[^map-notes]
  (Not yet in this bank.)

[^swe-ch1]: Software Engineering at Google, ch. 1, Hyrum's Law
[^swe-ch1-hash]: Software Engineering at Google, ch. 1, Example: Hash Ordering
[^study-notes]: Author's study notes on ch. 1: Hyrum's Law, [Notes written from memory](/references/study-notes/google-book-ch01.md#notes-written-from-memory)
[^card]: The author's study card for Hyrum's Law, in the ch. 1 study notes: [Study card: Hyrum's Law](/references/study-notes/google-book-ch01.md#study-card-hyrums-law)
[^guard-intro]: Author's build notes for the one-job guard, [the introduction](/references/study-notes/one-job-guard-build-notes.md#study-notes-build-notes-for-the-one-job-guard)
[^guard-size]: Author's build notes for the one-job guard, [The size decision](/references/study-notes/one-job-guard-build-notes.md#the-size-decision)
[^guard-n3]: Author's build notes for the one-job guard, [Note 3: Hyrum's Law, the block message](/references/study-notes/one-job-guard-build-notes.md#note-3-hyrums-law-the-block-message)
[^map-notes]: The author's study cards for front door and able to change, in the ch. 1 study notes: [The ideas the Hyrum's Law card links to](/references/study-notes/google-book-ch01.md#the-ideas-the-hyrums-law-card-links-to)
[^swe-ch1-tldr]: Software Engineering at Google, ch. 1, TL;DRs, point 4
[^guard-n17]: Author's build notes for the one-job guard, [What the guard does (note 17)](/references/study-notes/one-job-guard-build-notes.md#what-the-guard-does-note-17)
