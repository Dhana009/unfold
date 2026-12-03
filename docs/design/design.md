# Design

**Status: Draft, reviewed once ([review.md](../review.md)), waiting for the owner** · Owner: the owner · Last checked: 2026-11-30

**For:** the owner, to agree before anything is built; then whoever builds phase 4
**What:** the whole flow on one picture, one real idea file, what the map lists, and the check against the owner's rules
**Why:** the owner's rule, 2026-10-28: "Design fully, then build once."

**Since 2026-12-03 the writing side is [design-v2.md](design-v2.md)** (select sentences, never retype); the reading side below is unchanged.

## The picture

```
 ONCE (when an idea is added)               EVERY SESSION
 ───────────────────────────                ─────────────
 The author's note                          Claude Code starts; code reads
    │                                       CLAUDE.md, whose @…/index.md
    ▼                                       line pulls in the map
 1. WRITER skill (model)                       │
    note → one idea file: frontmatter,         ▼
    text, each claim cites the note         5. MAP in context: topics only,
    │                                          ≤ ~100 lines, at any size
    ▼                                          │
 2. INDEX BUILDER (code)                       ▼
    rebuilds every index.md and the         6. AGENT gets a task (model);
    catalogue from the descriptions            picks words from the task
    │                                          │
    ▼                                          ▼
 3. CHECKER (code, validate.py)             7. SEARCH the catalogue (code);
    rules, links, sources                      it returns the matching
    │                                          "use when" lines; the agent
    ▼                                          opens 1–3 idea files
 4. The owner confirms                         │
    → verified: human:owner                    ▼
                                            8. READER rules (model): act on
                                               the full file, cite it, say
                                               what the bank does not cover
```

## Problem 2: finding one idea among lakhs (agreed with the owner, 2026-11-30)

**The problem:** an agent must find the one right idea among lakhs, quickly, with no model running at every search.
The owner: "Running the model on the system is a problem." Evidence for every choice: [research.md](../research.md).

| # | Part | Decision | Backed by |
|---|---|---|---|
| 1 | Map | Topics only, one line each, at most ~100 lines (a setting); always visible through the `@` line | Vercel; OpenAI |
| 2 | Questions per idea | About 10 "questions this idea answers", written once by the writer skill, stored as `x-unfold-questions` | Re-Invoke; doc2query; DeeperImpact |
| 3 | The writer's character | "Someone in the middle of a task who needs this idea but does not know its name"; fixed instructions every time | Re-Invoke Fig. 4 |
| 4 | Kinds of question | The name; a task in work words; a problem hit; a doubt or decision; other people's words; a comparison. Cover every part of the idea, no repeats | Doc2Query++; typed queries |
| 5 | Examples | A fixed set of good example questions in the writer skill | Promptagator (8 examples) |
| 6 | Filter | Only questions the idea really answers; code drops any question that does not find its own idea in the top 10 (round-trip check) | Doc2Query--; Re-Invoke §6.2 |
| 7 | Search | SQLite FTS5 with BM25 over title, "use when" line, questions and tags of ideas and case notes (sources are reached through footnotes, [0022](../decisions/finding/0022-search-ideas-not-sources.md)); top 10; no model | BM25, BEIR; SQLite |
| 8 | Before searching | The agent writes its real need in one short line and searches with that; fixed examples in the reader skill | Re-Invoke Fig. 5 |
| 9 | Who starts the search | Code, with every message (a `UserPromptSubmit` hook), top 5 lines; the agent may search again with its rewritten need | Vercel 56%; review 1 |
| 10 | Proof | A test with planted ideas before anything is used: see [plan.md](../plan.md), problem 2 tasks | Review 1 |

## Each step

| # | Step | Who | Reads | Writes | At 1 lakh ideas, reads per task |
|---|---|---|---|---|---|
| 1 | Write an idea file | model (writer skill) | one note | one idea file | — (once per idea) |
| 2 | Build the indexes | code (new, small) | every file's frontmatter | every `index.md` | — (after each change) |
| 3 | Check | code (`validate.py`) | every file | a report | — (after each change) |
| 4 | Confirm | The owner | one idea file | `verified` entry | — (once per idea) |
| 5 | Load the map | code (Claude Code) | `CLAUDE.md`, root `index.md` | nothing | ≤ ~100 lines, the same at any size |
| 6 | Match the task | model | the map | nothing | the map only |
| 7 | Search | code (word search over the catalogue file) then model | the catalogue (code); matching lines (model) | nothing | code: one file of 1 lakh lines in well under a second; model: ~10 lines, then 1–3 files |
| 8 | Act and cite | model (reader rules) | the opened files | the answer or the work | — |

**Why the index builder is code, not the writer:** the map must match the files exactly. Code does that the same way
every time; a model can drift. Upstream allows it: "Producers MAY generate `index.md` automatically" (SPEC §8). It
replaces the checker rule "every file is listed in its index" planned in [study.md](../study.md).

