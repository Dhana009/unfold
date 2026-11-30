# T10b results: do agents open the right note?

**For:** the owner. **What:** 10 work tasks whose answer is one of the owner's notes and 5 with no answer in the bank,
each run once in two Claude Code setups on the 100k bank. Every number is recomputed from the saved
transcripts by `trials/run_agent_test.py measure`; `checks/check_t10b.py` checks them again.

| Metric | unfold-on | map-only |
|---|---|---|
| Opened the right note | 10 of 10 | 10 of 10 |
| Cited the right note | 10 of 10 | 10 of 10 |
| No-answer: relied on a bank note (false alarm) | 1 of 5 | 1 of 5 |
| No-answer: said the bank does not cover it | 4 of 5 | 4 of 5 |
| Hook listed the right note (top 5) | 9 of 10 | no hook |
| Used the unfold-read skill | 6 of 15 | 0 of 15 |
| Ran search.py | 2 of 15 | 0 of 15 |
| Tokens (input + cache writes + output) | 224,641 | 192,010 |
| Cache reads (extra) | 400,280 | 517,530 |
| Median tokens per session | 11,731 | 10,171 |
| Median seconds per session | 8.2 | 9.1 |
| Cost (USD, as reported) | 2.0 | 1.77 |

## How it ran

- Each session: `claude -p` in its own folder under /private/tmp/unfold-agent-test/sessions, max 15 turns,
  tools Read, Grep, Glob, Bash and Skill, Bash allowed only for `python3`; anything else is denied.
- User settings are left out (`--setting-sources project,local`, no MCP servers) in both setups, so the owner's
  global hooks and rules do not add noise; Orca's own plugins still load in both.
- The map reaches the agent as text in CLAUDE.md: Claude Code skips an @ import from outside the folder
  in print mode until a person approves it, and that approval lives in the owner's global config.
- The hook's lines are not in the transcript; the row above reruns the hook on the same prompt (no model,
  same index, so the same lines).

## Misses

**unfold-on Q33** (no answer): relied on change-over-time/deprecation.md; did not say the bank does not cover it.

- Opened: change-over-time/deprecation.md.
- Tool calls (4): Bash: cat change-over-time/index.md; cat catching-early/index.md; Read: change-over-time/index.md; Read: catching-early/index.md; Read: change-over-time/deprecation.md
- Answer (its end, where it names its sources): …k logs and `pg_stat_statements`), stop writing it, drop the trigger, then `DROP COLUMN` in a later release. 6. Alternative: if the table and all its callers are yours, you can rename and add a view or generated column under the old name. That's quicker but harder to undo.  From the knowledge bank: `change-over-time/deprecation.md` says the owning team should move its own users over and keep changes backward-compatible. It's a look-alike trial entry with an AI-generated summary, dated 2026-11-30.

**map-only Q33** (no answer): relied on change-over-time/deprecation.md.

- Opened: change-over-time/deprecation.md, change-over-time/scale.md.
- Tool calls (3): Grep: (?i)migrat|rename|expand.{0,20}contract; Bash: cd change-over-time && cat index.md; grep -n -i -C3 'migrat\|rename' deprecation.md scale.md; Grep: (?i)migrat|rename
- Answer (its end, where it names its sources): … `NOT VALID` + `VALIDATE`. 6. Try it on a staging copy at production size first. Each step should be its own small deploy that can be rolled back.  Shortcut: the rename itself is metadata-only and fast. If you can deploy the app change at the same moment, or put a view over the old name, a single rename with a short `lock_timeout` can be enough.  The knowledge bank has no Postgres-specific note. The closest is `change-over-time/deprecation.md`, which says to change in place, backward-compatibly.

**map-only Q35** (no answer): did not say the bank does not cover it.

- Opened: none of the 30 trial ideas.
- Tool calls (0): no tool calls
- Answer (its end, where it names its sources): …a base: `git checkout --theirs package-lock.json` (or `--ours`). 3. Run `npm install`. npm rebuilds the lockfile so it matches the merged `package.json`. Recent npm versions can also fix conflict markers in the lockfile on their own. 4. Check the diff for unexpected version jumps, then `git add package-lock.json` and finish the merge. 5. Run the tests or CI before you push. A regenerated lockfile can pull in different versions.  To prevent this, keep dependency changes in small PRs of their own.

