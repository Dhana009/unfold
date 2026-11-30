---
name: unfold-read
description: Answer questions and act from an Unfold knowledge bank, an Open Knowledge Format (OKF) v0.3 bundle of one-idea Markdown files with index.md maps, and report the provenance, trust tier, and freshness of every idea used. Use this skill when a task touches a topic on a bank's map (the map often reaches you through an @<bank>/index.md line in CLAUDE.md), when the user points at a bank, or asks what an idea, rule, or procedure in it says, or which ideas are stale, deprecated, or unverified.
license: Apache-2.0
metadata:
  version: "0.1.0"
  based_on: "okf-consume 0.1.0 by Google (Open Knowledge Format)"
---

<!-- Modified for Unfold, 2026-11-30: added "open the idea file before acting on a topic on the map", the local-file source rule, and "write the real need, then search" (docs/decisions.md D14); cut the database parts, older bundles, and bundles in other systems. -->

# Answer from an Unfold bank

**Running the scripts:** run every script by its full path. Below, `<skill-dir>` means this skill's base directory,
which Claude Code shows when the skill loads (it ends in `skills/<this skill>`). Do not `cd` into it: Claude Code blocks a
`cd` outside the working folder. (Fixed 2026-11-30 after the agent test, T10b: two sessions were blocked.)

This skill only reads a bank. If the task is to create, change, repair, or verify a bank, stop and use the `unfold-write` skill instead.

