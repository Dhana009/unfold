# Decisions

**Status: Active** · Owner: the owner · Last checked: 2026-11-30

**For:** the owner and anyone who asks "why is Unfold built this way?"
**What:** every decision, one file each, in the official MADR 4.0.0 template (Markdown Architectural Decision Records):
context and problem, decision drivers, considered options, outcome and why, consequences, confirmation, pros and
cons of each option, and more information
**Why:** the owner, 2026-11-30: "we are not building randomly, we are building for a necessity… so that we know from where we
got what we discussed, what we understood, what we researched, and finally why we took this approach."

Evidence: [research.md](../research.md); search IDs (S…) are rows in
[searches.md](../searches.md).

## Where it started

The owner had study notes in a private study folder (64 study-topic files, 50 knowledge-map files) and asked how to turn them into a
knowledge bank: short single-idea notes, each linked to its source, that people and agents can find.

| Folder | Decisions |
|---|---|
| [the-problem/](the-problem/README.md) | 0001–0002 |
| [store-and-build/](store-and-build/README.md) | 0003–0007, 0019–0021, 0023–0031 |
| [finding/](finding/README.md) | 0008–0018, 0022 |

## Template: the official MADR template, by default

The owner, 2026-11-30: "all the decisions has to written in this format… by default"; "official template use that one only".
Every new decision copies [adr-template.md](adr-template.md), the official MADR 4.0.0 template
(github.com/adr/madr, `template/adr-template.md`), as it is: one numbered file per decision, `NNNN-title-with-dashes.md`,
in the topic folder it belongs to.

## Still open

| Question | Why open |
|---|---|
| What "checked by the owner" means at lakhs of ideas | The owner cannot read every file (review 1) |
| `index.md` as each bank folder's README | Waiting for the owner |
| The test's filler questions: free public set or paid | Waiting for the owner |
