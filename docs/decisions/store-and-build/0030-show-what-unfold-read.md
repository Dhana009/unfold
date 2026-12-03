---
status: "accepted"
date: 2026-12-03
decision-makers: the owner
consulted: Claude (coordinator), fresheyes reviewers (design review unfold-v2-design, passed round 4)
informed: builders of Unfold
---

# "Show what Unfold read": a status line in the chat, shown by code, on by default

## Context and Problem Statement

The owner, 2026-12-03: "I get a confused that are you really reading the source material or it should give me some
confirmation… Keep that configuration on and off so that I feel confident"; "It should tell me unfold. I read these
things… without me telling everything"; "like status… in the chat". How does the person see, every time, that the
agent used the bank?

## Decision Drivers

* Shown every time, whatever the agent remembers
* The person can turn it off

## Considered Options

* Code shows a status line through Claude Code hooks (`systemMessage`), with a `showReads` switch in `userConfig`
* A rule in the reader skill asking the agent to say what it read
* A log file the person can open

## Decision Outcome

Chosen option: "Code shows a status line", because a hook runs every time and an instruction to the agent does not.
Lines: "Unfold · added N ideas: …" when the search hook adds ideas, "Unfold · read: <path>, <title>" when the agent
opens a bank page, and "Unfold · searched: …" when it runs a bank search. On by default; the switch shows in
`/config` and on the plugboard panel, as decision [0026](0026-hook-settings-in-userconfig.md) set up.

### Consequences

* Good, because the person sees bank use without asking
* Bad, because one more line in the chat; the switch turns it off

### Confirmation

Tests for each line and for the switch off; in a real session, each of the three lines seen once (plan v2.4).

## Pros and Cons of the Options

### Code shows a status line

* Good, because hooks always run
* Bad, because it depends on Claude Code's hook output format

### A rule in the reader skill

* Good, because no code
* Bad, because agents skip instructions about half the time (decision 0015)

### A log file

* Good, because complete
* Bad, because the person must go and look
