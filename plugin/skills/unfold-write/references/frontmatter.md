# OKF v0.3 frontmatter fields

<!-- From the Open Knowledge Format skills by Google, Apache-2.0. Modified for Unfold, 2026-11-30: cut the database fields and the usage fields (usage_count, usage_window); added the Unfold rules for description and sources (decision 0019), the type Reference, and the Unfold key x-unfold-questions. -->

This file lists every frontmatter field that OKF v0.3 defines. Section numbers refer to [`SPEC.md`](https://github.com/open-knowledge-format/open-knowledge-format/blob/main/SPEC.md). A producer can add other keys at any level. Name them `x-<producer>-<name>`, because future versions will not define keys that start with `x-`. A consumer keeps unknown keys and does not reject them (section 4.1).

## Syntax (section 4)

- The file starts with a line that is exactly `---`. The frontmatter ends at the next line that is exactly `---`.
- The frontmatter parses as a YAML 1.2 mapping with the core schema.
- A key does not repeat.
- Quote each value that looks like a number or a boolean, for example `okf_version: "0.3"`.
- Do not use custom YAML tags.
- When you change a file, do not rewrite the values that you did not change.

## Core fields (section 4.1)

| Field | Status | Value |
|---|---|---|
| `type` | Required | A short descriptive string, for example `Idea` or `Procedure`. Unfold uses `Reference` for a study-notes excerpt under `/references/study-notes/`. No central registry exists. A file without `type` is not a concept. |
| `title` | Optional | The display name. A consumer can derive one from the file name. |
| `description` | Optional in OKF; Unfold warns without it (`U201`) | One or two sentences that start with "Use when" and the situation in which an agent needs the idea, then what the idea says. Index files, search snippets, and previews use it. |
| `resource` | Optional | A URI that identifies the underlying asset. Omit it for an abstract concept. |
| `tags` | Optional | A YAML list of short strings. A scalar value is one tag. |

## Provenance (section 5.1)

| Field | Status | Value |
|---|---|---|
| `sources` | Optional in OKF; Unfold warns without it (`U202`) | A list of source entries. |
| `sources[].resource` | Required in each entry | In an idea: a public `https://` URL (with the section anchor when there is one), or a file inside the bank under `/references/`, such as `/references/study-notes/google-book-ch01.md`. Never a path on anyone's machine. A `Reference` excerpt may also name what it was cut from in words, such as `the author's own study notes (not published; this file is the excerpt)`. |
| `sources[].id` | Required when the body cites the source | A stable key. Footnote labels use it. |
| `sources[].title` | Unfold: always | The display label: the original's title, its author, and the section cited. Name the licence when it limits use, for example `CC BY-NC-ND 4.0`. Own notes are "Author's study notes", never a person's name. |
| `sources[].author` | Optional | The actor (section 7) that produced the source. It shows authority. |
| `sources[].last_modified` | Optional | When the source last changed. It shows recency. |

## Trust (sections 5.2 and 5.3)

| Field | Status | Value |
|---|---|---|
| `generated` | Optional | `{ by, at }`. It records how the current content was produced. |
| `generated.by` | Required in `generated` | An actor (section 7). |
| `generated.at` | Optional | The time of the last change in meaning. A change to format, whitespace, or links does not change it. |
| `verified` | Optional | A list of `{ by, at }` confirmation events. Both keys are required in an event. A single mapping counts as a list with one entry. |

A consumer derives the trust tier from the current events only. An event is current when its `at` is equal to or later than `generated.at`, or when `generated` is absent.

| Current events | Trust tier |
|---|---|
| None | unverified |
| Only actors without the `human:` scheme | machine-confirmed |
| At least one `human:` actor | human-reviewed |

## Unfold extension keys

OKF reserves keys that start with `x-` for a producer's own fields (section 4.1), so other OKF tools keep them and ignore them.

| Field | Status | Value |
|---|---|---|
| `x-unfold-questions` | Unfold: written for every idea | A YAML list of about 10 questions (8-12) that the idea answers, each a quoted string ending with `?`. They are written by someone in the middle of a task who needs the idea but does not know its name, and mix six kinds: the name, a task, a problem, a doubt or decision, other people's words, a comparison. At least 6 use none of the title's words. See [questions.md](questions.md) and [question-examples.md](question-examples.md). |
| `x-unfold-claim` | Unfold v2: written for every v2 idea | The idea's claim in 1–2 lines, the model's own words, no stronger than its quotes; checked by a fresh agent (step 8 of [../SKILL.md](../SKILL.md)). `build_pages.py` shows it at the top of the body. |
| `sources[].resource` as `library:<path>` | Unfold v2 | A private source in the owner's library (decision 0031), for example `library:reviewing-agent-work/why-review-rounds-never-end.md`; its quoted sentences are on the page. validate.py does not resolve it. |
| `x-unfold-quotes` | Unfold v2: marks a page as v2 | A list of quotes; each is a mapping of `source` (a `sources[].id`), `file` (a path inside the library), `sentences` (a list of numbers or `"first-last"`, numbered by `cut_source.py`) and `section` (`what-to-do`, `evidence`, `examples`, `limits` or `disagreements`). `build_pages.py` writes the body from it; validate.py checks it (U207) and the built body (U208). |

## Lifecycle (sections 5.4 and 5.5)

| Field | Status | Value |
|---|---|---|
| `status` | Optional | `draft`, `stable`, or `deprecated`. A missing value means `stable`. Any other value means that the concept is not current. |
| `superseded_by` | Optional | The path of the concept that replaces this one. It has a meaning only with `status: deprecated`. |
| `stale_after` | Optional | A timestamp. The concept is stale when the current time is at or after it. A value that does not parse counts as stale. |

## Root index only (section 8.1)

These keys are allowed only in the frontmatter of the bundle-root `index.md`. An `index.md` below the root has no frontmatter. `log.md` has no frontmatter.

| Field | Value |
|---|---|
| `okf_version` | The OKF version, as a quoted string such as `"0.3"`. |
| `title` | The display name of the bundle. |
| `description` | One sentence that states the scope of the bundle and when to use it. Agents use it to choose a bundle. |
| `license` | An SPDX expression, such as `CC-BY-4.0`, or the path of a license file in the bundle. |

## Value formats

- **Timestamp (section 5).** The timestamp keys are `generated.at`, `verified[].at`, `stale_after`, and `sources[].last_modified`. Each value is an RFC 3339 date-time with an offset, for example `"2026-06-30T14:00:00Z"`, or a date, for example `"2026-06-30"`, which means the start of that day in UTC. Use the date-time form for `generated.at` and `verified[].at`.
- **Actor (section 7).** `<producer>/<version>` for an agent or a tool, or `<scheme>:<id>`. The defined schemes are `human:` for a person, `team:` for a group, and `process:` for an automated process. Only `human:` gives the human-reviewed trust tier.
- **Path (section 6).** A URL, a path that starts with `/` and resolves from the bundle root, or another path that resolves from the directory of its file. Percent-encode a space as `%20`. Paths are case-sensitive.

## Fields from earlier versions (section 12.1 and Appendix B)

| Earlier form | v0.3 form |
|---|---|
| `timestamp` (v0.1) | `generated.at` |
| `# Citations` list in the body (v0.1) | `sources` entries and footnotes |
| A path field written from the bundle root without a leading `/` (v0.2) | The same path with a leading `/` |
| Frontmatter in `log.md` (v0.2) | No frontmatter |
