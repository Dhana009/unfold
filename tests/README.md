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
| `test_hook.py` | `hooks/search_on_prompt.py`: hooks.json format, repository and system scopes, both merged, a bank listed twice, relative roots, the `ideasPerMessage` cap (default and set), `searchEachMessage` off, unreadable option values, silence, bad config and input, missing and stale index hint, no model |
| `test_copy_excerpt.py` | `copy_excerpt.py`: text copied word for word under a Reference header, many in one command with the bank still valid, the source's own frontmatter left out, a private path reported (exit 1), nothing written for a target outside `references/`, an existing target, a missing source or field (exit 2) |
| `test_bank_status.py` | `hooks/bank_status.py`: a bank with no index or changed since its build is listed, a fresh one is not, no configured bank lists nothing |
| `test_search.py` | `build_search.py`, `search.py`: ranking on the samples, punctuation safety, top-N cap, stale warning (the cheap check on every search sees an added or removed idea, a new topic and a log entry; `--full-check` sees an edit in place), same results after a rebuild, under 1 second per search at 1 lakh (marked `slow`; skipped when `trials/banks/100k` has no index) |
| `test_run_agent_test.py` | `trials/run_agent_test.py`: the `--bank`, `--tasks`, `--runs` and `--results` options reach the paths; `--bank` copies the bank and builds its index |