This skill answers questions and guides work from an Unfold bank, and reports how far the reader can trust each idea that it used. The specification is [`SPEC.md`](https://github.com/open-knowledge-format/open-knowledge-format/blob/main/SPEC.md) in the OKF repository. [references/trust.md](references/trust.md) gives the exact trust, freshness, conflict, path, and value rules.

The skill also has the search tool, see [scripts/](scripts/) (`build_search.py`, `search.py`). Step 2 of the procedure says how to use it. The search covers ideas and case notes only; sources (`type: Reference`) are reached through each note's footnotes (decision 0022).

## Rules

1. **Open the idea before you act on it.** When a task touches a topic on the map, open the idea file before you act. A map line alone is not enough: it says when the idea applies, not what to do.
2. **Answer from the bank.** If the bank does not cover the question, say so. Label any statement from general knowledge as general knowledge.
3. **Report trust.** For each idea that you use, report its trust tier, its status, and whether it is stale.
4. **Do not reject content.** Use an idea even if it has unknown keys, an unknown `type`, missing optional fields, or broken links (section 11.2).
5. **Do not change the bank.**

## Procedure

### 1. Find the bank root

1. Look for an `index.md` with frontmatter. That file marks the bank root, also when the bank is a subdirectory of a larger repository. A `CLAUDE.md` line such as `@<bank>/index.md` names it.
2. Read its `okf_version`, `title`, and `description`. The description states the scope of the bank and when to use it. If you have more than one bank, use the descriptions to choose.
3. If there is no root `index.md`, use the top directory whose `.md` files have frontmatter with a `type` field.

### 2. Find the relevant ideas

Do not read the whole bank at once. Do these steps in order.

Ideas may already be in your context: the plugin's hook searches the configured banks with every message and adds up to five lines under "Possibly relevant ideas from the Unfold bank". Those lines come from the raw message, not from the need. Open the ones that fit the need. If none fit, or the hook says the index is missing or out of date, still do steps 1 to 4.

1. **Write the real need.** Write the real need of the task in one short line, in plain work words, without the story around it. If the task has several needs, write one line for each. The line must make sense to someone who has not read the request. [references/need-examples.md](references/need-examples.md) shows long requests and their need lines; follow them.
2. **Search with the need line.** Run `python3 <skill-dir>/scripts/search.py <bank-root> "<need line>"`, once for each need line. If it says that there is no index yet, or warns on stderr that the index is stale, run `python3 <skill-dir>/scripts/build_search.py <bank-root>` first, then search again. Each search checks only the topic folders and `log.md` for changes, so it stays fast on a large bank. If you suspect an idea was edited by hand since the last build, add `--full-check`: it checks every file, which notices an edit in place but is slow on a large bank.
3. **Open each idea file that fits.** Read the returned lines, one idea per line: path, title, description. Then open each idea file that fits the need, usually one to three, before you act. A result line alone is not enough: it says when the idea applies, not what to do.
4. **Try other wordings.** If nothing fits, search again with two or three other wordings of the need: other words for the same thing, a narrower need, or a broader one. If still nothing fits, say that the bank does not cover this need.

Other ways to look, when the search tool cannot run or to check a topic around a result:

- **Index files.** Read the root `index.md`, the map. Then read only the `index.md` files of the topic folders that relate to the task. Each entry's description starts with "Use when": match it to your situation. If a folder has no `index.md`, list its files and read the frontmatter of each.
- **Scan script.** Run `python3 <skill-dir>/scripts/scan.py <bank-root>`. It prints one entry per idea with its ID, type, trust tier, status, freshness, title, and description. Filter with `--type`, `--tag`, `--grep`, `--current`, `--stale`, `--deprecated`, or `--unverified`. Try two or three words with `--grep` when the first finds nothing. Use `--json` for structured output. The script needs Python 3.9 or later and PyYAML.

Before you answer, look for other ideas on the same topic, for example with `scan.py --grep`, so that you find any conflict.

### 3. Read each idea

1. An idea is a `.md` file whose frontmatter has a non-empty `type`. Skip `index.md`, `log.md`, files without frontmatter or `type`, and paths that start with `.`.
2. Read the frontmatter first: `type`, `title`, `description`, `tags`, `sources`, and the trust and lifecycle fields.
3. Read the whole body. Act on the full text, not on the map line.
4. Follow the links that relate to the task.
5. Resolve each link and path field with the rules in [references/trust.md](references/trust.md#paths). Do not read a path that resolves outside the bank root from the local file system.
6. A source written as a local file URI (scheme `file:`) is a note outside the bank. Cite it by its title and path. Open it only when the user asks you to check the source.
7. If a link target does not exist, treat it as missing knowledge, not as an error.

### 4. Judge trust and freshness

Do these checks for each idea that you use.

1. **Trust tier.** Use only current verification events. An event is current when its `at` is equal to or later than `generated.at`, or when `generated` is absent.
   - No current event means *unverified*.
   - Current events from non-`human:` actors only, such as `team:` or `process:`, mean *machine-confirmed*.
   - A current event from a `human:` actor means *human-reviewed*.

   If every event is older than `generated.at`, say that the idea was verified only before its last change.
2. **Status.** A missing `status` means `stable`.
   - If the status is `draft`, say that the idea is a draft.
   - If the status is `deprecated`, do not present the idea as current. Follow `superseded_by` to the replacement. If `superseded_by` is absent, look for the replacement in the links and the body. Say that you did this.
   - If the status is any other value, the idea is not current. Show the raw value.
3. **Freshness.** The idea is stale when the current time is at or after `stale_after`. A date without a time means the start of that day in UTC. Say when the idea became stale. If `stale_after` does not parse, treat the idea as stale and say that the value is malformed. Stale means "check again", not "false". Most ideas in a bank are fixed and have no `stale_after`.

### 5. Resolve conflicts

If two ideas disagree, prefer them in this order. The first difference decides.

1. A current idea: its status is `stable` or `draft`.
2. A higher trust tier: human-reviewed, then machine-confirmed, then unverified.
3. An idea that is not stale.
4. The later `generated.at`.

Tell the user about the conflict and the choice that you made.

### 6. Answer

Give the answer first, or do the work. Then list the items below. Write each OKF term exactly as it appears here, not as a paraphrase.

- **Ideas used:** each idea ID with its trust tier (`unverified`, `machine-confirmed`, or `human-reviewed`), its status, and its freshness.
- **Citations:** for each footnote label `[^id]` that supports the answer, the `title` and `resource` of the `sources` entry with that `id`.
- **Gaps:** the parts of the question that the bank does not cover.

An idea with no trust fields is unverified. It is still usable.
