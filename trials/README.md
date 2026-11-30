# trials

**For:** task T9 and T10 (docs/plan.md): does an agent's own wording find the right idea among 10,000 and 100,000 others,
with and without the stored questions? **Built:** 2026-11-30, task T9.

## What is where

| Path | What | In git |
|---|---|---|
| `ideas/` | The 30 trial ideas as a small bank: 10 planted (`x-unfold-trial-role: planted`) and 20 look-alikes (`lookalike`, with `x-unfold-lookalike-of`), in folders named after their knowledge-map topic, with `topics.yaml` and built `index.md` files | yes |
| `planted.json` | The 10 planted ideas: `source` (the owner's knowledge-map note) and `path` (inside each bank) | yes |
| `fetch_data.py` | Downloads crowd A into `data/` (streams, stops after 100,000 records) | yes |
| `make_banks.py` | Builds `banks/10k/` and `banks/100k/` from `data/` and `ideas/`; same bytes every run | yes |
| `data/` | `passages.jsonl.gz`, `d2q.jsonl.gz` (the published lines, unchanged), `sources.json` | no (ignored) |
| `banks/10k/`, `banks/100k/` | The test banks | no (ignored) |
| `testset.json`, `testset-writer-prompt.md` | The blind test set; written by the coordinator, not by the T9 builder | yes |
| `run_test.py` | Task T10: searches every test question on both banks, with and without the stored questions; `--bank 10k\|100k\|all`, `--json` | yes |
| `results.json`, `results.md` | T10 results: every number and each question's top 10; the table for the owner with pass lines and misses | yes |
| `agent-tasks.json` | Task T10b: 10 work tasks whose answer is one of the owner's notes and 5 with none; written by the coordinator | yes |
| `run_agent_test.py` | Task T10b: `run` gives each task to a Claude Code session in two setups (unfold-on, map-only) outside the repository; `measure` recomputes every number from the transcripts. `--bank`, `--tasks`, `--runs`, `--results` (both steps) point it at another bank, task list, transcript folder and results folder; `run --bank` copies the bank to its work folder and builds the search index there | yes |
| `agent-runs/` | T10b transcripts, `<setup>/<task id>.jsonl` (stream-json) | no (ignored) |
| `agent-results.json`, `agent-results.md` | T10b results: one row per session; the table for the owner with every miss | yes |

## Rebuild

```bash
python3 trials/fetch_data.py      # about 58 MB downloaded, under a minute
python3 trials/make_banks.py      # about 2.5 minutes; --only 10k for the small one
```

## Sources (crowd A)

| File | Source | Records | Compressed bytes read | Saved bytes |
|---|---|---|---|---|
| `data/passages.jsonl.gz` | [Tevatron/msmarco-passage-corpus](https://huggingface.co/datasets/Tevatron/msmarco-passage-corpus), `corpus.jsonl.gz` (1,118,496,727 bytes in full) | ids 0–99,999 | 12,451,863 | 12,351,248 |
| `data/d2q.jsonl.gz` | [castorini/msmarco_v1_passage_doc2query-t5_expansions](https://huggingface.co/datasets/castorini/msmarco_v1_passage_doc2query-t5_expansions), `d2q.jsonl.gz` (4,007,683,538 bytes in full) | ids 0–99,999 | 45,482,004 | 44,810,314 |

Both files are in id order; `fetch_data.py` and `make_banks.py` check that record *n* has id *n* in both.

## The banks

- **Crowd files:** `crowd/cNNN/pNNNNNN.md`, 1,000 per topic folder (10 folders in 10k, 100 in 100k). Title: the first 8
  words of the passage. Description: the passage. `x-unfold-questions`: the first 10 distinct published docTTTTTquery
  questions. 21 of the first 100,000 passages have fewer than 10 distinct questions (3 to 9); their lists are filled up
  to 10 with the published repeats, in published order. `x-unfold-trial-role: crowd`, `x-unfold-msmarco-id`.
- **Trial ideas:** the 30 files of `ideas/`, copied unchanged.
- **Maps:** `index.md` files written by `plugin/skills/unfold-write/scripts/build_index.py`. The root map lists 8 topics
  (the 7 knowledge-map topics and `crowd`).
- **Validation (10k):** 0 errors. Warnings: U201 on the crowd files (a passage is not a "Use when" line, by design) and
  one W115 (passage 3837 contains a Markdown link to `/spoiler`).
- No search index is built here (`.unfold-search.sqlite`); T10 builds the indexes it compares.

## The trial ideas

Planted ideas keep the author's text from the study notes' knowledge map (links to notes outside the bank turned into plain words). Each
look-alike is on the same subject as one planted idea but makes a different point, written from other sources (the
Google book and design raw notes in the study notes, or public pages), never from the author's text. Questions follow step 4 of
`plugin/skills/unfold-write/SKILL.md`; `roundtrip.py` on `ideas/` passes 297 of 297 (14 questions were rewritten or
dropped to get there; each idea keeps 9 to 11).
