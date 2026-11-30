# Plan

**Status: Draft** · Owner: the owner · Last checked: 2026-11-30

**For:** the owner and any agent working on Unfold
**What:** the phases, in order, each with "done means"; one phase at a time, each discussed with the owner first

| Phase | What | Done means | State |
|---|---|---|---|
| 1. Set up | Repository, name, problem, need, idea, research, clone of the official OKF repository | The owner has read these files and said yes | done, 2026-11-30 |
| 2. Study | What each part of the official skills does; a keep / cut / change list | The owner has agreed the list ([study.md](study.md)) | done, 2026-11-30 |
| 3. Design | One page: the map, one idea file, how an agent finds and opens it; checked against the owner's rules | The owner has agreed the page | done, 2026-11-30 ([design.md](design.md)) |
| 4. Build | Copy, cut and change the skills into a Claude Code plugin; a checker; tests | Tests pass; a fresh reviewer has looked | built; problem 2 tasks below |
| 5. Trial | 4 of the owner's notes as idea files; 10 real questions with and without the map | The bank answers more right than without | now: the 4 sample notes |
| 6. Convert | All the notes, once | Every note has a home; the checker passes | later |

## Where we are now (read this first after a break)

The owner's request: turn the study notes into a fixed bank agents reach quickly, even at lakhs of ideas, with proven
methods, not invented ones. Rules for every note: decision 0020 (pattern form, no summarizing, intent kept and checked by a
separate agent, complete with exact pointers, split by idea). Public repository: 0019 and 0021.

| Step | State |
|---|---|
| Problem 1 (store and build) | done |
| Problem 2 (find at lakhs): T1–T10, T10b | done; T10b to be run again on the real bank |
| Note format, split rule, clean-up of the 4 samples | done |
| Fix pass on the 4 samples from their intent checks | done: all checks pass |
| Intent checks again | done: no content missing in any of the 4 ([samples/coverage/](../samples/coverage/README.md)) |
| Source check (every quote matches its source) | done: 147 of 169 supported, 0 made up ([samples/source-check/](../samples/source-check/README.md)) |
| Fix pass 2: the 20 loose claims and exact pointers | done; re-check 183 of 187, last 4 fixed |
| First group: Boiled frog's neighbours, Boiled frog split by idea | done: 9 notes, GROUP1 PASS; last quote check 370 of 386, 0 made up, 16 small unmarked lines open |
| Leaner plan: excerpts out of search (0022) and remove the Hyrum tag patch; two slips into the writer's rules; batches of ~10 with one check and one fix | agreed ("yes", 2026-12-01); step 1 (0022) done: 0022 PASS; step 2 done (writer rules 11–12; decision 0024); step 3: batch 2 (10 notes the bank already points to) now; 31 cards left before it (29 ideas, 2 trials) |
| 0022: source excerpts out of search, with a test | after that |
| The rest of the 50 notes; agent test again; T11 review; T12 the owner decides | later |

Still open: where the converted bank lives; the licence for the notes' text; what "checked by the owner" means at lakhs.

## Problem 2 tasks (finding), agreed design in [design.md](design.md)

| ID | Task | Who | Needs | Done means |
|---|---|---|---|---|
| T1 | Write the final problem 2 design | Coordinator | — | In design.md (done, 2026-11-30) |
| T2 | Proof scripts for workers A and B, written before they start | Coordinator | T1 | Scripts fail before the work (baseline) |
| T3 | Writer skill: the questions step (character, 6 kinds, ~10 questions, fixed examples from the owner's ideas, `x-unfold-questions`) | Worker A | T2 | The 3 sample ideas carry questions; validate passes |
| T4 | Round-trip check: drop questions that do not find their own idea in the top 10 | Worker A | T3, T5 | Script and tests |
| T5 | Search builder (ideas → one SQLite FTS5 file) and search command (words → top 10, cap in settings) | Worker A | T2 | Tests; search finds the 3 samples |
| T6 | Reader skill: "write your real need in one line, then search", with fixed examples | Worker A | T5 | Skill text and examples |
| T7 | Map: topics only; checker warns past the line limit (a setting) | Worker A | T2 | Test |
| T8 | Automatic search hook: each message → top 5 idea lines | Worker A | T5 | Hook and test |
| T9 | Test bank: filler from a free public set with ready-made questions; 10 of the owner's ideas planted with 2 look-alikes each; 35 test questions written blind (never seeing T3's questions) | Worker B | T2 | Files in `trials/`; counts checked |
| T10 | Run the test: plain BM25 vs BM25 + questions, at 10,000 and 1 lakh; one table | Worker B | T3–T5, T9 | The table, with found, missed, look-alike, speed |
| T10b | Agent test: real Claude Code sessions get work tasks with the plugin's hook on; do they open the right note? (raised by a side agent, 2026-11-30: T10 tests search only, not whether agents use it) | Worker | T10 | Share of tasks where the agent opened the right note, with and without the hook |
| T11 | Check both workers' proof myself; a fresh reviewer reads design beside the result | Coordinator | T8, T10 | Proof output shown; review saved in review.md |
| T12 | The owner reads the table and decides | The owner | T11 | The owner's words recorded |

**Order:** A (T3–T8) and B's bank (T9) can run side by side: separate folders (`plugin/` and `trials/`), and B must
not see A's questions anyway. T10 waits for both.

## Open question for phase 3: the map at our size

The evidence for an always-visible map comes from small maps: Vercel's about 2 pages, OpenAI's about 100 lines. With
one line per idea, 1,000 ideas make a map of about 1,000 lines, far bigger than anything tested. Longer text makes
agents worse, and choosing gets worse with more options (76% right out of 4, 49% out of 32). So at our size the map
will probably list topics, and word search does the rest. No study has tested that setup, and one paper found a
second layer of maps did not help ([research](research.md), sources 3 and 4).

- **Phase 3** decides what the always-visible map lists: every idea, or topics only.
- **Phase 5** tests it at a realistic size, comparing at least: (a) a topic map plus word search, (b) a map of every
  idea, (c) no map.

Raised by a side agent's note, 2026-11-30.
