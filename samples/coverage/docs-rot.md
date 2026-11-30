# Coverage check: Docs rot

**What:** every point of the original note, and where it is in the new note. Method: atomic facts, after FActScore
(Min et al., EMNLP 2023). **Checked by:** a separate agent that did not write the note, given only the two texts,
2026-11-30.

## Intent
The original says documents without owners go stale, and lists how to keep them alive: change them with the code, give each an owner and a date, review them, and delete or mark dead ones. It applies this to the one-job guard's README. Kept: every claim, the example, the worksheet and the link are in the new note. The new note adds the book's own wording and sources, and it labels the author's points and its own reasoning separately from Google's.

## Facts
| # | Fact from the original | Where now (note, section, a few quoted words) | Status |
|---|---|---|---|
| 1 | Level 3 | (card header) | header |
| 2 | Belongs to system 6 | (card header) | header |
| 3 | Status: Active | (card header) | header |
| 4 | Owner: the author | (card header) | header |
| 5 | Last checked 2026-11-17 | (card header) | header |
| 6 | Up link to the System 6 README | (card header) | header |
| 7 | Everyday example: an old notice still on the board misleads everyone who reads it | docs-rot, top: "an old notice still on the board misleads everyone who reads it" | kept |
| 8 | Documents without owners go stale | docs-rot, Problem: "Documents without owners become stale and difficult to maintain" | kept |
| 9 | Keep them alive | docs-rot, Solution: "Keep each document alive the way you keep code alive" | kept |
| 10 | Update them with the code, in the same PR | docs-rot, Solution step 1: "in the same change (the same PR)" | kept |
| 11 | Give each an owner | docs-rot, Solution step 2: "Give each document an owner" | kept |
| 12 | Give each a last-checked date | docs-rot, Solution step 3: "Write on the document when it was last checked" | kept |
| 13 | Google sends a reminder after three months untouched | docs-rot, after step 5: "Google sends a reminder after three months untouched" (the card's words), with the book's "for example, three months" | kept |
| 14 | Three reviews: technical, audience, writing | docs-rot, Solution step 4: "A technical review… an audience review… a writing review" | kept |
| 15 | Delete dead documents or mark them obsolete | docs-rot, Solution step 5: "Delete dead documents, or mark them obsolete" | kept |
| 16 | Even "This no longer works!" helps more than silence | docs-rot, step 5: "a note that 'This no longer works!' is more helpful than saying nothing" | kept |
| 17 | Agents trust stale docs completely | docs-rot, Problem: "Agents trust stale docs completely" | kept |
| 18 | The agents point is not Google's; it comes from the doc-templates notes | docs-rot, Problem: "This point is the author's, not the book's" [^doc-notes] | kept |
| 19 | Applied: the guard's README carries an owner and a last-checked date | docs-rot, In practice: "the guard's README carries an owner and a last-checked date" | kept |
| 20 | Applied: the README is updated in the same PR as the guard | docs-rot, In practice: "is updated in the same PR as the guard" | kept |
| 21 | Worksheet columns: Document, Owner, Last checked, Updated when | docs-rot, Worksheet table header | kept |
| 22 | Worksheet example row: the guard's README, its owner, the date, "in every PR that changes the guard" | docs-rot, Worksheet: "(example) the one-job guard's README \| the author \| the date…" | kept |
| 23 | Connects to: docs rot is prevented by "docs next to code" | docs-rot, Related: "Docs next to code prevents docs rot", plus a one-line summary ("Not yet in this bank") | kept |
| 24 | Source: Google ch. 10 (Documentation) | docs-rot, sources: four ch. 10 section links | kept |
| 25 | Source: the author's notes, "Documents rot" | docs-rot, Problem: "The author's own note is two words: 'Documents rot'" [^study-notes] | kept |
| 26 | Private source paths, line numbers 44–51, and "paths from the project root" | dropped | header |

## Meaning changes to look at
- **Three months.** The original says Google reminds after three months. The new note keeps that sentence but adds that the book gives three months only "for example", not as a fixed rule. This is more precise, not a contradiction.
- **The "docs next to code" link.** The original linked to a note. That note is not in the bank, so the new note gives a one-line summary from the study card and says "Not yet in this bank".
- **Additions.** The new note adds material the original does not have: the stale-is-worse-than-none reasoning, the Limits section and the guard's 2,000-line detail. Each is sourced, or labelled as the note's own reasoning, so none changes the original's meaning.

## Counts
Facts: 26 · kept: 19 · changed: 0 · missing: 0 · header: 7
