---
name: unfold-write
description: Create, update, repair, or validate an Unfold knowledge bank, including recording a verification. An Unfold bank is an Open Knowledge Format (OKF) v0.3 bundle that holds one idea per Markdown file, grouped in topic folders, with index.md maps that agents read first. Use this skill when the user asks to turn notes into idea files, add an idea to a bank, rebuild a bank's maps, or check a bank. Use this skill, not unfold-read, to repair a bank or to record a verification.
license: Apache-2.0
metadata:
  version: "0.1.0"
  based_on: "okf-generate 0.1.0 by Google (Open Knowledge Format)"
---

<!-- Modified for Unfold, 2026-11-30: one idea per file, folders by topic, descriptions start "Use when", every source a public URL or a cleaned excerpt inside the bank under references/ (decision 0019), the idea body in the pattern form (decision 0020; refined 2026-11-30: full self-contained sections, no summarizing, a coverage check by a different agent; split by idea, not by size: the "and" test, one line plus an exact link for another idea, case notes for shared worked examples), no personal names (decision 0021), index.md files built by scripts/build_index.py; the database parts and the migration section cut. -->

# Write an Unfold bank

**Running the scripts:** run every script by its full path. Below, `<skill-dir>` means this skill's base directory,
which Claude Code shows when the skill loads (it ends in `skills/<this skill>`). Do not `cd` into it: Claude Code blocks a
`cd` outside the working folder. (Fixed 2026-11-30 after the agent test, T10b: two sessions were blocked.)

This skill produces an Unfold bank: an OKF v0.3 bundle in which each file holds one idea and records the source of each claim. The specification is [`SPEC.md`](https://github.com/open-knowledge-format/open-knowledge-format/blob/main/SPEC.md) in the OKF repository. [references/frontmatter.md](references/frontmatter.md) lists every field. [references/templates.md](references/templates.md) gives a template for each document type. [references/question-examples.md](references/question-examples.md) gives the example questions for step 4.

A bank is a directory tree. A concept is a Markdown file whose frontmatter has a non-empty `type`. In a bank, each concept is one idea. A Markdown file without frontmatter or without `type`, such as a `README.md`, is not a concept. The file names `index.md` and `log.md` are reserved at every level. The bank root also holds `topics.yaml`, which gives each topic folder its one-line purpose.

To answer questions from a bank, use the `unfold-read` skill.

## Rules

1. **Write only what a source supports.** Do not invent facts, numbers, owners, rules, or review dates. Keep the words of the person who wrote the note. If a fact has no source, omit it or ask the user.
2. **Record provenance.** List the sources of each idea in `sources`. Attach each specific claim to its source with a footnote whose label is the source `id`.
3. **Record authorship honestly.** Set `generated.by` to your own actor, `<tool>/<model>`, where `<tool>` is the agent product, such as `claude-code`, `codex`, or `antigravity`.
4. **Do not claim a verification that did not occur.** Do not add a `verified` entry to content that you generated in this run. Add a `human:<id>` entry only when that person confirmed the content, asked you to record it, and stated their id. Never infer an id from the machine, such as a login name or git configuration. Without an id, record no verification and say why.
5. **Keep what you do not own.** When you update a file, keep its unknown keys, its `verified` history, and text that a person wrote. Do not rewrite values that you did not change.
6. **Keep the bank self-contained.** Every `sources[].resource` of an idea is a public `https://` URL or a file inside the bank under `/references/`. Never a path on anyone's machine: a stranger with only the bank must be able to open every source.
7. **Copy only what the licence allows.** Copy a source's text only where its licence allows it, and credit the original by title, author and link. Otherwise write it in your own words and quote at most a sentence or two. Name the licence in the source `title` when it limits use, for example `CC BY-NC-ND 4.0`.
8. **Publish study notes only as cleaned excerpts.** When an idea uses a person's own study notes, publish only the lines it uses, under `/references/study-notes/`, as a `Reference` file (see [references/templates.md](references/templates.md)). Remove chat ids, private paths and personal names. Call them "study notes".
9. **No personal names.** Write "the author" where a person must be named, in ideas, excerpts, source titles and the log.
10. **Cite places by section, not by line number.** Line numbers change with every edit; a section name survives.
11. **Mark every sentence about a worked example.** A line that says what a worked example is (such as the one-job guard) carries the mark of the source that says it, even when it repeats the case note in one line. (Found in 6 of 9 notes by the source checks, 2026-12-01.)
12. **Cite a linked idea's summary where its words come from.** A one-line explanation of another idea cites the section that holds those words (that idea's own study card has its own source id and anchor), or is labelled "Our own summary of that note". Never cite a source that only says the two ideas connect. (Found in 5 of 9 notes, 2026-12-01.)

