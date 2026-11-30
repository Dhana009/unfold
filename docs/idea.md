# The idea

**Status: Draft** · Owner: the owner · Last checked: 2026-11-30

**For:** anyone who wants the idea behind Unfold and how we reached it
**What:** the owner's raw idea, in his words, then the path from the first question to this idea

## The raw idea, in the owner's words (2026-11-30)

> "the index has to be visible to the agent all the time and reference should be links. Okay, so there is a short
> map where the agent sees, and one idea for one file is for one idea, and a word search for the rest on the folder
> tree always shows each file starts with a one-line description. So, where you have a clear description of what
> that file is."

In short:

1. **A short map, always visible to the agent.** Each line links to one file and says when to use it.
2. **One file per idea,** starting with a one-line description and its source.
3. **Word search for anything the map does not show.**

## How we got here (2026-11-30, one discussion)

1. **The starting point.** The owner's study notes, kept in a private study folder: 64 study-topic files and 50 knowledge-map files. The
   first question was how to turn them into a bank of short, single-idea notes, each linked to its source.
2. **The tools people built.** About 45 GitHub repositories build "LLM wikis" from Karpathy's April 2026 pattern
   (nashsu/llm_wiki, claude-obsidian, basic-memory and others). They mostly keep everyday notes up to date.
3. **The owner named the real problem.** "No, it's not that the agent cannot find. It can find by reading all this… it
   should reach it easily, even when there are hundreds of things." And: "This is a knowledge bank which doesn't
   change every day." So the question became how to store and index fixed knowledge.
4. **The field has a name: progressive disclosure.** A short map first, the full file only when needed. Picking the
   file from the map is called routing (in Claude's skills, triggering).
5. **The evidence.** Vercel, OpenAI, two 2026 papers and an independent test point the same way: a map the agent
   always sees, one plain file per idea, word search for the rest ([research](research.md)).
6. **The format already exists.** Google's Open Knowledge Format (OKF v0.3) defines the files and the index, and
   its official repository ships two Claude Code skills. The site okf.md is one developer's guide, not official.
7. **The decision** (every decision after this, with its reasons: [decisions/](decisions/README.md)). The owner: "Let's copy and remove all the things, and whatever we need, and let's build our own
   version." The name Unfold comes from progressive disclosure.
