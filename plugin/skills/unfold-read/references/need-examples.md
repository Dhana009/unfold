# Need examples: from a long request to its real need

**For:** the `unfold-read` skill, step 2.1 "Write the real need".
**What:** worked examples of turning a long request, with its background story, into the one-line need that you search
with.
**Why:** a search on the whole story matches the story's words, not the need. Re-Invoke (arXiv 2408.01875, Fig. 5)
extracts the user's intent first, with 3 worked examples, so that it "can be easily understood without extra context
information" (`docs/decisions.md` D14).

How to write a need line:

- One short line, in plain work words: what has to be done or known.
- Drop the story: who asked, what happened yesterday, how the person feels, names of files that only matter later.
- Keep the words that name the thing: the kind of work, the object, the constraint.
- Several needs: one line each, and search with each line on its own.

## Example 1: a long request with one need

**Request:** "So last week I set up three Claude workers in separate worktrees to build the settings page, and it went
fine for the first hour. Then two of them both edited the same CSS file, one of them ran out of context halfway
through, and when I came back the next morning nothing was merged and I could not tell who had done what. I spent the
whole morning reading terminal scrollback. Before I try this again tomorrow, what should I set up?"

**Need:** keep track of what each parallel agent worker did and stop two workers from editing the same file

## Example 2: a long request with one need, hidden in a complaint

**Request:** "I'm learning SQL joins for the third time now. Every time I watch a video it makes sense, and two weeks
later I sit down to write a query at work and I can't remember whether a left join keeps the rows from the left table
or the right one. I tried making notes but I never reread them. My manager wants a report by Friday that pulls
customers with no orders."

**Need:** remember what a left join keeps so it sticks without rereading notes

## Example 3: a long request with two needs

**Request:** "The agent that writes our weekly summary has started making things up. Yesterday it said a pull request
was merged when it was still open, and the week before it quoted a number from a dashboard that does not exist. My
team lead saw it and now nobody trusts the summary. I also noticed the run takes forty minutes now instead of five,
probably since we added the extra repositories in October. I need this fixed before the Monday review."

**Need:** stop an agent from stating facts it did not check against the source
**Need:** find why an agent run got eight times slower after adding more repositories

## Example 4: a short request that is already a need

**Request:** "How do I write a commit message for a change that only renames files?"

**Need:** write a commit message for a rename-only change