## Procedure

### 1. Set the scope

1. Find or choose the bank root. If the bank exists, read its root `index.md`, `topics.yaml`, and `log.md` first, and note its `okf_version`.
2. List the sources that you can read, such as the user's notes, documentation pages, and runbooks.
3. Tell the user which sources you cannot read.
4. If the scope is not clear, ask the user which notes or topics to include.

### 2. Plan the tree

1. Plan one idea per file, in full. The concept ID is the file path without `.md`. Split by idea, never by size (decision 0020, "split by idea"):
   - **The "and" test.** Say what the note is about in one sentence. If an "and" in that sentence joins two ideas (not two parts of one idea), plan two notes. "Watch slow numbers on purpose" is one idea; "watch slow numbers on purpose and choose each number from its goal" is two.
   - **Length alone is never a reason to split.** A long note that passes the "and" test stays one note: a section may be long. A short note that fails it is still two notes.
   - **A worked example used by several notes is its own case note** (`type: Case`, the Case template in [references/templates.md](references/templates.md)): the situation, what was done, what happened, and which ideas it shows. Each idea that uses it keeps a short "In practice" in its own words and links to the case note for the full story. A worked example used by one note only stays in that note's "In practice".
2. Group ideas in folders by topic, not by kind of document, for example `change-over-time/` or `writing-it-down/`. Reuse the topic folders that the bank already has. Every idea lives in a topic folder, never directly in the bank root.
3. The root `index.md` is the map an agent always sees, so it lists topics only, one line each, and stays at most `map_max_lines` lines (in `plugin/settings.json`, 100). When the topics would pass that limit, group related topics under a broader topic folder instead of adding more lines to the root.
4. Give each new topic folder a line in `topics.yaml` at the bank root: `<folder path>: <one-line purpose>`, for example `change-over-time: Ideas about code that has to live for years.`
5. Use stable lowercase file names, and never two paths that differ only by case.
6. Do not name an idea `index.md` or `log.md`.
7. If you plan more than 10 files, show the planned tree to the user before you write them.
8. **Plan for speed.** Next to each idea in the plan, list the sources it cites. Mark every source excerpt that already exists as a file: you copy those with one command (step 5.6) and never type them out. A plan of more than 4 ideas is written side by side (step 3, "Side by side"). Typing every file in one long sequence made a 12-idea topic take 23 minutes, almost all of it model turns, not tool time (docs/issues/2026-12-02-writing-a-topic-is-slow.md).

### 3. Write each idea

**Side by side.** The ideas of one topic do not depend on each other while they are written. When you can start helper agents (subagents) and the plan has more than 4 ideas, split the ideas across up to 4 writer helpers, each with its own list of files. Give each helper this skill, the whole plan (every planned path with its one-line description, so its links resolve), and the sources of its own ideas. Each helper writes each of its files whole, in one write, with its questions (step 4) and its links (step 5), and changes no other file: not the index files, `log.md`, `topics.yaml` or the search index. When every helper has finished, you run the coverage checks (step 3.8), then steps 4.10, 7 and 8 once, for the whole topic. Without helpers, write the files one after another, each in one write.

