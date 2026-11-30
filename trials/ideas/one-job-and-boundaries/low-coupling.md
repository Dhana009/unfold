---
type: Idea
title: "Low coupling"
description: "Use when deciding how parts of a system depend on each other. Coupling is how much one part breaks when another changes; keep it low: few, listed dependencies, used only through each part's front door."
tags: [coupling, dependencies, modules, boundaries]
x-unfold-questions:
  - "What is low coupling?"
  - "We're adding Codex next to Claude Code; how do I make sure only one part of my tool has to be edited?"
  - "Every time one module changes, three others break; what is wrong with the design?"
  - "Should my module read another module's internal data directly or go through its public entry point?"
  - "How loosely should parts depend on each other, and how many dependencies should each have?"
  - "If A uses B, does a change to B or a change to A reach more tests, and why does the direction of a dependency matter?"
  - "How do I split a save-time guard into steps so that only the listening step knows the editor?"
  - "Why does a TV remote keep working when the maker redesigns every circuit inside the TV?"
  - "If I delete the weekly report job, should the guard still work?"
  - "How do I measure how much one part breaks when another part is edited?"
generated: { by: "claude-code/claude-opus-5-5", at: "2026-11-30T15:30:00Z" }
sources:
  - id: map
    resource: study notes, not published: knowledge-map/one-job-and-boundaries/low-coupling.md
    title: "Study notes, knowledge map: Low coupling"
  - id: google-ch18
    resource: study notes, not published: google-book/raw-notes/ch18-build-systems-dependencies.md
    title: "Google ch. 18, lines 26–27 (low coupling)"
  - id: google-ch23
    resource: study notes, not published: google-book/raw-notes/ch23-continuous-integration.md
    title: "Google ch. 23, section \"1b. Which\" (the direction of a change)"
  - id: cosmic-python
    resource: study notes, not published: design/raw-notes/design-summary.md
    title: "Cosmic Python, unit 4, lines 37–39 (the core never imports the outside; ports)"
  - id: notes
    resource: study notes, not published: google-book/my-notes-and-review/my-notes-first-pass.md
    title: "Study notes, lines 99–101"
  - id: notes-as
    resource: study notes, not published: google-book/my-notes-and-review/my-notes-before-relearning.md
    title: "Study notes as pasted 2026-11-16"
x-unfold-trial-role: planted
---

**Everyday example:** a TV and its remote. The remote only presses buttons. The maker can redesign every circuit inside
the TV, and the remote still works.[^map]

## What it says

**Coupling** is how much one part breaks when another part changes. Keep it low: each part depends on few others, and
they are listed. A part uses another only through its front door, never its inside. The direction matters too: if A uses
B, a change to B reaches A's tests as well; a change to A reaches only A's.[^map][^google-ch18][^google-ch23][^cosmic-python][^notes][^notes-as]

## Applied: the one-job guard

On each save the guard does four steps: 1 listen (read Claude Code's message), 2 count (2,000 or more blocks), 3 ask
("still one job?"), 4 answer (the fixed message). Only step 1 knows how Claude Code talks. When Claude Code changes, or
Codex is added, only step 1 changes; the author: "only 1 right". The weekly walk is a separate unit: delete it, and the guard
still works. The author's build notes 2 and 17.[^map]

## Worksheet question

An outside tool changes, or a new one is added. Which one step changes?[^map]

| Outside change | The one step that changes |
|---|---|
| (example) Codex is added | 1, listen |

## Connects to

- **needs** a front door: low coupling only holds if others never reach inside.
- **feeds** [the CI ladder](../catching-early/ci-ladder.md): fewer links means a change reaches fewer tests.
- **feeds** [able to change](../change-over-time/able-to-change.md): when the world outside changes, only the part that talks to it changes.[^map]

[^map]: Study notes, knowledge map: Low coupling
[^google-ch18]: Google ch. 18, lines 26–27 (low coupling)
[^google-ch23]: Google ch. 23, section "1b. Which" (the direction of a change)
[^cosmic-python]: Cosmic Python, unit 4, lines 37–39 (the core never imports the outside; ports)
[^notes]: Study notes, lines 99–101
[^notes-as]: Study notes as pasted 2026-11-16
