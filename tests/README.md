# tests

**For:** whoever changes the scripts in `plugin/`
**What:** pytest tests; each test's docstring names the harm it prevents. Run `python3 -m pytest -q tests`.

| File | Tests |
|---|---|
| `conftest.py` | Shared paths, a script runner, and a copy of the sample bank |
| `test_build_index.py` | `build_index.py`: same output twice, root frontmatter kept, new ideas listed, root map lists topics only, passes `validate.py --strict` |
| `test_validate.py` | `validate.py`: warnings U201 to U205 (U203 at the map line limit + 1, not at it; the limit read from settings; U205 an idea edited after the search index was built); the cut database checks stay cut |
| `test_scan.py` | `scan.py`: lists the sample ideas, finds them by word, no database field |
| `test_roundtrip.py` | `roundtrip.py`: flags off-topic and no-match questions, own words left out, report mode read-only, `--drop` keeps the rest byte for byte and keeps good questions, exit codes |
| `test_hook.py` | `hooks/search_on_prompt.py`: hooks.json format, repository and system scopes, both merged, a bank listed twice, relative roots, the `ideasPerMessage` cap (default and set), `searchEachMessage` off, unreadable option values, silence, bad config and input, missing and stale index hint, no model, the "Unfold · added" status line and `showReads` off |
| `test_cut_source.py` | `cut_source.py`: the same cut every time, numbered sentences that never join lines, pieces under the word limit that never split a sentence, the cost stops above the ceiling until confirmed, a PDF refused |
| `test_check_marks.py` | `check_marks.py`: a mark outside its piece or for an unknown question refused, the gate fails while a piece is unread, the sample waits for both readers, passes at 100% and fails below 90% by the spot-check, a missing known item fails, a spot mark outside the sample refused, the library never written |
| `test_build_pages.py` | `build_pages.py` and `validate.py` U207, U208: quotes copied word for word into fixed sections, the top block kept and a second run changes nothing, a missing sentence stops the build, `--check` writes nothing, a hand edit caught, malformed quotes reported, old pages not checked |
| `test_show_reads.py` | `hooks/show_reads.py`: a bank page read and a bank search each show a status line, other files and the switch off show nothing, bad input never blocks, registered after Read and Bash, the switch on by default |
| `test_bank_status.py` | `hooks/bank_status.py`: a bank with no index or changed since its build is listed, a fresh one is not, no configured bank lists nothing |
| `test_search.py` | `build_search.py`, `search.py`: ranking on the samples, punctuation safety, top-N cap, stale warning (the cheap check on every search sees an added or removed idea, a new topic and a log entry; `--full-check` sees an edit in place), same results after a rebuild, under 1 second per search at 1 lakh (marked `slow`; skipped when `trials/banks/100k` has no index) |
| `test_run_agent_test.py` | `trials/run_agent_test.py`: the `--bank`, `--tasks`, `--runs` and `--results` options reach the paths; `--bank` copies the bank and builds its index |
