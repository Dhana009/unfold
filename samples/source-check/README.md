# source-check

**For:** anyone checking that a converted note says only what its sources say
**What:** one source check per converted note, by a separate agent. The coverage check ([../coverage/](../coverage/README.md))
proves nothing of the original was lost; this one proves nothing was made up.

Latest run: 2026-11-30, after the first fix pass. Two "excerpt not in original" verdicts were false alarms: the checkers
searched only the study folder, and the coordinator found both quotes word for word in the author's build notes.

| File | Note | Items | Supported | Partly | No mark | False alarms |
|---|---|---|---|---|---|---|
| [boiled-frog.md](boiled-frog.md) | Boiled frog | 48 | 41 | 6 | 0 | 1 |
| [hyrums-law.md](hyrums-law.md) | Hyrum's Law | 39 | 32 | 5 | 1 | 1 |
| [docs-rot.md](docs-rot.md) | Docs rot | 41 | 36 | 4 | 1 | 0 |
| [automatic-checks.md](automatic-checks.md) | Automatic checks | 41 | 38 | 3 | 0 | 0 |

**Re-check, 2026-11-30, after fix pass 2:** 183 of 187 items supported, 0 made up. Docs rot 35 of 35; Hyrum's Law 47 of
49; Automatic checks 43 of 44; Boiled frog 58 of 59. The 4 small items (two unlabelled reasoning lines, a heading
stricter than the book, one quote missing its mark) were fixed by the coordinator the same day.
