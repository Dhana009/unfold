# T10 results: does a question in a person's own words find the right note?

**For:** the owner (task T10, docs/plan.md). **Run:** 2026-11-30, `python3 trials/run_test.py --bank all --json` (no model, no
network). Raw numbers and every question's top 10: `trials/results.json`.

35 blind questions (`trials/testset.json`): 10 same words, 10 other words, 10 work tasks, 5 with no answer in the bank.
Each was searched the way `search.py` does it (top 10). Two setups per bank:

- **with questions:** the index as `build_search.py` builds it (titles, descriptions, tags and the stored questions).
- **no questions:** the same index with every item's stored questions left out (crowd and the owner's notes alike).

## The table

| Setup | Bank | Same words found in top 10 | Other words found in top 10 | Task found in top 10 | Right note first (30) | Fooled by its look-alike (30) | No-answer clean (5) | Most lines returned | Seconds per search, mean / max | Ranking alone, mean / max |
|---|---|---|---|---|---|---|---|---|---|---|
| no questions | 10,000 | 100% | 70% | 30% | 47% | 3% | 100% | 10 | 0.5015 / 0.6389 | 0.0146 / 0.0207 |
| with questions | 10,000 | 100% | 100% | 100% | 83% | 3% | 40% | 10 | 0.4951 / 0.5593 | 0.0209 / 0.0367 |
| no questions | 1 lakh | 90% | 30% | 10% | 37% | 0% | 100% | 10 | 5.3491 / 7.3575 | 0.1543 / 0.2289 |
| with questions | 1 lakh | 100% | 100% | 80% | 87% | 0% | 80% | 10 | 6.0413 / 8.2848 | 0.2719 / 0.8077 |

## Against the pass lines

| Pass line | no questions, 10,000 | with questions, 10,000 | no questions, 1 lakh | with questions, 1 lakh |
|---|---|---|---|---|
| Same words found ≥ 95% | 100% met | 100% met | 90% NOT met | 100% met |
| Other words found ≥ 75% | 70% NOT met | 100% met | 30% NOT met | 100% met |
| Fooled by a look-alike ≤ 10% | 3% met | 3% met | 0% met | 0% met |
| No-answer clean ≥ 80% | 100% met | 40% NOT met | 100% met | 80% met |
| Under 1 second at 1 lakh (slowest search, whole search.py path) | (10,000) 0.6389 s | (10,000) 0.5593 s | 7.3575 s NOT met | 8.2848 s NOT met |
| Same, ranking alone (no bank-changed check) | 0.0207 s | 0.0367 s | 0.2289 s met | 0.8077 s met |

Task questions have no pass line of their own in review 1; they are shown as measured.

## How each number was counted

- **Found in top 10:** the planted note is among the 10 lines search returns.
- **Right note first:** over the 30 questions that have an answer.
- **Fooled by its look-alike:** over the 30: one of the right note's own look-alikes (`x-unfold-lookalike-of`) ranked
  above it, or the right note is missing while one of its look-alikes is in the top 10. Counting any look-alike, not
  only the right note's own, gives: no-questions 10k 13%, with-questions 10k 13%, no-questions 100k 7%, with-questions 100k 7%
  (field `fooled_by_any_lookalike`).
- **No-answer clean:** over the 5: no planted note and no look-alike in the top 3.
- **Seconds:** per search, index already built, on this Mac. The whole path is what `search.py` and the prompt hook do:
  open the index, check that no Markdown file of the bank changed since the build (one file-status read per file), then
  rank. At 1 lakh almost all of the time is that check; the ranking itself is the last column.

## The misses

Every answerable question whose right note was not first, and every no-answer question that was not clean. "Rank —"
means not in the top 10.

### no questions, 10,000 (16)

| Question | Kind | Right note | Rank | Ranked first instead | Look-alike above it |
|---|---|---|---|---|---|
| Q01 | same-words | catching-early/a-good-test.md | 5 | crowd/c002/p002700.md | no |
| Q03 | task | catching-early/a-good-test.md | — | deciding-what-to-build/problem-before-solution.md | no |
| Q08 | other-words | change-over-time/scale.md | — | change-over-time/deprecation.md | no |
| Q09 | task | change-over-time/scale.md | — | crowd/c003/p003547.md | no |
| Q11 | other-words | change-over-time/able-to-change.md | — | change-over-time/one-version-rule.md | yes |
| Q12 | task | change-over-time/able-to-change.md | 5 | crowd/c002/p002082.md | no |
| Q15 | task | deciding-what-to-build/problem-before-solution.md | — | crowd/c005/p005648.md | no |
| Q17 | other-words | deciding-what-to-build/one-clear-sentence.md | 2 | crowd/c006/p006178.md | no |
| Q18 | task | deciding-what-to-build/one-clear-sentence.md | — | crowd/c007/p007187.md | no |
| Q20 | other-words | knowing-it-works/goal-signal-metric.md | 4 | crowd/c006/p006973.md | no |
| Q21 | task | knowing-it-works/goal-signal-metric.md | — | crowd/c005/p005233.md | no |
| Q23 | other-words | one-job-and-boundaries/low-coupling.md | — | crowd/c008/p008073.md | no |
| Q24 | task | one-job-and-boundaries/low-coupling.md | — | crowd/c002/p002795.md | no |
| Q26 | other-words | rules-and-checks/rule-vs-tip.md | 5 | crowd/c009/p009794.md | no |
| Q27 | task | rules-and-checks/rule-vs-tip.md | 8 | crowd/c002/p002266.md | no |
| Q30 | task | writing-it-down/two-readers.md | — | crowd/c005/p005648.md | no |