1. Start the file with a line that is exactly `---`, and end the frontmatter with the next `---` line.
2. Set `type` to a short descriptive name, usually `Idea`. Use `Procedure` for steps to follow. Reuse the type names that the bank already uses.
3. Write `description` in one or two sentences. Start it with "Use when" and the situation in which an agent needs the idea. Then say what the idea says. For example: `Use when changing anything users or agents can see, such as a message, an output or a format. People rely on all visible behaviour, so keep it fixed or keep it hidden.` The map shows this line, and an agent decides from it whether to open the file.
4. Write `tags` as a YAML list, for example `[interfaces, compatibility]`. Add other words that a person might use for the idea, so that a word search finds it. A consumer reads a scalar `tags` value as one tag, so `tags: a, b` is the single tag `a, b`.
5. Write `generated.at` and `verified[].at` as RFC 3339 date-times with an offset, such as `"2026-06-30T14:00:00Z"`. Other timestamps can also be a date, such as `"2026-12-31"`, which means 00:00 UTC on that day.
6. Follow the syntax rules in [references/frontmatter.md](references/frontmatter.md#syntax-section-4). Quote timestamps, actors, and values that look like numbers or booleans. Do not repeat a key.
7. Write the body in the pattern form of the Idea template in [references/templates.md](references/templates.md), in this order: the everyday example as a bold lead line, then `## Problem`, `## Solution`, `## Why it works`, `## Other options and limits`, `## In practice`, `## Related`, then the footnotes. There is no length limit: a section may be long.
   - **Do not summarize.** Keep every point, example, number, rule, reason and quote of the source note, and of the sources it cites, that the idea needs. Shortening loses details, and the intent of the note goes with them. If a point does not belong in this idea, say where it went (another idea, or dropped and why) in your report.
   - **Each section is self-contained.** A reader who opens only that section still understands it: say what a thing is where you use it (for example, "the guard, a check that runs each time a coding agent saves a file"), even if an earlier section already said so. Do not write "as above".
   - **Problem:** state the problem plainly: what goes wrong, when, and the forces in it, with the source's examples and numbers. Every idea states its problem.
   - **Solution:** state the solution concretely enough to act on, step by step where the sources give steps: what to look at, how to choose it, how often, who looks, and what to do when it moves or fails, as far as the sources say. Where a source does not say (for example, how often), write that it does not say; never invent a number, a schedule or an owner. A worksheet or table in the source note goes into the Solution as a tool the reader can fill in, with its example row. Every idea states its solution.
   - **Why it works:** the reason the solution answers the problem, with the source's own reasons and numbers.
   - **Other options and limits:** each other way people try, why it falls short or when it is the better choice, and the limits of this idea.
   - **In practice:** one real case where the idea was applied: what was done, what was decided and why, the person's own words, and the numbers.
   - **When the note uses another idea, give it one line plus an exact link.** Explain the other idea in one line where you use it, so the reader can go on without leaving, and link to that idea's note, which holds its details once. Do not copy the other idea's details into this note.
   - **Related:** link ideas in the bank, each with one line on how it relates. While a bank is being converted, an idea that is not in the bank yet gets a one-line definition and "(Not yet in this bank.)", so the reader needs nothing else; the validator reports each one as `U206`. A fully converted bank has none: `validate.py --complete` turns `U206` and broken links (`W115`) into errors.
   - Every question in `x-unfold-questions` must be answered by the body.
8. **Run the coverage check, side by side, and fix each note in one pass.** The writer does not check its own note. After writing, give a different agent (a fresh session or subagent that did not write the note) the original note, the sources it cites, and the new note. It lists every point of the original as atomic facts, one fact per line (the method of FActScore, Min et al. 2023, https://arxiv.org/abs/2305.14251), and marks for each line where it appears in the new note (the section) or "missing". Start one checker per note, or per small group of notes, all at the same time, not one after another. Then fix each note in one pass: read its whole list and rewrite the note once with every missing point added back, not one small edit per point. Add every missing point back, or explain in the note's log entry why it was removed. Keep the list outside the bank, beside the change (for example in the pull request), so a reviewer can see it.

### 4. Write the questions this idea answers

An agent that needs an idea usually does not know its name, so it searches with the words of its task. The questions give the idea those words. Write them once, when you write or change the idea.

1. Store them in the frontmatter as `x-unfold-questions`, a YAML list with one question per item, each in double quotes. OKF reserves keys that start with `x-` for a producer's own fields.
2. Write about 10 questions per idea, at least 8 and at most 12.
3. Write every question as the same character, every time: someone in the middle of a task who needs this idea but does not know its name. Ask yourself: "Suppose I am in the middle of my work and this idea would help me. What would I ask?" Use the words of the work, not the words of the idea.
4. Use each of these six kinds at least once where it fits:
   - **Name:** the idea by its name, for example "What makes a pull request small enough?"
   - **Task:** a task in work words, for example "I have a feature that touches twenty files; how do I split it so a reviewer can follow it?"
   - **Problem:** a problem the person hit, for example "My pull request has waited a week and nobody can follow it; what went wrong?"
   - **Doubt or decision:** a choice the person is unsure of, for example "Should I expose this helper function to other modules or keep it private?"
   - **Other words:** the words other people use for the same thing, for example "What is information hiding, or a deep module?"
   - **Comparison:** this idea against a near one, or two options it decides between, for example "What is the difference between a deep module and a shallow one?"
5. Cover every part of the idea: what it says, its everyday example, each rule or step in it, and how it is applied. No two questions may ask the same thing.
6. Write only questions that this idea really answers. Drop generic or vague questions, such as "What is a good practice?", that many ideas answer equally.
7. Write at least 6 questions that use none of the words of the title. The name question uses the title; most of the others must not, because they are the other routes to the idea.
8. End each question with `?`.
9. Before you write, read [references/question-examples.md](references/question-examples.md), the fixed set of good examples, and match their shape.
10. After you write the questions, run the round-trip check. It searches the bank with each question and lists every question whose own idea is not in the top 10 (`roundtrip_top_k` in `plugin/settings.json`), with the rank its idea reached or "not found":

    ```bash
    python3 <skill-dir>/scripts/roundtrip.py <bank-root>
    ```

11. Drop each failing question; do not reword it until it passes. A question bent to find its idea no longer tests whether someone in the middle of their work would find it. To drop every failing question at once, run `python3 <skill-dir>/scripts/roundtrip.py <bank-root> --drop`; it deletes only those lines and rebuilds the search index. Keep at least 8 questions per idea: if an idea falls below 8, write new questions about parts of the idea that no kept question covers, and run the check again until it exits 0.

### 5. Link ideas and write paths

1. When the text names another idea in the bank, link to it with a standard Markdown link, once per section and not from headings or code. The link is exact: the path of that idea's file, never a folder or a search.
2. Write links in the body relative to the file, for example `../writing-it-down/docs-rot.md`, because that form displays correctly on GitHub.
3. Write path fields (`resource`, `sources[].resource`, `superseded_by`) inside the bank with a leading `/`, for example `/writing-it-down/docs-rot.md`. A path field without a leading `/` resolves from the directory of its file, not from the bank root.
4. Cite a public source by its `https://` URL, with the section anchor when the page has one, for example `https://abseil.io/resources/swe-book/html/ch01.html#scale_and_efficiency`. Cite a note that is not public by a cleaned excerpt inside the bank, for example `/references/study-notes/google-book-ch01.md` (rules 6 to 8). Percent-encode spaces, such as `my%20note.md`.
5. Link only to ideas that exist or that you create in this run. If the note links to an idea that is not in the bank, keep its words and drop the link.
6. **Copy excerpts that already exist; never type them out.** When an excerpt you cite already exists as a file, such as one saved during research, list each one in a small YAML plan (its `from`, `to` under `references/`, `title`, `description`, `tags` and `source`; the format is at the top of the script) and copy them all with one command:

   ```bash
   python3 <skill-dir>/scripts/copy_excerpt.py <bank-root> <plan.yaml> --by "<your actor>"
   ```

   It writes each Reference file with its header and the text word for word, and lists every line that looks like a path on someone's machine, for you to remove (rule 8; it then exits 1). Rules 7 to 9 still apply to what you copy. Write an excerpt by hand only when no file holds it yet.

### 6. Record provenance, trust, and lifecycle

1. Give each `sources` entry a stable `id`, the required `resource`, and a `title`.
2. Add `author` (an actor) or `last_modified` only when you have the real value.
3. Cite a specific claim with a footnote, for example `People rely on everything your code does.[^google-ch1]`. Define it as `[^google-ch1]: Software Engineering at Google, ch. 1, Scale and Efficiency`, naming the section, not a line number. The label must equal a `sources[].id`. Do not use numbered labels such as `[^1]`.
4. Set `generated: { by: "<your actor>", at: "<current UTC time>" }` on each idea that you create or change in meaning. If your change only fixes format, whitespace, or links, keep the existing `generated` value.
5. Write actors as `<producer>/<version>` or `<scheme>:<id>`, with the schemes `human:`, `team:`, and `process:`. Only `human:` gives the human-reviewed trust tier.
6. For normal content, omit `status`. A missing `status` means `stable`.
7. If the content is incomplete or needs review by its owner, set `status: draft`.
8. If an idea is retired, keep the file with its text and `verified` history, and set `status: deprecated`. If a replacement exists, set `superseded_by` to its path, and state the reason in the body.
9. To move or rename an idea, keep its `generated` and `verified` values, because a move does not change its meaning. Keep a short deprecated idea at the old path with `superseded_by` set to the new path.
10. Set `stale_after` only when a source has a known review or refresh cycle. Do not guess a date.

### 7. Build the index files and write the log

1. Do not write `index.md` by hand. Give the root `index.md` frontmatter with `okf_version: "0.3"`, a `title`, a one-sentence `description` of the scope of the bank and when to use it, and a `license` when you know it. Agents use the description to choose a bank.
2. Run the index builder:

   ```bash
   python3 <skill-dir>/scripts/build_index.py <bank-root>
   ```

   It rewrites every `index.md` from the frontmatter of the files: each entry is `* [Title](path) - description`, grouped under headings, with the topic folders listed and their purpose taken from `topics.yaml`. The root map lists topics only; ideas appear in their topic folder's `index.md`. It keeps the root frontmatter as it is. Running it twice gives the same files.
3. Add an entry to `log.md` for the change. Do not put frontmatter in `log.md`. Use a `## YYYY-MM-DD` heading and put the newest date first.
4. Rebuild the search index,:

   ```bash
   python3 <skill-dir>/../unfold-read/scripts/build_search.py <bank-root>
   ```

   Every search checks only the topic folders and `log.md` for changes, so an idea edited in place is found by the old index until you rebuild it (docs/decisions/finding/0017-change-check-at-rebuild.md). Rebuild after every change, even a small one.

### 8. Validate

1. Run the validator:

   ```bash
   python3 <skill-dir>/scripts/validate.py <bank-root>
   ```

2. Fix each error. Errors mark conformance failures (section 11.1).
3. Fix each warning, or tell the user why you kept it. Warning `W120`, a file that is not a concept, is correct only for documentation such as a `README.md`. Warning `U201` means a description does not say "Use when"; `U202` means an idea has no sources. `U203` means the root map has more than `map_max_lines` lines: group related topics under a broader one. `U204` means an idea sits in the bank root: move it into a topic folder. `U205` means the search index no longer matches the files: run `build_search.py` (step 7). Info `U206` means a related idea is named as not yet in the bank ("Not yet in this bank" or similar) and not linked: write that idea's note and link it.
4. Read the info findings, such as stale ideas and verifications older than the content.
5. When every note of the bank has been converted, run the validator with `--complete`. It fails (exit 1) on any `U206` and on any broken link (`W115`): every idea named is written and linked, and every link resolves.
6. If you cannot run the script, check the conformance rules of section 11.1 by hand.

The scripts need Python 3.9 or later and PyYAML. Use `--json` for structured output and `--strict` to fail on warnings.

### 9. Report

Tell the user:

- the files that you created or changed,
- the ideas that you marked `draft` or `deprecated`,
- the ideas that now need a new verification,
- the facts that you could not source,
- the validation result,
- how long the run took (the UTC time of your first write and of your last check) and how many files you wrote, so a slow run is seen and can be compared with the next one.

## Update an existing bank

1. Change only what your sources support. Keep the other content and its exact form.
2. Update `generated.at` only for a change in meaning. When the meaning changes, rewrite `x-unfold-questions` so that they match the new text (step 4).
3. Keep each `verified` entry. A verification counts only when it is not older than `generated.at`, so a change in meaning needs a new verification. Tell the user.
4. After any change, run these three, in this order:

   ```bash
   python3 <skill-dir>/scripts/build_index.py <bank-root>
   python3 <skill-dir>/../unfold-read/scripts/build_search.py <bank-root>
   python3 <skill-dir>/scripts/validate.py <bank-root>
   ```
