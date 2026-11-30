# Research behind Unfold

**Status: Draft** · Owner: the owner · Last checked: 2026-11-30

**For:** anyone who wants to check why Unfold is built this way
**What:** each source, what it found, who wrote it and how far it was read
**Why:** the owner, 2026-11-30: "understand what is the standard which works… which actually works and why it works"

Search IDs (S…) point to rows in [searches.md](searches.md): what was searched, the pages used (public links) and what
we got. Every source below is cited by its public link. Tags: **vendor** (the maker wrote it), **independent**.

## What works

| # | Source | What it found | Tag | How read |
|---|---|---|---|---|
| 1 | Vercel, "AGENTS.md outperforms skills in our agent evals", 2026-01-29, [link](https://vercel.com/blog/agents-md-outperforms-skills-in-our-agent-evals) | A short docs index always in the agent's instructions: 100% right. Docs the agent must decide to open: 53%, the same as no docs; with "you must use them": 79%. The docs were never opened in 56% of cases. | vendor, one framework (Next.js) | read in full (S996, S1007) |
| 2 | OpenAI, "Harness engineering", 2026-02-11, [link](https://openai.com/index/harness-engineering/) | One big instructions file failed: it crowded out the task, "when everything is important, nothing is", it went stale, it could not be checked. A ~100-line map over a `docs/` folder worked, checked by automatic tests. | vendor; experience, no comparison | read in full (S1007) |
| 3 | He et al., "Is Progressive Disclosure All You Need for Long-Context Agents?", REALM 2026, arXiv 2607.17598 | One layer of map helps when the library is large; a second layer never helped. "Progressive disclosure buys context, not intelligence." | independent | summaries only (S999) |
| 4 | SkillBrowser, arXiv 2610.23554; The Router Within, arXiv 2609.15982 | Choosing gets worse as options grow: right file loaded 76.1% with 4 options, 48.7% with 32. The wrong one was picked 29% of the time even with the right one present. | independent; results conflict between papers | snippets only (S998) |
| 5 | Sen et al., "Is Grep All You Need?", arXiv 2605.15184 | Word search (grep) beat meaning search for every agent and model tested; how results are handed back can reverse it. | independent | summaries only (S1000) |
| 6 | Verging Labs, Agentic Memory Index v0.1, Aug 2026 ([Reddit post](https://www.reddit.com/r/AI_Agents/comments/1veeix3/)) | A plain Markdown wiki scored 98.5 and beat 8 memory products; 1.0% wrong answers. Claude Code's built-in memory came last (67.7). | independent; about remembered facts, not a fixed bank | author's post, read in full, and one blog (S1005) |
| 7 | Letta, "Context Repositories", 2026-02, [link](https://www.letta.com/blog/context-repositories); Anthropic, "Effective context engineering for AI agents", [link](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) | The folder tree is always in the prompt; each file starts with a description; names act as signposts. Anthropic: instructions loaded up front, search for the rest; "do the simplest thing that works". | vendor | read in full (S1007) |

## Warnings

| Source | What it found | Tag |
|---|---|---|
| One user's test, GitHub issue on Claude Code memory ([anthropics/claude-code#105867](https://github.com/anthropics/claude-code/issues/105867), 2026-10-29) | A rule was followed 72% of the time from its one-line index entry, 95% from the full file. The agent must open the file. | one user |
| Gloaguen et al., "Evaluating AGENTS.md", arXiv 2602.11988 | Generic instruction files gave no success gain and cost over 20% more. | independent |
| Commentators on LLM wikis (S992) | Errors pile up when an agent reads its own summaries instead of the sources; keep the link to the source. | opinion |

## What exists to build on

| What | Verdict |
|---|---|
| [Open Knowledge Format](https://github.com/open-knowledge-format/open-knowledge-format) (official, v0.3, Apache-2.0) | **Copy.** The spec, two Claude Code skills (`okf-generate`, `okf-consume`), a checker script, examples. |
| GoogleCloudPlatform/open-knowledge-format | Old home, no longer updated |
| okf.md | One developer's guide; its front page breaks the official rules (S1008) |
| LLM-wiki tools: nashsu/llm_wiki (22k stars), claude-obsidian (16.9k), basic-memory (4.8k), llm-wiki-compiler, nvk/llm-wiki (S993, S994) | Not used: they solve keeping notes up to date |
| `llms.txt` | Not used: 97% of these files are never read (S997) |
| Search databases, tree indexes (PageIndex, RAPTOR) | Not used: word search won; a flat list often did as well as a tree (S1001, S1002) |

## Finding one idea among lakhs (focused round, 2026-11-30)

**Why this round:** the owner, 2026-11-30: "have you done the research? Have you searched enough?" The first round covered
the shape and the format, not finding at large size. Searches S1012–S1018.

| # | Source | What it found | Tag | How read |
|---|---|---|---|---|
| 8 | Anthropic, "Contextual Retrieval", 2024 ([link](https://www.anthropic.com/news/contextual-retrieval)) | Top-20 lookup failures: 5.7% with plain meaning search; 3.7% when each chunk carries 50–100 words of context; 2.9% adding word search (BM25); 1.9% adding a re-ranking step (67% fewer failures). Knowledge under ~200,000 tokens may need no search at all: load it whole. | vendor; measures finding the right chunk, not final answers | summaries agreeing with the primary post (S1012) |
| 9 | BrowseComp-Plus, Chen et al., ACL 2026 ([arXiv 2508.06600](https://arxiv.org/abs/2508.06600)) | A fixed set of ~100,000 documents. GPT-5 answered 55.9% right; with a stronger meaning-search model (Qwen3-Embedding-8B) 70.1%, with fewer searches. "A better retriever… in some cases doubling agent accuracy." | independent; our size | abstract and summaries (S1013) |
| 10 | BEIR, Thakur et al., 2021 ([arXiv 2104.08663](https://arxiv.org/abs/2104.08663)) | Across 18 datasets, word search (BM25) is a strong, robust base; re-ranking gives the best results at high cost; early meaning-search models did worse than BM25 on new topics. | independent | abstract (S1014) |
| 11 | Cursor, "Semantic search", Nov 2025 ([link](https://cursor.com/blog/semsearch)) | Adding meaning search to grep raised answer accuracy ~12.5% (6.5–23.5% by model); the gain was largest in codebases of 1,000+ files; "the combination of these two leads to the best outcomes." | vendor | summaries (S1015) |
| 12 | ToolRet, Shi et al., ACL Findings 2025 ([arXiv 2503.01763](https://arxiv.org/abs/2503.01763)) | Finding the right tool among 43,000 short descriptions is hard: the best search model reached only 33.8 nDCG@10. Short descriptions worded unlike the request are the hard case. | independent | abstract and summaries (S1016) |
| 13 | SQLite FTS5 ([docs](https://sqlite.org/fts5.html)) and user reports | Word search with BM25 ranking built in, in one file; ~1.7 million records searched in milliseconds (one user's report). | docs + user report | S1017 |
| — | Query rewriting (Elastic, LLM-for-IR survey) | Rewriting the request in other words raises recall but adds noise; no measured agent numbers found. | mixed | S1018 |

**What this round changes**

- **Word search alone is not enough at our size.** At ~100,000 documents a better search doubled agent accuracy in
  some cases (9). Large systems combine word search and meaning search (8, 11), often with a re-ranking step (8, 10).
- **Context in each entry helps search.** Anthropic's 50–100 words of context per chunk cut failures by a third (8);
  our "use when" line and doc2query questions play that role.
- **Small banks need no search.** Under ~200,000 tokens, load it whole (8).
- **The earlier grep result (source 5) still holds where it was tested:** small sets of memories, not lakhs.
- **To test:** word search, meaning search, and both together, on the same planted ideas, at 10,000 and 1 lakh.

**No model at search time (the owner, 2026-11-30: "Running the model on the system is a problem… is there any alternate
solution?")** S1019–S1020.

| Source | What it found | Tag |
|---|---|---|
| docTTTTTquery, Nogueira and Lin 2019 ([PDF](https://cs.uwaterloo.ca/~jimmylin/publications/Nogueira_Lin_2019_docTTTTTquery-v2.pdf)) | A model writes likely questions into each document once, before indexing; search is plain BM25. MS MARCO MRR@10 0.184 → 0.277; 64 ms per query vs 55 ms for BM25. A 2022 SIGIR paper calls it a standard baseline because it "avoids query-time neural inference". | independent |
| Inference-free learned sparse retrieval, Geng et al. ([arXiv 2411.04403](https://arxiv.org/abs/2411.04403)); Li-LSR, SIGIR 2025 | A model scores each document's words once; at search time "only tokenization" is left, about 1.1× BM25's cost; beats the earlier inference-free model by 3.3 nDCG@10 on 13 BEIR datasets. | independent |


**Who should write the questions: a large language model or the original small model?** (the owner, 2026-11-30: "let's not
work on assumptions") S1021–S1022.

| Source | What it found | Tag |
|---|---|---|
| DeeperImpact, Basnet et al. 2024 ([arXiv 2405.17093](https://arxiv.org/abs/2405.17093)) | Questions written by Llama 2 vs by docT5query, both searched with BM25 on MS MARCO: about the same at the top of the list (MRR@10); Llama 2's found more of the right passages overall (recall), consistently. | independent; summary only |
| Doc2Query--, Gospodinov, MacAvaney, Macdonald, ECIR 2023 ([arXiv 2301.03266](https://arxiv.org/abs/2301.03266)) | Many generated questions could not be answered by their own passage. Removing the worst ones improved search by up to 16%, made it 23% faster and the index 33% smaller. Code is public (pyterrier_doc2query). | independent; summary only |
| Doc2Query++, 2025 ([arXiv 2510.09557](https://arxiv.org/abs/2510.09557)) | LLM-written questions that cover the document's topics, searched with BM25, on four BEIR sets; head-to-head numbers not seen. | independent; not read |

**So:** a large model writes questions at least as good as the original small model, and finds more; bad questions
hurt, so keep only questions the idea really answers.

**How others decide what questions to write** (the owner, 2026-11-30: "this is a problem people would already solve")
S1023–S1027.

| Source | What it found | Tag |
|---|---|---|
| Re-Invoke, Chen et al., Google, EMNLP Findings 2024 ([arXiv 2408.01875](https://arxiv.org/abs/2408.01875), [blog](https://research.google/blog/re-invoke-tool-invocation-rewriting-for-zero-shot-tool-retrieval/)) | **Our exact problem:** finding the right tool among many short descriptions. An LLM writes 10 varied example requests per tool once, at index time (temperature 0.7); at search time an LLM pulls the intent out of the user's request. nDCG@5 +20% (one tool), +39% (several tools), relative. | independent (Google Research); summary only |
| Doc2Query++, Kuo et al. 2025 ([arXiv 2510.09557](https://arxiv.org/abs/2510.09557)) | Unguided generation makes made-up, repeated questions and misses parts of the text. Fix: find the text's topics first, cover each at least once, no duplicates, varied words. Gains for BM25 on all its benchmarks. | independent; aggregator summary |
| Typed multi-query synthesis ([arXiv 2602.09448](https://arxiv.org/abs/2602.09448)) | Writes several kinds of questions per document: procedural (how), causal (why), conditional (when), keyword, comparison; a trade-off between quality and variety. | independent; snippet only |
| Promptagator, Dai et al., Google, ICLR 2023 ([arXiv 2209.11755](https://arxiv.org/abs/2209.11755)) | 8 good example questions in the prompt are enough to steer the writer; filtering out ambiguous, generic and low-quality questions "significantly improves retrieval". | independent; abstract |
| LlamaIndex `QuestionsAnsweredExtractor` ([docs](https://docs.llamaindex.ai/en/v0.10.34/api_reference/extractors/question)); QuOTE ([arXiv 2506.14516](https://arxiv.org/abs/2506.14516)) | A ready tool that stores "questions this excerpt can answer" with each chunk, 5 by default; QuOTE reports that adding such questions "significantly enhances retrieval". | tool docs; independent paper, abstract |

**So, the recipe others use:** about 10 questions per item; cover every part of the item; mix the kinds (how, why,
when, the name, comparison); steer with a few good examples; drop generic, ambiguous or unanswerable ones; at search
time, turn the request into its intent first (in Unfold the agent does this when it picks its search words).

**Re-Invoke's own prompts, read in the paper (Appendix A, arXiv 2408.01875v2)** S1028.

- **The writer's character (Fig. 4):** "Suppose you are an assistant and you have access to the following API… Your
  task is to generate a possible user query that can be handled by the API… Please generate a user query that you will
  need to call this tool. Note the generated query should be complex enough to describe the scenarios that you will
  need to call the provided API." Variety comes from asking 10 times at temperature 0.7, not from the prompt.
- **The request rewriter (Fig. 5):** "Suppose you are a query analyzer and your task is to extract the underlying user
  intents from the input query… the extracted user intents should be easily understood without extra context
  information", with 3 worked examples (a long travel request becomes "book a round-trip flight ticket in economy
  class to Paris next weekend").
- **The quality check (§6.2, after Alberti et al. 2019, "round-trip consistency"):** a generated question must find the
  item it was written from among the top 10. A mechanical check, no judgement.
- **Their own limit (§8):** variety came only from repeated sampling; "controlled prompting" and "iterative
  refinement" are named as better ways.

## What is not known

- Nobody has tested a fixed personal bank of thousands of ideas. At that size the map cannot list every idea; it
  would list topics and leave the rest to word search. That part is our guess, to be tested.
- Sources 3, 4, 5 and 8–12 were read as abstracts or summaries, not in full.
