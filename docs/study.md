# Study of the official OKF skills

**Status: Agreed** · Owner: the owner · Last checked: 2026-11-30

**For:** whoever builds Unfold in phase 4
**What:** each part of the official OKF skills, and whether Unfold keeps, cuts or changes it
**Why:** the owner, 2026-11-30: "Let's copy and remove all the things, and whatever we need, and let's build our own
version." Agreed with the owner part by part on 2026-11-30.

Source: `upstream/open-knowledge-format/`, commit 527e81a. Both scripts ran on the example bundle
`bundles/acme_retail`: `validate.py` reported "17 files checked: 0 errors, 0 warnings, 0 info"; `scan.py` listed
all 9 concepts with their descriptions.

## The parts

| Part | Upstream file | Size | Verdict |
|---|---|---|---|
| Writer skill | `skills/okf-generate/SKILL.md` | 128 lines | Keep most; cut the database parts; add "when to use" |
| Reader skill | `skills/okf-consume/SKILL.md` | 122 lines | Keep most; cut the database parts; change when it is used |
| Checker | `skills/okf-generate/scripts/validate.py` | 605 lines | Keep; cut the database checks; add 3 checks |
| Lister | `skills/okf-consume/scripts/scan.py` | 346 lines | Keep; may become the search for a large bank |
| Field rules | `skills/okf-generate/references/frontmatter.md` | 101 lines | Keep; cut the computation and usage sections |
| Templates | `skills/okf-generate/references/templates.md` | 175 lines | Keep idea, procedure, deprecated, root index, directory index, log; cut asset and computation |
| Trust rules | `skills/okf-consume/references/trust.md` | 98 lines | Keep; cut the attestation gate and the usage signals |
| Migration | `skills/okf-generate/references/migration.md` | 21 lines | Cut: we have no older bundles |
| Computations | `skills/okf-generate/references/attested-computations.md` | 12 lines | Cut: database only |
| Plugin files | `.claude-plugin/marketplace.json`, `skills/.claude-plugin/plugin.json` | 48 lines | Keep; rename `okf` to `unfold`; keep the licence and credit |
| Codex plugin | `skills/.codex-plugin/plugin.json` | 35 lines | Cut for now: the owner works in Claude Code |
| Spec | `SPEC.md` | ~760 lines | Keep a copy as the reference the skills cite |

## Writer skill (`okf-generate`)

**Rules**

| # | Rule | Verdict |
|---|---|---|
| 1 | Write only what a source supports | Keep |
| 2 | List the sources; cite each claim with a footnote | Keep |
| 3 | Record honestly which agent wrote it | Keep |
| 4 | Never record a verification that did not happen | Keep: only the owner verifies |
| 5 | Copy approved database queries exactly | Cut |
| 6 | When updating, keep what others wrote | Keep: protects the owner's words |

**Steps**

| # | Step | Verdict |
|---|---|---|
| 1 | Set the scope and sources | Keep |
| 2 | Plan the tree; show it when over 10 files | Change: folders by topic, not by data kind; keep "show first" |
| 3 | Write each concept | Change: the description also says when to use the file; drop `resource` for assets |
| 4 | Link concepts | Keep |
| 5 | Record provenance, trust, lifecycle | Keep, simplified |
| 6 | Write an attested computation | Cut |
| 7 | Write `index.md` and `log.md` | Keep: the folder maps |
| 8 | Validate | Keep |
| 9 | Report | Keep |
| — | Update an existing bundle | Keep (rare: the bank is fixed) |
| — | Migrate an older bundle | Cut |

## Reader skill (`okf-consume`)

**Rules**

| # | Rule | Verdict |
|---|---|---|
| 1 | Answer from the bundle; say what it does not cover | Keep |
| 2 | Report trust, status, staleness | Keep, shorter |
| 3 | Never write your own computation | Cut |
| 4 | Do not reject odd content | Keep |
| 5 | Do not change the bundle | Keep |

**Steps**

| # | Step | Verdict |
|---|---|---|
| 1 | Find the bundle root and its scope | Keep |
| 2 | Find the relevant concepts without reading everything (`scan.py` or the index files); look for conflicts | Keep: this is progressive disclosure |
| 3 | Read each needed concept; follow links | Keep |
| 4 | Judge trust and freshness | Keep checked and draft; freshness matters less for a fixed bank |
| 5 | Resolve conflicts | Keep |
| 6 | Get a value from an attested computation | Cut |
| 7 | Answer first, then files used, citations, gaps | Keep |
| — | Older bundles, other systems | Cut |

**Change: when it is used.** Upstream starts only when someone asks about the bundle. Vercel found agents skip such
skills in 56% of cases ([research](research.md), source 1). Unfold adds the always-visible map and one instruction:
before acting on a topic on the map, open its file. One user's test: a rule was followed 72% of the time from its
map line, 95% from the full file ([research](research.md), warnings).

## Checker (`validate.py`)

- **Keep:** the checks on frontmatter, links, sources, verification, index and log shape.
- **Cut:** the computation checks (W111–W114, W126, I205) and the usage-count check (W109).
- **Add:** every concept is listed in its folder's `index.md`; every description says when to use the file; every
  concept names its source note.

## Lister (`scan.py`)

- **Keep** as it is. It prints one line per concept (ID, type, trust, description) without opening the bodies, and
  filters with `--grep`, `--tag`, `--unverified`.
- **Why it matters:** at thousands of ideas the always-visible map cannot list every idea. `scan.py --grep <word>`
  may be how the agent finds ideas beyond the map. To decide in phase 3 and test in phase 5 ([plan](plan.md)).