### with questions, 10,000 (8)

| Question | Kind | Right note | Rank | Ranked first instead | Look-alike above it |
|---|---|---|---|---|---|
| Q02 | other-words | catching-early/a-good-test.md | 2 | catching-early/fakes-over-mocks.md | yes |
| Q08 | other-words | change-over-time/scale.md | 2 | change-over-time/deprecation.md | no |
| Q09 | task | change-over-time/scale.md | 8 | rules-and-checks/rule-vs-tip.md | no |
| Q11 | other-words | change-over-time/able-to-change.md | 2 | change-over-time/one-version-rule.md | no |
| Q15 | task | deciding-what-to-build/problem-before-solution.md | 6 | crowd/c005/p005648.md | no |
| Q31 | no answer | none | — | crowd/c004/p004049.md | top 3 holds: change-over-time/semantic-versioning.md |
| Q32 | no answer | none | — | crowd/c005/p005780.md | top 3 holds: writing-it-down/document-types.md |
| Q35 | no answer | none | — | change-over-time/one-version-rule.md | top 3 holds: change-over-time/one-version-rule.md |

### no questions, 1 lakh (19)

| Question | Kind | Right note | Rank | Ranked first instead | Look-alike above it |
|---|---|---|---|---|---|
| Q01 | same-words | catching-early/a-good-test.md | — | crowd/c025/p025516.md | no |
| Q02 | other-words | catching-early/a-good-test.md | — | crowd/c025/p025075.md | no |
| Q03 | task | catching-early/a-good-test.md | — | crowd/c016/p016567.md | no |
| Q08 | other-words | change-over-time/scale.md | — | change-over-time/deprecation.md | no |
| Q09 | task | change-over-time/scale.md | — | crowd/c033/p033554.md | no |
| Q11 | other-words | change-over-time/able-to-change.md | — | change-over-time/one-version-rule.md | no |
| Q12 | task | change-over-time/able-to-change.md | — | crowd/c071/p071832.md | no |
| Q14 | other-words | deciding-what-to-build/problem-before-solution.md | 3 | crowd/c048/p048314.md | no |
| Q15 | task | deciding-what-to-build/problem-before-solution.md | — | crowd/c016/p016490.md | no |
| Q17 | other-words | deciding-what-to-build/one-clear-sentence.md | — | crowd/c083/p083797.md | no |
| Q18 | task | deciding-what-to-build/one-clear-sentence.md | — | crowd/c099/p099022.md | no |
| Q20 | other-words | knowing-it-works/goal-signal-metric.md | — | crowd/c024/p024189.md | no |
| Q21 | task | knowing-it-works/goal-signal-metric.md | — | crowd/c082/p082637.md | no |
| Q23 | other-words | one-job-and-boundaries/low-coupling.md | — | crowd/c073/p073707.md | no |
| Q24 | task | one-job-and-boundaries/low-coupling.md | — | crowd/c081/p081326.md | no |
| Q26 | other-words | rules-and-checks/rule-vs-tip.md | — | crowd/c048/p048963.md | no |
| Q27 | task | rules-and-checks/rule-vs-tip.md | — | crowd/c050/p050168.md | no |
| Q29 | other-words | writing-it-down/two-readers.md | 3 | crowd/c040/p040474.md | no |
| Q30 | task | writing-it-down/two-readers.md | — | crowd/c035/p035330.md | no |

### with questions, 1 lakh (5)

| Question | Kind | Right note | Rank | Ranked first instead | Look-alike above it |
|---|---|---|---|---|---|
| Q08 | other-words | change-over-time/scale.md | 2 | change-over-time/deprecation.md | no |
| Q09 | task | change-over-time/scale.md | — | rules-and-checks/rule-vs-tip.md | no |
| Q11 | other-words | change-over-time/able-to-change.md | 2 | change-over-time/one-version-rule.md | no |
| Q15 | task | deciding-what-to-build/problem-before-solution.md | — | crowd/c065/p065046.md | no |
| Q35 | no answer | none | — | crowd/c098/p098833.md | top 3 holds: change-over-time/one-version-rule.md |
