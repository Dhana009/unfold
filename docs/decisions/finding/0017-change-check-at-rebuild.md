---
status: "accepted"
date: 2026-11-30
decision-makers: the owner
consulted: Claude (coordinator)
informed: builders of Unfold
---

# Check the bank for changes at rebuild, not on every search

## Context and Problem Statement

The search test (T10, `trials/results.md`) took 5.3–8.3 seconds per search at 1 lakh ideas; about 95% of it was the check that reads every file's status to see whether the bank changed since the index was built. The ranking alone took 0.15–0.81 seconds. The automatic search hook has a 5-second limit, so at 1 lakh it would time out.

## Decision Drivers

* Under 1 second per search at 1 lakh (review 1 pass line)
* The bank is fixed (0001), so changes are rare
* A changed bank must still be noticed

## Considered Options

* Cheap check on every search; full check at rebuild
* Full check on every search (as built in T5)
* No check at all

## Decision Outcome

Chosen option: "Cheap check on every search; full check at rebuild", because it meets the speed line and fits a bank that rarely changes.

### Consequences

* Good, because search stays under 1 second at 1 lakh
* Bad, because a hand edit with no log entry waits for the full check (`--full-check`, the writer's rebuild, validate)

### Confirmation

`checks/check_fix1.sh`: under 1 second per search at 1 lakh; adding an idea or a log entry is noticed; `--full-check` notices an edited file.

## Pros and Cons of the Options

### Cheap check on every search; full check at rebuild

* Good, because search reads only the topic folders and the bank log, about 100 file statuses instead of 1 lakh
* Good, because the writer skill rebuilds the index after every change it makes
* Bad, because an idea file edited by hand, without a log entry, is caught only by the full check

### Full check on every search (as built in T5)

* Good, because every edit is noticed at once
* Bad, because 5–8 seconds per search at 1 lakh; the hook times out

### No check at all

* Good, because fastest
* Bad, because a stale index goes unnoticed

## More Information

The owner, 2026-11-30: "yes" to "check for changes once, when the bank is rebuilt, not on every search". Results: `trials/results.md`.

Built 2026-11-30 (from a builder's brief, kept private). Timing at 1 lakh, 35 searches each run: builder 0.32 s mean / 0.64 s max; coordinator runs 0.39 / **1.30**, 0.29 / 0.49, 0.28 / 0.37 s. One search of 105 took 1.3 s while the Mac was busy (load average about 5). The owner accepted it with that noted ("ok", 2026-11-30).
