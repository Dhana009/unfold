---
status: "accepted"
date: 2026-12-02
decision-makers: the owner
consulted: Claude (coordinator)
informed: builders of Unfold, the plugboard session
---

# Unfold plugs into the plugboard hub, and still works without it

## Context and Problem Statement

[plugboard](https://github.com/Dhana009/plugboard) is a hub that gives every Claude Code feature one shared panel, one
place for notices and one contract (its `docs/MOD_CONTRACT.md`; built on claude-mods by Plagemes, MIT). The owner,
2026-12-02: "First, connect it to that so that we can install it, and you have to connect it to that plot mod hub"; "you
do not need to worry about all those things like a UI design… that is something we will take later." Unfold today is a
command hook (`search_on_prompt.py`) and two skills; it has no way to talk to the hub, and a bank whose search index is
missing is reported only as a hint line inside the chat.

## Decision Drivers

* Unfold keeps working exactly as before when plugboard is not installed (the contract's first rule)
* One home for each rule: which banks exist and when an index is stale stay in the Python scripts
* No screen yet: the owner put the panel's look later
* The contract's checks pass: `claude plugin validate`, tests with and without the hub

## Considered Options

* A hooks module (`hooks/register.ts`) beside the existing command hook: hello at start, a warning when an index needs a build, nothing else
* The same, plus a tab and quick settings on the panel now
* A separate plugin that only talks to the hub

## Decision Outcome

Chosen option: "A hooks module beside the existing command hook", because it is the smallest change that makes the hub
list Unfold and carry its one warning, keeps one plugin to install, and leaves the screen for later as the owner asked.

The module asks `hooks/bank_status.py` which banks need a build, so the bank rules are not written twice. Hub calls go
through plugboard's copied hub client, which falls back when there is no hub (the warning then shows as a toast).

### Consequences

* Good, because with plugboard installed the hub lists Unfold and carries the index warning as a notice (only `error` and `critical` notices become cards on its Home)
* Good, because without plugboard nothing changes but one toast when an index needs a build
* Bad, because Unfold now holds three copied files from plugboard that must be refreshed with its `sync-shared.mjs`
* Bad, because a Python process starts once per session, about a second after start, to check the banks

### Confirmation

`claude plugin validate plugin` passes; `claude plugin test plugin` passes the 4 hub-link tests (with the stand-in
hub and without it); `python3 -m pytest -q tests` passes, with `test_bank_status.py`; in a session with plugboard
installed, `/hub` lists Unfold.

## Pros and Cons of the Options

### A hooks module beside the command hook

* Good, because one plugin, one install line, and the search hook is untouched
* Bad, because the plugin now has code in two languages (Python and TypeScript)

### Module plus a tab and quick settings now

* Good, because the panel would show Unfold's state and switches
* Bad, because the owner put the screen later, and quick settings would move Unfold's settings out of
  `plugin/settings.json` and `unfold.json`, a decision of its own

### A separate hub-only plugin

* Good, because Unfold's own folder stays Python only
* Bad, because people install two plugins for one feature

## More Information

The owner said "yes" to this plan on 2026-12-02. Tested first on a copy: a plugin's `hooks.json` may hold both a
`hooks` block and `modules`, and `claude plugin validate` loads both. Not done here: a row for Unfold in plugboard's
"Features that plug in" table, which belongs to the plugboard repository.
