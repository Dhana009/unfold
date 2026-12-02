---
status: "accepted"
date: 2026-12-02
decision-makers: the owner
consulted: Claude (coordinator)
informed: builders of Unfold, the plugboard session
---

# The search hook's two settings live in the plugin's userConfig

## Context and Problem Statement

After decision 0025 Unfold says hello to the plugboard hub, but the hub's Home lists a plugged-in plugin only through
its settings switches, and those come from the plugin's `userConfig` (plugboard's `docs/PLUG_IN.md`, step 4). Unfold
had none: its one hook value, `hook_top_n`, lived in `plugin/settings.json`, so `/hub` showed nothing of Unfold.

## Decision Drivers

* The owner can see Unfold on the panel and change it there
* One home per value: a value moved, not copied
* Unfold keeps working without plugboard (the values are also in `/config`)

## Considered Options

* Two `userConfig` fields: `searchEachMessage` (on/off) and `ideasPerMessage` (number, moved from `hook_top_n`)
* A panel tab of Unfold's own
* Nothing: Unfold shows only when it sends a warning

## Decision Outcome

Chosen option: "Two userConfig fields", because it makes Unfold visible on Home at once, needs no screen design, and the
on/off switch is useful in itself. `hook_top_n` is removed from `plugin/settings.json`; its default (5) is now the
`ideasPerMessage` default in `plugin/.claude-plugin/plugin.json`.

Claude Code passes a stored value to the command hook as `CLAUDE_PLUGIN_OPTION_<NAME>` (checked 2026-12-02 with a
test plugin: `CLAUDE_PLUGIN_OPTION_IDEAS=7` after setting it in `pluginConfigs`; nothing is passed while a value is
unset), so `search_on_prompt.py` reads that variable and falls back to the manifest's default. A value it cannot read
counts as unset.

### Consequences

* Good, because `/hub` lists Unfold with `Search each message [Off][On]` and `Ideas per message [−] 5 [+]`
* Good, because the same two values are rows in `/config` without plugboard
* Bad, because the other search values stay in `plugin/settings.json`, so Unfold's values now have two homes by kind:
  the person's choices in `userConfig`, the builders' tuning in `settings.json`

### Confirmation

`python3 -m pytest -q tests` passes, with tests for the cap from the panel, the switch off, and unreadable values;
`checks/check_t8.sh` checks the default of 5 in `plugin.json`; in a session with plugboard, `/hub` shows both rows
under Unfold.

## Pros and Cons of the Options

### Two userConfig fields

* Good, because visible now, and a switch people want
* Bad, because a value moved home, and readers of `settings.json` must look in `plugin.json` for it

### A tab of its own

* Good, because room for more than settings
* Bad, because a screen to design, which the owner put later

### Nothing

* Good, because no change
* Bad, because Unfold stays invisible on the panel

## More Information

The owner picked option A ("a") on 2026-12-02. Follows decision 0025.
