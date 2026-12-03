# Unfold

**Status: Draft** · Owner: the owner · Last checked: 2026-11-30

**For:** the owner, and any agent that must find knowledge in a bank of written ideas
**What:** a knowledge bank that agents reach through a map: the map first, the one file when needed
**Why:** the owner, 2026-11-30: "every time I cannot explain the agent"

The name comes from the pattern it follows, **progressive disclosure**: the agent sees a short map first and opens
the full file only when it needs it. Knowledge unfolds step by step.

## The problem

We have knowledge (study notes, rules) that is written once and rarely changes. Agents must reach the one relevant
idea quickly, even among hundreds or thousands, without the owner explaining it every time. Today the notes are long, ideas
repeat, and there is no map.

The owner, 2026-11-30: "Organizing the nodes in a way that it's easy for the agent to reach is an idea; it should reach it
easily, even when there are hundreds of things exactly."

## Why we need it (the necessity)

- **The owner explains the same knowledge to agents again and again.** The owner: "every time I cannot explain the agent".
- **Telling an agent "go and read it" does not work.** It reads everything, or the wrong part.
- **The knowledge is fixed, so the hard work can be done once.** The owner: "This is a knowledge bank which doesn't change
  every day… These are written one time and they are fixed."
- **Nothing we found fits as it is.** The tools we found keep everyday notes up to date; that is not our problem
  ([research](docs/research.md)). The official OKF skills come closest, so we copy them and cut them down.

## Not solving

Updating everyday notes. The owner, 2026-11-30: "That is a different problem, we are not solving that problem."

## Done means

On 10 real questions, an agent with the bank answers more of them right than without it.

## Where things are

| Path | What |
|---|---|
| [docs/idea.md](docs/idea.md) | The raw idea, in the owner's words, and how we got to it |
| [docs/decisions/README.md](docs/decisions/README.md) | Every decision in order: the question, the owner's words, what we found, why |
| [docs/research.md](docs/research.md) | The sources: what each found and how far to trust it |
| [docs/plan.md](docs/plan.md) | The phases, each with "done means" |
| [docs/study.md](docs/study.md) | Each part of the official OKF skills: keep, cut or change |
| [docs/design/](docs/design/README.md) | The designs: [design.md](docs/design/design.md) (the whole flow, the reading side) and [design-v2.md](docs/design/design-v2.md) (the writing side since v2) |
| [upstream/](upstream/README.md) | The official OKF repository, cloned as it is, to copy from |
| [.claude-plugin/marketplace.json](.claude-plugin/marketplace.json) | The marketplace that offers the `unfold` plugin |
| [plugin/](plugin/README.md) | The plugin: the writer skill `unfold-write` and the reader skill `unfold-read`, with their scripts |
| [samples/bank/](samples/README.md) | A sample bank of 4 of the owner's ideas, built with the writer skill |
| [tests/](tests/README.md) | The pytest tests of the scripts |
| [checks/](checks/README.md) | Proof scripts written before each build |
| [LICENSE.md](LICENSE.md) | The Apache-2.0 licence of the OKF code we copied |

## Install

In Claude Code:

```
/plugin marketplace add Dhana009/unfold
/plugin install unfold@unfold
```

The map reaches agents through one line that names the bank's root `index.md` ([design](docs/design/design.md), "Where a
bank lives"):

- **Repository scope:** add `@<bank>/index.md` to that repository's `CLAUDE.md`.
- **System scope:** add `@<bank>/index.md` to `~/.claude/CLAUDE.md`, so every session loads it.

**Approve the map link once.** Claude Code loads an `@` line that points outside the project only after a person approves
it once for that project; it asks in the first interactive session. Until then, and in background runs (`claude -p`), the
line is skipped without a word, so the agent never sees the map. Found by the agent test (T10b), 2026-11-30, for a
project's `CLAUDE.md`; not yet checked for `~/.claude/CLAUDE.md`.

The plugin's hook also searches the banks with every message and adds the best 5 idea lines to the agent's context
([decision 0015](docs/decisions/finding/0015-code-starts-search.md)). List the bank roots it searches in a JSON file;
both files apply, and a relative root is read from the folder that holds `.claude/`:

- **Repository scope:** `<repository>/.claude/unfold.json`
- **System scope:** `~/.claude/unfold.json`

```json
{"banks": ["/path/to/bank"]}
```

Build each bank's search index once, and again after the bank changes:
`python3 plugin/skills/unfold-read/scripts/build_search.py /path/to/bank`. With no index, the hook adds a one-line hint
instead of ideas.

## Works with plugboard

[plugboard](https://github.com/Dhana009/plugboard) gives Claude Code features one shared panel. With it installed,
Unfold says hello to its hub at session start, and a bank whose search index is missing or out of date is reported
there as a warning notice. Its two settings, search each message on or off and ideas per message, show on the panel's
Home ([decision 0026](docs/decisions/store-and-build/0026-hook-settings-in-userconfig.md)). Without plugboard, Unfold works as before; that warning is a toast
([decision 0025](docs/decisions/store-and-build/0025-plug-into-plugboard.md)).

```
/plugin marketplace add Dhana009/plugboard
/plugin install mods-hub@plugboard
```

## Credit

Unfold is built on the [Open Knowledge Format](https://github.com/open-knowledge-format/open-knowledge-format) (OKF),
designed by Sam McVeety and Amir Hormati (Google Cloud). The skills and scripts in `plugin/` are modified copies of
OKF's `okf-generate` and `okf-consume` skills, used under the Apache License 2.0 ([LICENSE.md](LICENSE.md)). Each
copied file keeps its licence header and says what Unfold changed.

The hub client in `plugin/hooks/register.ts`, `plugin/types/mods-hub.d.ts` and `plugin/tests/hub.ts` are copied from
[plugboard](https://github.com/Dhana009/plugboard), built on [claude-mods](https://github.com/Plagemes/claude-mods) by
Plagemes and contributors, under the MIT licence ([plugin/NOTICE-plugboard.md](plugin/NOTICE-plugboard.md)).
