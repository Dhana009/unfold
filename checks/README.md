# checks

**For:** the coordinator and the owner, to prove a phase is built
**What:** proof scripts written before the build; the builder never edits them

| File | What |
|---|---|
| `check_problem1.sh` | Proof that problem 1 (store and build the knowledge) is built |
| `check_ideas.py` | Unfold's own rules on every idea file (used by the proof) |
| `check_t3.sh`, `check_t3.py` | Proof for task T3: the writer skill's questions step |
| `check_t5.sh` | Proof for task T5: the search builder and search command |
| `check_t4.sh` | Proof for task T4: the round-trip check of each idea's questions |
| `check_t6.sh` | Proof for task T6: the reader shortens a request to its real need, then searches |
| `check_t7.sh` | Proof for task T7: the map lists topics only, with a line limit |
| `check_t8.sh` | Proof for task T8: code starts the search with every message |
| `check_t9.sh`, `check_t9.py` | Proof for task T9: the test banks and the blind test set |
| `check_t10.sh`, `check_t10.py` | Proof for task T10: the search test results, re-run to check they are real |
| `check_fix1.sh` | Proof for fix 1 (decision 0017): under 1 second per search at 1 lakh |
| `check_t10b.py` | Proof for task T10b: the agent test, recomputed from the session transcripts |
| `check_format.sh`, `check_format.py` | Proof for the format step: pattern-form template, sources inside, no private paths (0019–0021) |
| `check_fullness.py` | Proof for the no-summarizing refinement of 0020: full sections, coverage check present |
| `check_cleanup.py` | Proof for the clean-up: no private paths or name, sources inside, all samples in the pattern form |
| `check_0022.py` | Proof for decision 0022: search returns ideas and case notes, never source excerpts; no hand-added tag needed |
