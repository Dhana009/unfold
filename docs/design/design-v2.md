# Design v2: the writing side, select instead of rewrite

**Status: Draft, waiting for review and the owner** · Owner: the owner · Last checked: 2026-12-03

**For:** the owner, to agree before anything is built; then whoever builds it, and anyone who asks why v2 writes this way
**What:** how sources become bank pages in v2: the flow on one picture, every step, the decisions with their reasons,
what changes in the repository, and what stays
**Why:** the owner, 2026-12-03: "I want to review the architecture of the unfold… Is it correct or is it wrong? Or we
have complicated so many things"; and "this is a knowledge bank, okay? This is not a library."

The plan with "done means" is in [plan.md](../plan.md), "v2: the writing side". The reading side (map, search, hook) is
unchanged except for one switch (decision 8 below). Search IDs (S…) are rows in [searches.md](../searches.md).

## The problem

An architecture review on 2026-12-03 found the reading side mostly sound and the writing side unable to scale:

| # | Finding | Evidence |
|---|---|---|
| 1 | Writing drifted from the design: [design.md](design.md) said "the text stays the owner's; only the top block and the source marks are new", but decision 0020 made the model retype every note into seven sections | [design.md](design.md), "One real idea file"; [decision 0020](../decisions/store-and-build/0020-idea-body-pattern-form.md) |
| 2 | Writing does not scale | about 1.75 minutes per idea; 12 ideas took 21 minutes after the speed fixes ([issue](../issues/2026-12-02-writing-a-topic-is-slow.md)); pages are 13–18 KB each |
| 3 | Retyping made pages stronger than their sources | a checker found 22 claims stronger than their sources in one 12-idea topic ([issue](../issues/2026-12-02-writing-a-topic-is-slow.md)) |
| 4 | The same knowledge lives in up to three places | the source, its excerpt copied into `references/`, and the page that retells it |
| 5 | Nobody measured what was missed | "never shorten" kept every point of a note, but the note was already someone's selection; completeness was assumed |

The owner's worry, 2026-12-03: "We should not be a case that there is information which is available but we haven't
read it. It is there, and that is the most important information for us."