## One real idea file

From the author's study note `learning/knowledge-map/change-over-time/hyrums-law.md`. The text stays the owner's; only the top block and
the source marks are new.

```markdown
---
type: Idea
title: Hyrum's Law
description: Use when changing anything users or agents can see, such as a message, an output or a format.
  People rely on all visible behaviour, so keep it fixed or keep it hidden.
tags: [change-over-time, interfaces]
sources:
  - id: google-ch1
    resource: /study-topics/google-book/raw-notes/ch01-what-is-software-engineering.md
    title: Google book ch. 1, lines 21–22 and 78–100
  - id: notes
    resource: /study-topics/google-book/my-notes-and-review/my-notes-before-relearning.md
    title: Study notes before relearning
generated: { by: "claude-code/claude-opus-5-5", at: "2026-12-01T10:00:00Z" }
---

**Everyday example:** a shop gives a free carry bag with every purchase. …

With enough users, people rely on everything your code does, not only what you promised.[^google-ch1]
The author's note: "Whatever codes does people will rely on it, so only show what they want".[^notes]

## Applied: the one-job guard
…
```

After the owner confirms it, the writer adds: `verified: [{ by: "human:owner", at: "…" }]`.

## What the always-visible map lists (proposed, under review)

Designed for banks of lakhs of ideas from day one, so one design works at every size (the owner, 2026-11-30: "If there is no
scalability, then what is the purpose here?").

- **The map lists topics only, always:** at most ~100 lines (a number in settings), whatever the size of the bank.
- **Ideas are found by search:** code keeps one plain catalogue file, one line per idea (path, title, "use when…"
  line, tags). The agent searches it by word and gets back only the matching lines, then opens 1–3 idea files.
- **Why not walk the folders:** at 1 lakh ideas, 15 per folder means about 5 levels; a second routing level did not
  help in the 2026 paper ([research](../research.md), source 3). Folders stay for people and for the topic map.
- **Why a catalogue file, not `scan.py`:** `scan.py` opens every file on every search; one prepared file stays fast
  at 10 lakh lines. Still a plain file built by code, no database.
- **Why word search:** it beat meaning search in the 2026 study ([research](../research.md), source 5).
- **Risk:** the agent's words differ from the line's words. Mitigation: tags with other words; the agent tries 2–3
  words. If the trial still misses, add meaning search then, not before.

**What upstream OKF gives for scale:** an `index.md` per directory "to support progressive disclosure" (SPEC §8),
`scan.py`, which reads every frontmatter, and the note that "search indexes" may be consumers (SPEC §1). No tested
answer for very large bundles.

## Where a bank lives: two scopes, chosen per bank

Unfold does not fix one home. Each bank picks its scope when it is made, because some knowledge is needed by one
repository and some by every session. The owner, 2026-11-30: "sometimes it's only needed for that repository, other
repository doesn't need, sometimes it is needed for all the things. It's a decision we have to take at when you need
it."

| Scope | Where the bank sits | How the map reaches agents | Use when |
|---|---|---|---|
| **Repository** | A folder inside that repository | One `@…/index.md` line in the repository's `CLAUDE.md` | Only that repository's work needs it |
| **System** | A folder of its own, outside any repository | One `@…/index.md` line in the user's `~/.claude/CLAUDE.md` | Every session, in every repository, needs it |

This follows what Claude Code already has: project `CLAUDE.md` and user `~/.claude/CLAUDE.md`. Nothing new to
install for the scope itself.

**Cost to weigh when choosing System:** its map is loaded in every session everywhere, so it must stay small.

**Sources outside the bank:** an idea file may cite a note that lives elsewhere. The reader rules do not open paths
outside the bank root, so such a source is cited (title and path) but not opened. Whether the agent may open it is a
detail for the build.

## Checked against the owner's rules

| Rule | How the design meets it |
|---|---|
| One file, one job | One idea per file; writer, index builder, checker, lister: one job each |
| Flat until 15 files, then topic folders | Each topic folder holds at most 15 ideas; more means a new topic folder |
| A README in each folder | **Clash:** OKF's `index.md` already lists the folder. A README beside it would be a second home for the same list. Proposed: in the bank, `index.md` is the folder's README. Needs the owner's yes. |
| One home per thing | Each bank has one home, in its chosen scope; idea files link to notes, never copy them |
| Settings, not hard-coded values | The map size limit lives in a settings file |
| Code the owner can read | Python, Google style; the two upstream scripts already are |

## Decisions for the owner

1. ~~Where the bank lives~~: decided 2026-11-30, two scopes chosen per bank (above).
2. **The map:** topics only, always, plus a catalogue file searched by word (proposed above, under review).
3. **README clash:** inside a bank, `index.md` is the folder's README, built by code (proposed, under review).
