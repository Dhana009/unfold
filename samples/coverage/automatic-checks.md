# Coverage check: Automatic checks

**What:** every point of the original note, and where it is in the new note. Method: atomic facts, after FActScore
(Min et al., EMNLP 2023). **Checked by:** a separate agent that did not write the note, given only the two texts,
2026-11-30.

## Intent
The original teaches that a rule a tool checks is followed every time, but a rule people must remember is forgotten. It maps four static-analysis tools to the kinds of rule they serve, and applies the idea to the one-job guard as a spell-checker. **Kept.** Every fact is still in the new note. The four-tool table and the worksheet are word for word, and the guard quotes are unchanged. The new note adds book evidence and replaces the missing CI-ladder link with a short summary.

## Facts
| # | Fact from the original | Where now (note, section, a few quoted words) | Status |
|---|---|---|---|
| 1 | Title: Level 3 | — | header |
| 2 | System 3 | — | header |
| 3 | Status: Active | — | header |
| 4 | Owner | — | header |
| 5 | Last checked 2026-11-17 | — | header |
| 6 | Up link to System 3 | — | header |
| 7 | With only a speed-limit sign, people speed | automatic-checks, Everyday example: "a speed-limit sign alone, and people speed" | kept |
| 8 | With a speed camera, nearly everyone slows down | Everyday example: "a speed camera, and nearly everyone slows down" | kept |
| 9 | A spell-checker underlines the mistake and you fix it | Everyday example: "spell-checker underlines the mistake and you fix it" | kept |
| 10 | Auto-correct changes the word for you | Everyday example: "auto-correct changes the word for you" | kept |
| 11 | A rule people must remember gets forgotten | Problem: "A rule that people must remember gets forgotten" | kept |
| 12 | A rule a tool checks is followed every time | Problem: "a rule that a tool checks is followed every time" | kept |
| 13 | These tools check code without running it (static analysis) | Solution: "let a tool check it, without running the code (static analysis)" | kept |
| 14 | There are four tools, each serving a kind of rule | Solution step 2: "Four kinds of tool check Python code without running it" | kept |
| 15 | Formatter (Ruff format, Black) is like auto-correct | Solution step 2, table, Formatter row | kept |
| 16 | The formatter rewrites the layout | Table: "rewrites the layout" | kept |
| 17 | The formatter serves kind 3, consistency | Table: "3, consistency" | kept |
| 18 | Linter (Ruff, pylint) is like a spell-checker | Table, Linter row | kept |
| 19 | The linter flags bad patterns, e.g. `def f(x=[])` | Table: "flags bad patterns, e.g. `def f(x=[])`"; also the pylint W0102 sentence | kept |
| 20 | The linter serves kinds 1 and 2, danger and best practice | Table: "1 and 2, danger and best practice" | kept |
| 21 | Import sorter (isort, Ruff) is like auto-correct | Table, Import sorter row | kept |
| 22 | The import sorter orders the imports | Table: "orders the imports" | kept |
| 23 | The import sorter serves kind 3, consistency | Table: "3, consistency" | kept |
| 24 | Type checker (mypy, pyright) is like a spell-checker | Table, Type checker row | kept |
| 25 | The type checker checks types without running code | Table: "checks types without running code" | kept |
| 26 | The type checker serves kind 1, danger | Table: "1, danger" | kept |
| 27 | The guard is a spell-checker | In practice: "The guard is a spell-checker, not auto-correct" | kept |
| 28 | Quote: "spell checker, the agent will fix it" | In practice: "spell checker, the agent will fix it" | kept |
| 29 | The guard points out the problem; it does not fix the file | In practice: "It points out the problem; it does not fix the file" | kept |
| 30 | Setting up the four tools is on the build list | In practice: "is on the guard's build list" | kept |
| 31 | Quote: "I never use these tools… I don't have context about these tools" | In practice: same quote | kept |
| 32 | The tools are taught at the build | In practice: "so they are taught when the guard is built" | kept |
| 33 | The source for the guard part is the author's build note 9 | Footnote guard-n9: "Note 9: make rules automatic" | kept |
| 34 | Worksheet columns: Check, Spell-checker or auto-correct?, Who fixes the problem? | Solution, Worksheet table, same columns | kept |
| 35 | Worksheet example row: the guard, spell-checker, the agent | Worksheet: "(example) the one-job guard \| spell-checker \| the agent" | kept |
| 36 | Automatic checks are how scale is reached for rules | Related: "automatic checks are how scale is reached for rules", with a link to scale.md | kept |
| 37 | Automatic checks run on the CI ladder | Related: "The CI ladder is where automatic checks run … (Not yet in this bank.)" | changed: the link is gone, because no CI-ladder note exists in the bank yet; a one-line summary replaces it |
| 38 | Source: Google ch. 8, applying the rules | sources: swe-ch8, "Applying the Rules" | kept |
| 39 | Source: Google ch. 8 raw notes on the Python tools | the tool facts are now cited to the study card (card) and to each tool's own documentation (ruff, black, pylint, isort, mypy, pyright) | changed: different sources now back the same facts |
| 40 | Source: the author's notes, "Make it automatic to follow" | sources: study-notes, "make it automatic to follow"; Solution: "Make the rule automatic to follow" | kept |
| 41 | Private source paths and line ranges | — | header |

## Meaning changes to look at
- The CI-ladder link is replaced by a summary that the new note writes itself, marked "(Not yet in this bank)". Check that the summary matches the author's CI-ladder card.
- The new note says the four tools check "Python code". The original did not say Python in the table, only in its source line. This narrows the claim slightly but does not change it.
- The worksheet example's check name changed from "the guard" to "the one-job guard". This only clarifies; the meaning is the same.
- The new note adds claims of its own, all marked: "Our reasoning" in the Problem section, and "Limit of this idea" in the Other options section. Neither changes an original fact.

## Counts
Facts: 41 · kept: 32 · changed: 2 · missing: 0 · header: 7
