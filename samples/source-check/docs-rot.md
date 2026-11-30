# Source check: Docs rot

**What:** every quote and every claim with a source mark, checked against the source it cites. Method: citation
precision, after ALCE (Gao et al., EMNLP 2023). **Checked by:** a separate agent that did not write the note, 2026-12-01.

## Problems
| # | Section | Quote or claim (a few words) | Mark | Verdict | Why (quote the source's words) |
|---|---|---|---|---|---|
| 1 | Problem | "in the author's words, 'Agents trust stale docs completely'" | [^doc-notes] | partly | The cited excerpt supports it: "'Agents trust stale docs completely.' This line is the author's own, not the book's." The words do appear in the author's original notes. But there they sit at the end of an unquoted revision list headed "Revision (taught 2026-11-15)", which the teacher taught: "...three reviews (technical, audience, writing). Agents trust stale docs completely." The original does not show that the author wrote or said this line. So the claim that it is the author's own words goes further than the original does. The idea is still the notes' and not the book's, so that part holds. |

## Counts
Items: 38 · supported: 37 · partly: 1 · not in source: 0 · wrong mark: 0 · excerpt not in original: 0 · no mark: 0

## Re-check after fix pass 3 (2026-12-01)

## Problems
| # | Section | Quote or claim (a few words) | Mark | Verdict | Why (quote the source's words) |
|---|---|---|---|---|---|
| 1 | Solution (worksheet) | "the example row is the study card's own", row "(example) the one-job guard's README" | [^card] | partly | The card's row reads "(example) the guard's README", and the author's original card says the same. The note added "one-job", so the row is not word for word the card's own. |
| 2 | Why it works | adding the owner as a "Last reviewed by..." line "led more teams to use it" | [^swe-ch10-deprecating] | partly | The book says only that it "led to increased adoption as well". It never mentions teams, so "more teams" goes further than the source. |

## Counts
Items: 42 · supported: 40 · partly: 2 · not in source: 0 · wrong mark: 0 · excerpt not in original: 0 · no mark: 0