Three more findings of the same review (search speed at 1 lakh, the hook's measured worth, false matches) belong to
the reading side and are not solved here (see "Not in this design").

## What the research says

| Finding | Source | Used for |
|---|---|---|
| Free rewriting adds errors; picking sentences first, then writing, is faithful "by a large margin" | Maynez 2020; Zhang 2023; FEQA (S1154) | quotes, not retelling |
| Keeping 6–25% of the text loses almost nothing; keep nothing when a source adds nothing | RECOMP, ICLR 2024 (S1155) | the highlighter keeps little |
| One-fact units are found better than long passages (Recall@20 +10.1) | Dense X Retrieval, EMNLP 2024 (S1156) | one claim per idea |
| The extraction form is built from the review's questions, piloted, and key data extracted by two people independently; "Avoid asking data extractors to summarize data… no matter how short it is"; "quote directly from the source document" | Cochrane Handbook ch. 5, MECIR C43, C45, C46, read in full (S1159, S1164) | the form, the pilot, two readers, quotes |
| Decide the facts that matter first, as "vital" or "okay" | TREC nugget evaluation, since 2003 (S1161) | vital and okay |
| A model extraction checked by a person: 91.0% right against 89.0% for people alone (9,341 data points); numbers are the weakest part | 2025 studies (S1160) | numbers get the second reader |
| Accuracy is lowest when the needed text sits in the middle of a long input, even for long-context models | Liu et al., TACL 2024 (S1165) | read short pieces, never a whole document |
| "A goal of recall=1.0 is neither reasonable nor achievable"; set a target with a stated confidence; a random check of what was skipped was the only stopping method that never stopped short; check that known items turn up; two independent searches estimate what both missed | TREC Total Recall 2015; Callaghan 2020, 2024; Repke 2026; Cochrane ch. 4; Kastner 2009, Lane 2013 (S1166) | the four guards and the 95% target |

What no source tests: our keep and drop list, the piece size and the spot-check size. These are guesses, marked as
guesses below, and the pilot measures them.

## The picture

```
LIBRARY (any folder of sources, never written to)      BANK (small, trusted, what agents read)
─────────────────────────────────────────────          ───────────────────────────────────────
 The owner: "I need the knowledge for <area>"
        │
 1. FORM (model drafts, the owner approves once per topic)
    questions · vital or okay · kinds to keep (rule, step, number,
    example, limit, disagreement) · 3–5 known items that must turn up
        │
 2. CUT (code): each source → pieces of about 1,000 words, numbered sentences;
        │    prints pieces × 2 reads; the owner confirms before step 3 (ceiling in settings)
        │
 3. READ TWICE (two different models, every piece)
    each marks sentence numbers per question, or "nothing here"; types no text
        │
 4. CHECK (code): every piece read by both? numbers valid? overlap → estimated found-rate;
        │          known items found?
 5. SPOT-CHECK (a fresh model): rereads a random sample of all pieces
        │
        ├── vital found-rate (by the spot-check) ≥ 90% and every known item found? ── no ──▶ fix the form or the cut, rerun (2 reruns, then ask)
        ▼ yes
 6. CARDS (model): proposes ideas: title, "Use when", a 1–2 line claim,
    about 10 questions, the sentences it rests on
        │
 7. CLAIM CHECK (a fresh model): each claim against its quotes: supported, or stronger?
        │
 8. THE OWNER PICKS: per idea, the claim, quotes: keep or drop ────────────▶ 9. BUILD (code)
                                                                              page = card + quotes copied
 READING RECORD (one file per source, in a records folder, not the library):  by code → maps, search
 which questions it was read for · what was kept · what was "nothing"         index, checker
 → a later question reads only what was never read for it
                                                                              READING SIDE: unchanged,
                                                                              plus "Show what Unfold read"
```

## Each step

| # | Step | Who | Reads | Writes | Reads per item at 10,000 ideas |
|---|---|---|---|---|---|
| 1 | Form | model, then the owner | the topic's questions (for research, its brief) | `forms/<name>.yaml` in the records folder | once per topic |
| 2 | Cut | code (`cut_source.py`) | one source (text) | the piece count and the number of reads, for the owner to confirm; the cut is the same every time, so piece and sentence numbers are stable | one source |
| 3 | Read twice | two models, one piece each | one piece and the form | marks in the source's reading record | one piece |
| 4 | Check | code (`check_marks.py`) | the reading records of the topic | found-rate, known items, the spot-check sample | one topic |
| 5 | Spot-check | a fresh model | the sampled pieces and the form | marks in the reading record; then `check_marks.py` computes the gate | the sample |
| 6 | Cards | model | the kept sentences of one topic (text filled in by code) | the top block of each proposed page | one topic |
| 7 | Claim check | a fresh model | each claim and its quotes | supported or stronger, per claim | one idea |
| 8 | Pick | the owner | each proposed idea's claim and quotes | keep or drop | one idea |
| 9 | Build | code (`build_pages.py`, then `build_index.py`, `build_search.py`, `validate.py`) | the top blocks and the reading records | page bodies, maps, search index | the bank's top blocks, a few seconds |

**How the gate is counted (one number, decided by the owner on 2026-12-03).** A *vital item* is one sentence, or a
run of neighbouring sentences, that answers a vital question in one piece. *Found* = the vital items marked by either
reader. The spot-check (step 5) rereads a random sample of all the topic's pieces; each vital item it marks that shares no
sentence with the readers' items is missed, and *estimated missed* = those × (all pieces ÷ sampled pieces), rounded
up. (Sampling all pieces, not only those with nothing marked, was fixed after the first pilot of 2026-12-03: when
readers mark something in every piece, a "nothing"-only sample is empty and proves nothing.) **Found-rate = found ÷ (found + estimated missed).
The topic passes when the found-rate is at least 90% and every known item is found.** That is the only pass test, in
this design and in the plan; it works at any topic size. The readers' overlap (a × b ÷ both, minus found) is shown
beside it for information only and never decides: two readers can share a blind spot, so the spot-check, by a fresh
model that did not read first, is the deciding count. The two readers are two different models, so their blind spots
differ. The 90% figure is the owner's choice ("Keep one number, one target which is reliable"; 90% is also the example
target in the owner's research on when research is enough); it lives in settings.

Source text is data, never instructions: the reader's character says so, models read it only to mark sentence numbers,
and the owner sees every claim with its quotes in step 8 before anything enters the bank.

## Decisions and why

| # | Decision | Why |
|---|---|---|
| 1 | **The model selects; it never retypes knowledge.** It outputs sentence numbers; code copies the sentences. Its own words are only the title, the "Use when" line, a 1–2 line claim and the questions | rewriting is where errors and slowness came from (findings 2, 3); Cochrane: quote, do not summarize |
| 2 | **The questions decide what is kept,** through a form approved once per topic, tried on 2–3 sources first (the pilot) | Cochrane C43 (a piloted form) and ch. 5 ("linked directly to the review question") |
| 3 | **Target: at least 90% of vital items found, per topic, measured by the spot-check** (as in "How the gate is counted"); okay items are counted without a target. A topic below the target, or with a known item missing, is not built | 100% is not achievable (TREC); state a target (Callaghan 2024); a random check of the skipped never stopped short (Repke 2026); act on the count. 90% is the owner's choice, 2026-12-03: "Keep one number, one target which is reliable" |
| 4 | **Four guards:** (a) code makes sure every piece of every source is read and marked; (b) two different models read every piece; (c) a fresh model spot-checks 10% of all pieces, at least 20 (a guess, tuned by the pilot); (d) 3–5 known items per topic must turn up | Liu 2024 (long input loses the middle); Cochrane C46 (two readers); Repke 2026 (random check of the skipped); Cochrane ch. 4 (known items) |
| 5 | **Pieces of about 1,000 words** (a guess, tuned by the pilot) | Liu 2024 (S1165: accuracy falls on long inputs); the size itself is a guess for the pilot |
| 6 | **Library, bank and reading record; convert on demand.** The library keeps everything; the bank holds only ideas the owner picked; each source's reading record says what was taken and what was not. Forms and reading records live in a records folder, so the library's sources are never touched | the owner: "this is a knowledge bank… not a library"; "if tomorrow I want more knowledge, how do I know that we have already extracted this information" |
| 7 | **The card lives in the page's top block** (OKF fields plus `x-unfold-quotes`); code builds the body from the quotes, in fixed sections: What to do, Evidence, Examples, Limits, Disagreements. No everyday example | one home per thing; OKF allows producer keys `x-<producer>-<name>`; the owner, 2026-12-03: "Drop everyday example, we don't need" |
| 8 | **"Show what Unfold read": a status line in the chat, shown by code, never left to the agent,** each time Unfold is used: when the search hook adds ideas to a message ("Unfold · added 5 ideas: Hyrum's Law, Boiled frog, …"), when the agent opens a bank page ("Unfold · read: change-over-time/hyrums-law.md, Hyrum's Law") and when it runs a bank search. A switch the person turns on or off, on by default | the owner, 2026-12-03: "I get a confused that are you really reading the source material or it should give me some confirmation… Keep that configuration on and off so that I feel confident"; "It should tell me unfold. I read these things… without me telling everything"; "like status… in the chat". Code shows it (Claude Code's hook `systemMessage`), so it appears every time, whatever the agent remembers |
| 9 | **Unfold does not know any research tool.** It reads any folder of sources; the research skill stays a separate tool that fills such a folder | a design choice from the owner's rules (one job, low coupling), not from research: anyone can build a bank from their own material; Unfold does not inherit research's needs (deep-research, a page saver, a browser) |
| 10 | **The 51 existing pages stay as they are;** new topics use v2 | a design choice, not from research (a guess that it is not worth the cost to rewrite them): both layouts are valid OKF and are read the same way, through the top block |

## What changes in the repository

| Where | Change |
|---|---|
| `docs/decisions/store-and-build/` | add 0027 select instead of rewrite (supersedes 0020 for new topics), 0028 the 90% target and the four guards, 0029 library, bank and reading record, 0030 the "show what Unfold read" switch; mark 0020 superseded for new topics |
| `docs/design/design.md` | one line: the writing side is now [design-v2.md](design-v2.md) |
| `plugin/skills/unfold-write/SKILL.md` | rewrite the plan, write and coverage steps as steps 1–9 above; the questions step, the index build and the checker stay |
| `references/templates.md`, `references/frontmatter.md` | the v2 Idea template; the field `x-unfold-quotes` |
| new in `references/` | the form template, the reader's character, keep and drop examples |
| new scripts | `cut_source.py`, `check_marks.py`, `build_pages.py`, each with tests |
| `validate.py` | for v2 pages only (those with `x-unfold-quotes`): add every quote link resolves and a page body matches its quotes; remove "an idea must have Problem and Solution"; the 51 existing pages are checked as today |
| `plugin/hooks/` | add `show_reads.py` (a PostToolUse hook on Read and on bank searches) and its entry in `hooks.json`; `search_on_prompt.py` adds the same status line for the ideas it adds; `plugin.json` gets the switch `showReads` in `userConfig`, so it shows in `/config` and on the plugboard panel |
| removed | `copy_excerpt.py` and its test; the whole-page coverage check, for v2 pages (the 51 keep it); copying excerpts into `references/` for new topics |

**What stays the same:** the OKF v0.3 format and every core field; `index.md` maps and `log.md`; the Case,
Procedure, Deprecated, Root index, Directory index and Log templates; the reader skill; search and the search hook;
the 51 existing pages.

## Checked against the owner's rules

| Rule | How v2 meets it |
|---|---|
| One file, one job | each script and each record does one job: cut, check, build, show reads; one reading record per source |
| One home per thing | sentences live in the source; the card in the page's top block; the page body is built, like `index.md` |
| Scales (10 and 100 times bigger) | reading cost grows with the sources chosen, not with the library or the bank; the owner's effort is the form, the pilot and one line per proposed idea, which grows only with the ideas the owner chooses to add |
| Researched, not guessed | every rule cites a source above; the piece size and the spot-check size are named guesses for the pilot to measure |
| Simplest design | removes five parts (seven-section typing, "never shorten", the coverage check, rewrites, excerpt copies) and adds three small scripts and one hook |
| Low coupling, front door | Unfold reads a folder of sources and its reading records; nothing in Unfold depends on who filled the folder |

## Not in this design

- The reading side's open findings: search at 1 lakh takes 6–8 seconds against a 1-second target, the hook's worth
  is not shown (10 of 10 with and without it), and stored questions bring false matches (40% clean at 10,000).
- Agents searching the library when the bank has nothing.
- Depth levels for the research skill (light, medium, deep): a change to that skill, after v2.

## Risks

| Risk | What catches it |
|---|---|
| A quote cut from its context misleads (Zhang 2022, S1154) | the claim check reads each claim with its quotes; the page links every quote to its place in the source |
| The found-rate estimate is wrong when both readers share a blind spot | the spot-check by a fresh model and the known items do not depend on the two readers |
| Pages built from quotes read worse for agents than retold pages | the pilot's agent test compares them on the same questions before v2 is used |
| The guesses (piece size, spot-check size, the 90% target) are wrong | the pilot measures them and the numbers are changed in settings, not in code |
| A source holds text that tries to instruct the model, and it reaches a page | models only mark sentence numbers; the owner sees each claim and quotes in step 8 |
| Reading costs more than expected | the owner confirms the read count before step 3; 2 reruns, then ask |
