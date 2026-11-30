# Coverage check: Hyrum's Law

**What:** every point of the original note, and where it is in the new note. Method: atomic facts, after FActScore
(Min et al., EMNLP 2023). **Checked by:** a separate agent that did not write the note, given only the two texts,
2026-11-30.

## Intent
The original is a study card for Hyrum's Law. It covers the shop bag example, the rule "people rely on whatever they can see, so show only what they need", how the rule applies to the one-job guard's block message, a worksheet and two links to other ideas. Kept: every fact is still in the new note. Two items were reworded or re-cited, and the new note adds a lot of material from the book and its own reasoning around them.

## Facts
| # | Fact from the original | Where now (note, section, a few quoted words) | Status |
|---|---|---|---|
| 1 | Level 3 | — | header |
| 2 | Up: System 1 | — | header |
| 3 | Status: Active | — | header |
| 4 | Owner | — | header |
| 5 | Last checked 2026-11-17 | — | header |
| 6 | Everyday example: a shop gives a free carry bag with every purchase | hyrums-law, opening, "a shop gives a free carry bag" | kept |
| 7 | The bag was never promised | hyrums-law, opening, "It was never promised" | kept |
| 8 | Customers stop bringing bags | hyrums-law, opening, "Customers stop bringing bags" | kept |
| 9 | When the shop stops, people are angry, though nothing promised was broken | hyrums-law, opening, "people are angry, though nothing promised was broken" | kept |
| 10 | With enough users, people rely on everything the code does, not only what was promised | hyrums-law, Problem, "they rely on everything it does that they can see" | kept |
| 11 | So any behaviour users can see becomes hard to change later | hyrums-law, Problem, "becomes hard to change later" | kept |
| 12 | Show only what users need; keep the rest hidden | hyrums-law, Solution, "Show users only what they need and keep everything else hidden" | kept |
| 13 | The author's note: "Whatever codes does people will rely on it, so only show what they want" | hyrums-law, Problem, "The author's own note: 'Whatever codes does…'" | kept |
| 14 | The guard's block message, in the author's words: "split the work based on the one job per file not by line counts" | hyrums-law, In practice, "in the author's words: 'split the work…'" | kept |
| 15 | If an agent or another add-on learns to look for those words, rewording them breaks it | hyrums-law, In practice, "rewording them breaks it" | kept |
| 16 | The rule was the author's pick | hyrums-law, In practice, "which the author picked from two that the teaching agent wrote" | kept |
| 17 | The rule: "The guard shows a short message. Once it's out, we keep its wording fixed, because people will rely on it." | hyrums-law, In practice, same quote | kept |
| 18 | The source is build note 3 | hyrums-law, footnote guard-n3, "Note 3: Hyrum's Law, the block message" | kept |
| 19 | Decided: the wording stays | hyrums-law, In practice, "Decided 2026-11-17: the wording stays" | kept |
| 20 | "Not by line counts" is about how to split: by job | hyrums-law, In practice, "about how to split a file: by job" | kept |
| 21 | The 2,000 is only the maximum a file may reach | hyrums-law, In practice, "The 2,000 is only the size limit, not a way to split"; the exact original words are in cases/one-job-guard, What was done step 5, "only the maximum a file may reach" | changed (reworded in this note; original wording in the linked case note) |
| 22 | The decision date is 2026-11-17 | hyrums-law, In practice, "Decided 2026-11-17" | kept |
| 23 | Quote: "See, we told not by lines counts… that's max aimum we can allow" | hyrums-law, In practice, same quote | kept |
| 24 | The worksheet has three columns: what it shows / will someone rely on it / so we keep fixed | hyrums-law, Solution, worksheet table | kept |
| 25 | The worksheet's example row: block message / yes, agents read it / its wording | hyrums-law, worksheet, "(example) the one-job guard's block message" | kept |
| 26 | Connects to: Hyrum's Law is why we keep the front door small | hyrums-law, Related, "Hyrum's Law is why the front door is kept small" | kept |
| 27 | Connects to: Hyrum's Law limits "able to change" | hyrums-law, Related, "Able to change is what Hyrum's Law limits" | kept |
| 28 | Source: Google book ch. 1, Hyrum's Law section | hyrums-law, sources swe-ch1 | kept |
| 29 | Source: Google book ch. 1, TL;DR item 4 | hyrums-law, cited only as the chapter's Hyrum's Law section (swe-ch1); TL;DR 4 is not named | changed (the specific TL;DR item is no longer cited) |
| 30 | Source: Google book ch. 1, hash ordering example | hyrums-law, sources swe-ch1-hash, "Example: Hash Ordering" | kept |
| 31 | Source: the author's own notes | hyrums-law, sources study-notes, "Notes written from memory" | kept |
| 32 | Private source paths and line numbers | — | header |

## Meaning changes to look at
- **"Keep it fixed" got softer.** The original says: once the message is out, its wording stays fixed. The new Solution adds step 4, "When a change is worth making anyway, count what it will break", and step 5, about short-lived code. Both come from the book, but they turn the original's flat rule into a trade-off.
- **The 2,000 wording.** The original says the 2,000 is "the maximum a file may reach", so a file of 2,000 lines seems allowed. The new note says the guard blocks "at 2,000 lines or more" and calls the 2,000 "the size limit". This matches the build notes, but the author's quote ("max aimum we can allow") still reads the other way. The gap was already in the sources and is now easier to see side by side.
- **A lot of new material.** The new note adds the book's quote, the comparison with entropy, the hash-set example and the random-shuffle option. It also adds its own steps, such as "write the decision down" and the output-format example. These are marked "our own reasoning" or cited to the book, so none of them is passed off as the author's.
- **Two links lead nowhere yet.** The links to the front door and "able to change" now point to notes marked "Not yet in this bank". Each is replaced by a short summary from the author's study cards.

## Counts
Facts: 32 · kept: 24 · changed: 2 · missing: 0 · header: 6
