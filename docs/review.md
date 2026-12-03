# Reviews of the design

**For:** the owner and whoever changes the design
**What:** each fresh review of [design.md](design/design.md), as given, with what we checked afterwards

## Review 1, 2026-11-30 (fresh agent, read-only)

**Asked by the owner:** "first of all, let's get reviewed… this decisions".

**Verdicts**

| Item | Verdict | Main reason |
|---|---|---|
| Decision 2: topic map + word-searched catalogue | Holds with changes | Plain grep floods at 1 lakh (no ranking); the agent may never search (Vercel 56%); wording mismatch |
| Decision 3: index.md as the folder's README | Holds with small changes | Sub-folder index.md has no frontmatter and is rebuilt, so a folder has nowhere to say its purpose |
| Flow: the owner confirms each file | Does not hold at lakhs | 1 lakh files at a minute each is about 1,700 hours |
| Two scopes | Hold | Nothing says the search covers both banks when both are active |

**Changes it proposed**

1. A ranked, capped search (10–20 lines, words OR-matched, ranked by matches); the cap in settings.
2. The writer adds 3–5 questions the idea answers, in other words (doc2query, Nogueira et al. 2019).
3. A Claude Code `UserPromptSubmit` hook that searches the catalogue with each message and adds the top 5 lines, so
   code searches every time instead of the agent choosing to.
4. The checker flags near-duplicate descriptions (the wrong file was picked 29% of the time even with the right one
   present, research source 4).
5. One purpose line per topic, from one source file the builder reads.
6. Decide what "verified" means at scale.
7. Missing: a check that the catalogue matches the files; what the agent does on zero or too many hits.

**Contradictions it found in design.md:** step 7a opens "from the map", but a topics-only map lists no files; step
7b said `scan.py`; the size column was for 10,000, not lakhs. Fixed the same day.

**Solutions it named, checked by us**

| Solution | Checked | Result |
|---|---|---|
| Anthropic's Tool Search Tool | Read [the engineering post](https://www.anthropic.com/engineering/advanced-tool-use) and the docs (S1009, S1011) | Same problem, too many tools to list: only the search tool is loaded (~500 tokens); it finds 3–5 tools by regex or BM25 over names and descriptions. "Opus 4 improved from 49% to 74%" on Anthropic's own MCP tests; 85% fewer tokens. Vendor. |
| doc2query | Paper arXiv 1904.08375 (S1010) | Adding predicted questions to each passage before BM25 raised MS MARCO MRR@10 from 18.4 to 21.8 (doc2query) and 27.7 (T5 version), per a later survey. Independent. |
| SQLite FTS5 | Not checked | One file with ranking built in; an option if "no database" can bend |

**Test the reviewer proposed:** banks of 1,000, 10,000 and 100,000 ideas from the same field as the owner's notes; 40
planted ideas, each with 2 near-duplicate decoys; three questions per idea (shared words, paraphrase, task where the
idea applies but is not named); 10 questions with no answer; each run 3 times; with the hook and without. Pass lines
in its report: searches on task questions ≥ 90%; right idea returned ≥ 95% (shared words) and ≥ 75% (paraphrase);
right file opened ≥ 85%; decoy picked ≤ 10%; median lines returned ≤ 20; "not covered" on no-answer ≥ 80%; drop from
1,000 to 100,000 ≤ 10 points; search on 1,000,000 lines < 1 s.

## Review 2, 2026-11-30 (fresh agent, read-only): is a note self-contained?

**Asked by the owner:** "give it to review agent… is it self-contained?… What is the problem?… what is the solution?… I don't
know the format". Object: `samples/bank/change-over-time/boiled-frog.md`.

**Verdict:** not self-contained: 4 sources point to files on the owner's Mac; private context ("the one-job guard",
"build note 5", "system 1", "the weekly walk") is unexplained; two citations point at the wrong file or line; two stored
questions are not answered in the body. Root cause in `templates.md`: it told writers to cite notes outside the bank as
local file links (`file:` URIs).

**Problem and solution:** the problem is stated in one line; the solution is too vague; "when to use" is only in the top
block; "why it works" and "other options" are missing.

**Format recommended:** a short pattern form (Alexander's form as quoted by Fowler, *Writing Software Patterns*; the
Portland and Coplien forms): Everyday example, Problem, Solution, Why it works, Other options and limits, In practice,
Related, footnotes. Evidence: [Fowler](https://martinfowler.com/articles/writingPatterns.html),
[Diátaxis explanation](https://diataxis.fr/explanation/), [Matuschak, Evergreen notes](https://notes.andymatuschak.org/Evergreen_notes).

**Sources:** OKF allows `sources[].resource` to be a URL or a path in the bundle, with `references/` for copies.
*Software Engineering at Google* online is CC BY-NC-ND 4.0: cite the public URL and section, quote a sentence or two,
write the rest in our own words; never publish adapted chapter notes. Own study notes: publish a cleaned excerpt in
`references/study-notes/`. Set a content licence (for example CC-BY-4.0) separate from the Apache-2.0 code licence.

The reviewer's rewritten note is kept with the coordinator's conversation record; it becomes the model for the template
once the owner agrees the format.
