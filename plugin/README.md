# plugin

**For:** Claude Code, which installs it, and whoever changes the skills
**What:** the `unfold` plugin: two skills, modified from the OKF skills (Apache-2.0, see [../README.md](../README.md#credit))

| Path | What |
|---|---|
| `.claude-plugin/plugin.json` | The plugin manifest |
| `settings.json` | Values the scripts read: search lines (`search_top_n`), index file name, tokenizer, types left out of search (`search_skipped_types`), column weights, round-trip rank (`roundtrip_top_k`), root map line limit (`map_max_lines`), hook lines (`hook_top_n`) |
| `hooks/` | `hooks.json` runs `search_on_prompt.py` with every message: it searches the banks listed in `.claude/unfold.json` and `~/.claude/unfold.json` and adds the best ideas to the context |
| `skills/unfold-write/` | Writer: notes into one-idea files; `scripts/build_index.py` writes the maps, `scripts/validate.py` checks the bank, `scripts/roundtrip.py` checks that each question finds its own idea |
| `skills/unfold-read/` | Reader: open the idea before acting on it; `scripts/scan.py` lists ideas without opening them; `scripts/build_search.py` and `scripts/search.py` are the word search (SQLite FTS5, BM25) over ideas and case notes; sources are reached through footnotes (decision 0022) |
