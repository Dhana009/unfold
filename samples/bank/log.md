# Bank history

## 2026-12-01

* **Deprecation**: Trimmed this sample bank to its four sample ideas: [Boiled frog](change-over-time/boiled-frog.md),
  [Hyrum's Law](change-over-time/hyrums-law.md), [Docs rot](writing-it-down/docs-rot.md) and
  [Automatic checks](rules-and-checks/automatic-checks.md). Removed the other fourteen ideas, the case note The one-job
  guard, and the topics `cases`, `catching-early`, `knowing-it-works` and `one-job-and-boundaries`; the real notes
  live in the author's own knowledge bank. In the four kept ideas, each link to a removed note became a one-line
  explanation followed by "(Not yet in this bank.)", and the one-line description of the guard keeps its source marks
  but no longer links to the case note. The entries below name the removed notes without links.

* **Creation**: Added ten ideas from the author's knowledge-map notes, in the pattern form, in full:
  Front door and One job in the new topic
  `one-job-and-boundaries`; Never break and The CI ladder
  in the new topic `catching-early`; Able to change and
  Long-lived code; Pull its weight and
  Three kinds of rule; Balance; and
  Docs next to code. Their sources are the public book chapters 1, 7, 8, 10, 11,
  12, 18 and 23, Google's guide to small changes, Parnas 1972, Ousterhout's CS 190 notes, the Mercurial chapter of *The
  Architecture of Open Source Applications*, *Cosmic Python*, and the study-notes excerpts.
* **Update**: Linked the ten new ideas where the bank named them as not yet in it: in
  [Hyrum's Law](change-over-time/hyrums-law.md) (front door, able to change), Scale (never
  break), [Docs rot](writing-it-down/docs-rot.md) (docs next to code), [Automatic checks](rules-and-checks/automatic-checks.md)
  (the CI ladder), Rule vs tip (pull its weight, three kinds of rule) and
  Goal, signal, metric (balance).
* **Update**: The case note The one-job guard now holds the guard's facts these ideas use, once:
  build notes 1, 2, 7, 8, 10, 13, 15 and 18 (a steel door, following Claude Code, each rule's reason and kind, what must
  never break, what could get worse, its rung on the CI ladder, its front door), with a line for each new idea.
* **Update**: Reworded questions the round-trip check (`scripts/roundtrip.py`) no longer matched to their own idea once
  the ten new ideas were in: one each in Scale, [Boiled frog](change-over-time/boiled-frog.md),
  Act on the count, Goal, signal, metric
  and [Automatic checks](rules-and-checks/automatic-checks.md), and four in [Hyrum's Law](change-over-time/hyrums-law.md)
  (each now ranks its own idea first, as the round-trip tests expect).
* **Update**: Added to the study-notes excerpts the lines the new notes cite: the author's lines on ch. 1, 11 and 18 and
  the cards for long-lived code, able to change, never break, one job and front door to the
  [ch. 1 excerpt](references/study-notes/google-book-ch01.md); the author's lines on what becomes a rule and on CI, and the
  cards for pull its weight, three kinds of rule and the CI ladder to the
  [ch. 8 excerpt](references/study-notes/google-book-ch08.md); the docs next to code card to the
  [ch. 10 excerpt](references/study-notes/google-book-ch10.md); the author's QUANTS lines and the balance card to the
  [goal, signal, metric excerpt](references/study-notes/goal-signal-metric.md); notes 1, 2, 7, 8, 10, 13, 15 and 18 to the
  [file guard build notes](references/study-notes/one-job-guard-build-notes.md).

* **Creation**: Added four ideas from the author's knowledge-map notes, in the pattern form, in full:
  Goal, signal, metric and Act on the count
  in the new topic `knowing-it-works`, Rule vs tip, and
  Scale. Their sources are the public book chapters 1, 7 and 8 and the study-notes excerpts.
* **Creation**: Added the case note The one-job guard, in the new topic `cases`: the guard's
  details told once (what it is, its rules, its build notes, its goal, signal and numbers, what is still open).
* **Update**: Split [Boiled frog](change-over-time/boiled-frog.md) by idea (decision 0020): choosing the number, deciding
  what to do with it, rule or tip, and scale are now one line plus an exact link to their own notes, which hold the
  details. The "In practice" of [Hyrum's Law](change-over-time/hyrums-law.md), [Docs rot](writing-it-down/docs-rot.md),
  [Automatic checks](rules-and-checks/automatic-checks.md) and Boiled frog now keep only how their idea applies to the
  guard, with one line on what the guard is and a link to the case note. Automatic checks now links to Scale. Added
  the tag `hyrums-law` to Hyrum's Law, so a search by its name finds the idea before the excerpts that cite it.
* **Update**: Added to the study-notes excerpts the lines the new notes cite: the Scale card and the never break card to
  the [ch. 1 excerpt](references/study-notes/google-book-ch01.md); the author's lines on rules, the Rule vs tip card and
  the pull its weight card to the [ch. 8 excerpt](references/study-notes/google-book-ch08.md); the applied parts and
  worksheets of both cards and the balance card to the [goal, signal, metric excerpt](references/study-notes/goal-signal-metric.md);
  note 4, the open questions, the full size decision, the tip and the three tries for the signal to the
  [file guard build notes](references/study-notes/one-job-guard-build-notes.md).

## 2026-11-30

* **Update**: Rewrote [Hyrum's Law](change-over-time/hyrums-law.md), [Docs rot](writing-it-down/docs-rot.md) and
  [Automatic checks](rules-and-checks/automatic-checks.md) in the pattern form, in full, by the writer rules of decision
  0020: every point of the original notes kept, each section reads alone, every stored question answered, one new
  question each for Hyrum's Law (hash order) and Automatic checks (rules that stay with people). Their sources are now
  the public book chapters, the tools' own pages, and cleaned study-notes excerpts: added the
  [ch. 8](references/study-notes/google-book-ch08.md), [ch. 10](references/study-notes/google-book-ch10.md) and
  [document templates](references/study-notes/doc-templates.md) excerpts, the Hyrum's Law lines to the
  [ch. 1 excerpt](references/study-notes/google-book-ch01.md), and notes 3, 9 and 21 to the
  [file guard build notes](references/study-notes/one-job-guard-build-notes.md).
* **Update**: Rewrote [Boiled frog](change-over-time/boiled-frog.md) in full, without summarizing (decision 0020,
  refined): every point of the original note is kept, the worksheet is now a tool in the Solution, the Solution gives
  steps (what to look at, how to choose it, how often, who decides, what to do when it moves), and each section reads
  alone. Added the "act on the count" study notes to the
  [goal, signal, metric excerpt](references/study-notes/goal-signal-metric.md) and note 11 to the
  [file guard build notes](references/study-notes/one-job-guard-build-notes.md); added the public chapters 7 and 8 as
  sources.
* **Update**: Rewrote [Boiled frog](change-over-time/boiled-frog.md) in the short pattern form (Problem, Solution, Why it
  works, Other options and limits, In practice, Related); its sources are now the public book chapter and cleaned
  study-notes excerpts under [references/study-notes](references/study-notes/index.md).
* **Update**: Reworded one question of [Hyrum's Law](change-over-time/hyrums-law.md) ("Will an agent break if I change
  the wording of the message a guard shows when it blocks?"): with the round-trip check (`scripts/roundtrip.py`), the old
  wording found Automatic checks first.
* **Update**: Added the questions each idea answers (`x-unfold-questions`) to [Hyrum's Law](change-over-time/hyrums-law.md),
  [Docs rot](writing-it-down/docs-rot.md) and [Automatic checks](rules-and-checks/automatic-checks.md), with step 4 of the
  unfold-write skill.
* **Creation**: Added [Hyrum's Law](change-over-time/hyrums-law.md), [Docs rot](writing-it-down/docs-rot.md) and
  [Automatic checks](rules-and-checks/automatic-checks.md) from the author's knowledge-map notes, with the unfold-write skill.
