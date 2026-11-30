# Source check: Boiled frog

**What:** every quote and every claim with a source mark, checked against the source it cites. Method: citation
precision, after ALCE (Gao et al., EMNLP 2023). **Checked by:** a separate agent that did not write the note, 2026-12-01.

## Problems
| # | Section | Quote or claim (a few words) | Mark | Verdict | Why (quote the source's words) |
|---|---|---|---|---|---|
| 1 | Solution, step 6 | "A count that falls to 0 while people are working means the thing it counts has stopped: treat it as broken" | [^guard-n12] | partly | The source says this about one number only: "guard checks per day (0 while agents work means the guard is down)". The note turns it into a rule for every count. |
| 2 | In practice | "The one-job guard is a small program … each file must do one job and stay under 2,000 lines" | none | no mark | This is a fact about the author's guard, but it has no footnote. It is supported by the guard build notes ("each file should do one job and stay under a size limit"; "A file must be under 2,000 lines"), so adding [^guard-size] would fix it. |
| 3 | Related, Rule vs tip | "a rule is a strict 'must' … The guard's block at 2,000 lines is a rule; the earlier 'warn, don't block' treated the limit as advice" | none | no mark | These are facts about the guard, but they have no footnote. Note 6 of the build notes backs them: "a rule is less than 2000 lines". The size decision says "A hard limit replaced an earlier 'warn, don't block' rule for size". |

Checks that passed:
- **Book quotes:** all quotes from chapter 1 match the text word for word. That covers Scale and Efficiency and summary points 5, 6 and 10.
- **Excerpt quotes:** every quote from the author's original notes was found there. One quote, "we just warn it", leaves out the words "our file underlines,". The "…" before it already shows that a cut was made.
- **Labels:** every "Our reasoning" and "Our own advice" line is labelled.

## Counts
Items: 44 · supported: 41 · partly: 1 · not in source: 0 · wrong mark: 0 · excerpt not in original: 0 · no mark: 2

## Re-check after fix pass 3 (2026-12-01)

## Problems
| # | Section | Quote or claim (a few words) | Mark | Verdict | Why (quote the source's words) |
|---|---|---|---|---|---|
| 1 | Problem | "Take a guard, a small program that checks each file a coding agent saves and blocks a file that breaks a rule" | none | no mark | The wording is general, but it describes the guard and cites nothing. The build notes support it: "The guard checks the files a coding agent writes" (introduction) and "On each save by the coding agent… 2,000 lines or more blocks" (note 17). The same claim is cited later, in In practice. |
| 2 | Solution, step 4 | "The 'when' is part of the fourth question, so it belongs to whoever decides" | [^act] | partly | The card only asks "(4) who decides, and when?" It never says the timing is left to whoever decides. That part is the note's own inference, and it is not labelled as such. |
| 3 | Other options and limits | "the sources leave the schedule to whoever decides" | [^act] | partly | The card says "When the count is looked at is not set yet" and asks "who decides, and when?" So the schedule is open, but no source says it is left to the decider. This is the same unlabelled inference as item 2. |

## Counts
Items: 51 · supported: 48 · partly: 2 · not in source: 0 · wrong mark: 0 · excerpt not in original: 0 · no mark: 1
