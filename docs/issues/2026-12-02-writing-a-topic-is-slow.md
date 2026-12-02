# Writing a topic with unfold-write is slow: 23 minutes for 12 pages

**Status: Partly fixed (21 min against 23; target 6–8 not met)** · Reported by: a lead session, for the owner · Date: 2026-12-02

## What happened

One agent used the `unfold-write` skill to add the topic "Reviewing work" to the owner's bank
(`bank/reviewing-work/`): 12 idea pages, 1 case page, an index, and 22 source excerpts copied
into `bank/references/reviewing-work/`. The result is good: `validate.py --complete` gives 102 files, 0 errors,
0 warnings, and a separate checker found and the writer fixed 22 claims stronger than their sources.

It took **22.8 minutes** (17:55:55 to 18:18:44 UTC). The owner: "23 minutes means too slow… very, very slow".

## Where the time went (measured from the agent's own transcript)

* **378 model turns.** Tool time was close to zero (75 shell calls, 38 reads, 10 web fetches, all fast).
* **54 Write calls and 68 Edit calls, one after another.** Every file was typed out by the model, including the 22 source
  excerpts that already existed as files in the research folder the topic was written from.
* **One checker run of about 4.5 minutes** (the coverage check of skill step 8), then the 22 fixes it found were made as
  many small edits, one per turn.
* Page writing ran from 18:00:50 to the last page edit at 18:18:26: writing and fixing overlapped the whole run.

## Proposed fixes (for the Unfold lead to decide)

1. **Copy source excerpts with a command, not by retyping.** When an excerpt already exists as a file, the skill copies
   it (`cp`, then a small edit to its header) instead of writing it out.
2. **Write pages side by side.** Pages of one topic do not depend on each other; the skill can split them across 3–4
   writer subagents, then build the index once.
3. **Check side by side, fix in one pass per page.** Run the coverage check per page in parallel, and apply each page's
   fixes in one rewrite of that page rather than many small edits.
4. **Measure it.** Time the next topic of similar size; the estimate after these changes is 6–8 minutes (not measured).

## Smaller follow-up from the same run

Adding the topic pushed 5 search questions of older pages out of the top 10 (ranks 11–15): A good test, Review, Small
PRs, and two on Docs next to code. Before, all 407 questions ranked in the top 10. They need rewording
(`roundtrip.py`). By the skill's rule they are dropped, not reworded (`roundtrip.py --drop`).

## What was changed (2026-12-02)

1. `scripts/copy_excerpt.py` copies excerpts that already exist as files, many in one command (SKILL step 5.6).
2. SKILL step 2.8 plans for speed; step 3 "Side by side" splits the ideas across up to 4 writer helpers.
3. SKILL step 3.8 runs the coverage checks side by side and fixes each note in one rewrite.
4. SKILL step 9 reports the run's start, end and file count. Step 4.11 now drops failing questions, never rewords them.

## Timed rerun (same topic, same sources, scratch copy of the bank)

**20.9 minutes** from start to the last check (18:27:43 to 18:48:35 UTC), against 22.8. The result passed: 0 errors,
0 warnings, 533 of 533 questions in the top 10. Where the time went (file times):

| Phase | Minutes | Note |
|---|---|---|
| Read sources, copy excerpts, plan | 4.5 | the 12 excerpts were copied in 5 seconds |
| 4 helpers write 13 ideas side by side | about 11 | the slowest part: each helper still writes 3 to 4 long pages one after another |
| 4 coverage checks side by side | 2 | was 4.5 for one checker |
| Fix each note in one rewrite | 3 | was 68 small edits |
| Round trip, indexes, validate | under 1 | |

Copying and parallel checks worked; writing is still the bottleneck. Parallel helpers cut waiting, not work: each helper
reads the skill, plan and sources again, so the cost stays the same or rises a little.

**Next to try:** one writer helper per idea (13 at once instead of 4), which would bring writing to about the time of
one page. Not yet measured.

**Gaps the rerun found in the skill:** `roundtrip.py --drop` also removes questions from older notes that the new notes
now outrank (6 older notes here), and the skill does not say whether that is allowed; no help for cleaning a long
private note (about 40 KB); "the author" can mean two people in one source; "the original note" is unclear when the
sources are several files; the root description's idea count goes stale.
