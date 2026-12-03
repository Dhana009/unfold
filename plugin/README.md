# plugin

**For:** Claude Code, which installs it, and whoever changes the skills
**What:** the `unfold` plugin: two skills, modified from the OKF skills (Apache-2.0, see [../README.md](../README.md#credit))

| Path | What |
|---|---|
| `.claude-plugin/plugin.json` | The plugin manifest, with the person's two settings (`userConfig`): `searchEachMessage` (on/off) and `ideasPerMessage` (default 5), set in `/config` or on the plugboard panel (decision 0026) |
| `settings.json` | Values the scripts read: search lines (`search_top_n`), index file name, tokenizer, types left out of search (`search_skipped_types`), column weights, round-trip rank (`roundtrip_top_k`), root map line limit (`map_max_lines`) |
| `hooks/` | `hooks.json` runs `search_on_prompt.py` with every message: it searches the banks listed in `.claude/unfold.json` and `~/.claude/unfold.json` and adds the best ideas to the context. At session start `session_note.py` leaves Unfold's note for the session (`<TMPDIR>/claude-plugin-notes/<session_id>/unfold.json`, folder rule in `notes_folder.py`); when second-nature is on too, the message hook stays quiet and second-nature merges memory with Unfold's ideas from `search_on_prompt.py --ranked` (second-nature's decision 0037). It also loads `register.ts`, the link to the [plugboard](https://github.com/Dhana009/plugboard) hub: at session start it says hello and, when `bank_status.py` finds a bank whose index is missing or stale, sends one warning (a toast without the hub) (decision 0025) |
| `types/` | `mods-hub.d.ts`, the hub's contract, copied from plugboard |
| `tests/` | Tests of the hub link, run with `claude plugin test plugin` ([tests/README.md](tests/README.md)) |
| `NOTICE-plugboard.md` | Which files hold code copied from plugboard, and its MIT licence |
| `skills/unfold-write/` | Writer: notes into one-idea files; `scripts/build_index.py` writes the maps, `scripts/validate.py` checks the bank, `scripts/roundtrip.py` checks that each question finds its own idea, `scripts/copy_excerpt.py` copies excerpts that already exist as files into `references/`, word for word |
| `skills/unfold-read/` | Reader: open the idea before acting on it; `scripts/scan.py` lists ideas without opening them; `scripts/build_search.py` and `scripts/search.py` are the word search (SQLite FTS5, BM25) over ideas and case notes; sources are reached through footnotes (decision 0022) |

## Changes

- 0.3.0 (2026-12-03): a session note at session start, the message hook quiet when second-nature is on, and `search_on_prompt.py --ranked` for second-nature's one merged search (second-nature's decision 0037).
