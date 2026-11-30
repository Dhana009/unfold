# Source check: Automatic checks

**What:** every quote and every claim with a source mark, checked against the source it cites. Method: citation
precision, after ALCE (Gao et al., EMNLP 2023). **Checked by:** a separate agent that did not write the note, 2026-12-01.

## Problems
| # | Section | Quote or claim (a few words) | Mark | Verdict | Why (quote the source's words) |
|---|---|---|---|---|---|
| 1 | In practice: the one-job guard | "each file must do one job and stay under a size limit" | [^guard-intro] [^guard-n17] | partly | The introduction says "each file should do one job and stay under a size limit". The same notes, under "Still open for the build", say: "'One job per file' is a rule (note 6), but the guard only warns on it". So the guard blocks on size but only warns on one job. "Must" overstates the one-job part. Note 17 does back "On each save by the coding agent". |

## Counts
Items: 41 · supported: 40 · partly: 1 · not in source: 0 · wrong mark: 0 · excerpt not in original: 0 · no mark: 0

- **Book quotes:** every quote from chapter 8 was found word for word on the live page, under the section its footnote names. That includes "doesn't double", "roughly 90% of its rules could be automatically verified", "can't (yet!)", the matrix line and the opt-out line. All five section links resolve.
- **Tool quotes:** the Ruff, Black, Pylint (W0102), isort, mypy and Pyright quotes and claims match their own pages.
- **Author's lines:** every excerpt quoted from the author's notes appears in the author's original notes, including "spell checker, the agent will fix it" and "I never use these tools… I don't have context about these tools". The study card's table, worksheet and "connects to" lines match the excerpt file.
- **Labels:** the two lines that are the note's own reasoning (the cost of checking by hand as the company grows, and the limit drawn from step 5) are both labelled as such.

## Re-check after fix pass 3 (2026-12-01)

## Problems
| # | Section | Quote or claim (a few words) | Mark | Verdict | Why (quote the source's words) |
|---|---|---|---|---|---|
| none | | | | | |

## Counts
Items: 42 · supported: 42 · partly: 0 · not in source: 0 · wrong mark: 0 · excerpt not in original: 0 · no mark: 0
