# Plan

**Status: Draft** · Owner: the owner · Last checked: 2026-12-03

**For:** the owner and any agent working on Unfold
**What:** the phases, in order, each with "done means"; one phase at a time, each discussed with the owner first

| Phase | What | Done means | State |
|---|---|---|---|
| 1. Set up | Repository, name, problem, need, idea, research, clone of the official OKF repository | The owner has read these files and said yes | done, 2026-11-30 |
| 2. Study | What each part of the official skills does; a keep / cut / change list | The owner has agreed the list ([study.md](study.md)) | done, 2026-11-30 |
| 3. Design | One page: the map, one idea file, how an agent finds and opens it; checked against the owner's rules | The owner has agreed the page | done, 2026-11-30 ([design.md](design/design.md)) |
| 4. Build | Copy, cut and change the skills into a Claude Code plugin; a checker; tests | Tests pass; a fresh reviewer has looked | built; problem 2 tasks below |
| 5. Trial | 4 of the owner's notes as idea files; 10 real questions with and without the map | The bank answers more right than without | done, 2026-12-01: agent test on the full bank (see below) |
| 6. Convert | All the notes, once | Every note has a home; the checker passes | done, 2026-12-01: 39 notes and the guard case note |

## Where we are now (read this first after a break)

The owner's request: turn the study notes into a fixed bank agents reach quickly, even at lakhs of ideas, with proven
methods, not invented ones. Rules for the 39 converted notes: decision 0020 (pattern form, no summarizing, intent kept and checked by a
separate agent, complete with exact pointers, split by idea). New topics follow v2 ([design-v2.md](design/design-v2.md), below), which supersedes 0020 for them once the owner agrees. Public repository: 0019 and 0021.

| Step | State |
|---|---|
| Problem 1 (store and build), problem 2 (find at lakhs) | done |
| All the owner's notes converted (39 notes and the guard case note) | done, 2026-12-01: in the owner's private bank repository, each with a meaning check and a quote check |
| Agent test on the full bank (16 blind questions) | done: with the plugin, the right note was opened 12 of 12; without, 10 of 12; no false alarms in either |
| Unfold trimmed to 4 sample notes; pushed (private) | done |
| The owner: make Unfold public, the notes' licence, which notes the owner marks checked (0023) | waiting for the owner |

Still open: where the converted bank lives; the licence for the notes' text; what "checked by the owner" means at lakhs.

## Problem 2 tasks (finding), agreed design in [design.md](design/design.md)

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

## v2: the writing side (from 2026-12-03)

Design: [design-v2.md](design/design-v2.md). One phase at a time; each proven before the next.

| Phase | What | Done means | State |
|---|---|---|---|
| v2.1 Record | design-v2.md; decisions 0027–0030 in the MADR template; 0020 marked superseded for new topics | a fresh review (fresheyes) passes its bar; the owner says yes | done, 2026-12-03: fresheyes passed (17 of 17 fixed); the owner said "yes" |
| v2.2 Code | `cut_source.py`, `check_marks.py`, `build_pages.py`, `show_reads.py` and the `showReads` switch; `validate.py` changes; `copy_excerpt.py` removed | every test names the harm it prevents; `python3 -m pytest -q tests` and the linter pass | done, 2026-12-03: 169 of 169 tests pass (1 slow test deselected); ruff and pylint (Google pylintrc, project line length) clean |
| v2.3 Skill | `unfold-write` rewritten around steps 1–9; the form template, the reader's character, keep and drop examples; the v2 Idea template | the skill, run on 3 sources of the pilot's topic, leaves the output of each of steps 1–9 (form, marks, check report, cards, pages) and `validate.py` passes on that bank | done, 2026-12-03: 3 sources, 6 pieces; gate passed at 96.8% (30 found, 1 estimated missed, 3 of 3 known items) after one form fix; claim check made 2 of 3 claims smaller; validate 0 errors, 2 warnings (W116: the author's own report has no public link, open); 67 of 67 questions in the top 10. Fixes found and made: the spot-check samples all pieces; known-item phrases never from titles; leading Markdown marks stripped; numbered list items kept whole |
| v2.4 Pilot | the "Reviewing work" topic again, from the same sources as the 21-minute run | the gate in design-v2.md passes: the vital found-rate, measured by the spot-check, is at least 90% and every known item is found; the agent test (the same 16 blind questions on v2 pages and on today's pages) gets no fewer right; time at most 10 minutes against 21 (proposed; the owner confirms at v2.1); a hook-add, a page-open and a search "Unfold · read" line each seen in a real session | partly done, 2026-12-03: 15 library sources, 20 pieces, 60 reads; gate passed at 94.6% (140 found, 8 estimated missed, 5 of 5 known items); 20 ideas, the owner kept all 20; claim check made 3 of 20 smaller; validate 0 errors, 0 warnings; time 12.3 minutes from first read to last claim (missed the 10-minute target; grouping and cards took 6 of it). Agent test (16 new blind tasks written from the 14 old idea pages, because the old 16 had no reviewing-work task; the real bank isolated): right page opened 10 of 14 on v2 pages and 10 of 14 on today's pages; cited 4 against 5; no false alarms in either. Open: the status lines in a real session; findings for v2.5: wrapped lines cut into sentence fragments, table rows built as one line, the agent test leaked the system-scope bank until isolated Matched rerun (the owner's yes, after a side agent showed the first run read fewer sources): the old run's 27 sources (14,307 words, 32 pieces), after the cutter fix; gate 92.2% (214 found, 18 estimated missed, 5 of 5 known items); 16 ideas; claim check made 3 of 16 smaller; validate 0 errors, 0 warnings; 14.6 minutes against 21 (1.02 against 1.47 minutes per 1,000 words read); agent test: right page opened 11 of 14 (today's pages 10 of 14), cited 8 of 14 (today's 5 of 14). Open: quotes point at sentence numbers, so an edited source or cutter can make a plain rebuild copy different sentences (only --check catches it) |
| v2.5 Review and release | fresheyes review of the code and skill; change note; version 0.4.0 | the review passes its bar; the owner says yes | review done, 2026-12-03: strong fresheyes review (w-3b683dea) fixed 19 findings in 3 rounds; the owner closed it at round 4 when quote pairing kept failing; the guard was rebuilt on per-quote fingerprints and a medium review (w-8bc7b6fb) passed in round 2; 184 of 184 tests, ruff and pylint clean; change note written; agent test over 4 runs level (10.75 against 10.5 of 14). Waiting: the owner's yes to 0.4.0 |
