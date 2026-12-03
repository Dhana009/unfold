# plugin

**For:** Claude Code, which installs it, and whoever changes the skills
**What:** the `unfold` plugin: two skills, modified from the OKF skills (Apache-2.0, see [../README.md](../README.md#credit))

| Path | What |
|---|---|
| `.claude-plugin/plugin.json` | The plugin manifest, with the person's three settings (`userConfig`): `searchEachMessage` (on/off), `ideasPerMessage` (default 5) and `showReads` (status lines for bank use, on by default; decision 0030), set in `/config` or on the plugboard panel (decision 0026) |
| `settings.json` | Values the scripts read: search lines (`search_top_n`), index file name, tokenizer, types left out of search (`search_skipped_types`), column weights, round-trip rank (`roundtrip_top_k`), root map line limit (`map_max_lines`); the v2 writing side's piece size (`piece_words`), cost ceiling (`read_ceiling`), spot-check share and minimum (`spot_share`, `spot_min`), gate target (`found_rate_target`, 90%), reruns (`max_reruns`) and page body sections (`body_sections`) |
| `hooks/` | `hooks.json` runs `search_on_prompt.py` with every message: it searches the banks listed in `.claude/unfold.json` and `~/.claude/unfold.json` and adds the best ideas to the context. At session start `session_note.py` leaves Unfold's note for the session (`<TMPDIR>/claude-plugin-notes/<session_id>/unfold.json`, folder rule in `notes_folder.py`); when second-nature is on too, the message hook stays quiet and second-nature merges memory with Unfold's ideas from `search_on_prompt.py --ranked` (second-nature's decision 0037). It also loads `register.ts`, the link to the [plugboard](https://github.com/Dhana009/plugboard) hub: at session start it says hello and, when `bank_status.py` finds a bank whose index is missing or stale, sends one warning (a toast without the hub) (decision 0025). With `showReads` on, the message hook also shows the person "Unfold · added N ideas: …", and `show_reads.py`, after each Read and Bash, shows "Unfold · read: …" for a bank page and "Unfold · searched: …" for a bank search (decision 0030) |
| `types/` | `mods-hub.d.ts`, the hub's contract, copied from plugboard |
| `tests/` | Tests of the hub link, run with `claude plugin test plugin` ([tests/README.md](tests/README.md)) |
| `NOTICE-plugboard.md` | Which files hold code copied from plugboard, and its MIT licence |
| `skills/unfold-write/` | Writer: notes into one-idea files; `scripts/build_index.py` writes the maps, `scripts/validate.py` checks the bank, `scripts/roundtrip.py` checks that each question finds its own idea. The v2 writing side (decisions 0027–0029): `scripts/cut_source.py` cuts a source into numbered sentences and pieces and shows the cost, `scripts/check_marks.py` keeps the readers' marks, picks the spot-check sample and computes the 90% gate, `scripts/build_pages.py` builds v2 page bodies from quotes copied word for word |
| `skills/unfold-read/` | Reader: open the idea before acting on it; `scripts/scan.py` lists ideas without opening them; `scripts/build_search.py` and `scripts/search.py` are the word search (SQLite FTS5, BM25) over ideas and case notes; sources are reached through footnotes (decision 0022) |

## Changes

- 0.4.0 (in progress, branch `v2-writing-side`): the v2 writing side's scripts (`cut_source.py`, `check_marks.py`, `build_pages.py`), validate.py's U207 and U208, the `showReads` status lines (`show_reads.py`), and `copy_excerpt.py` removed.

- 0.3.0 (2026-12-03): a session note at session start, the message hook quiet when second-nature is on, and `search_on_prompt.py --ranked` for second-nature's one merged search (second-nature's decision 0037).
