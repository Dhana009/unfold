#!/usr/bin/env bash
# Proof for task T7 (the map lists topics only, with a line limit). Coordinator-written; the builder must not edit it.
set -u
cd "$(dirname "$0")/.."
fail=0
ok() { echo "PASS  $1"; }
bad() { echo "FAIL  $1"; fail=1; }
V=plugin/skills/unfold-write/scripts/validate.py
BI=plugin/skills/unfold-write/scripts/build_index.py
B=samples/bank
python3 -c "import json;d=json.load(open('plugin/settings.json'));assert int(d['map_max_lines'])==100" 2>/dev/null \
  && ok "settings: map_max_lines is 100" || bad "plugin/settings.json needs map_max_lines: 100"
python3 $V $B --strict >/dev/null 2>&1 && ok "sample bank passes validate --strict" || bad "sample bank fails validate --strict"

# A bank with 120 topics: the root map passes the limit and must warn U203.
tmp=$(mktemp -d); cp -R $B "$tmp/big"
python3 - "$tmp/big" <<'PY'
import pathlib, sys
root = pathlib.Path(sys.argv[1])
src = (root / "writing-it-down" / "docs-rot.md").read_text(encoding="utf-8")
lines = []
for i in range(120):
    d = root / f"topic-{i:03d}"
    d.mkdir()
    (d / "idea.md").write_text(src.replace("title: Docs rot", f"title: Idea {i}"), encoding="utf-8")
    lines.append(f"topic-{i:03d}: Topic number {i}.")
with open(root / "topics.yaml", "a", encoding="utf-8") as f:
    f.write("\n" + "\n".join(lines) + "\n")
PY
python3 $BI "$tmp/big" >/dev/null 2>&1
python3 $V "$tmp/big" 2>&1 | grep -q "U203" && ok "warns U203 when the root map passes map_max_lines" || bad "no U203 warning for a 120-topic root map"

# An idea file at the bank root (not in a topic folder) must warn U204.
cp -R $B "$tmp/flat"; cp $B/writing-it-down/docs-rot.md "$tmp/flat/stray-idea.md"
python3 $BI "$tmp/flat" >/dev/null 2>&1
python3 $V "$tmp/flat" 2>&1 | grep -q "U204" && ok "warns U204 for an idea at the bank root" || bad "no U204 warning for an idea at the bank root"
python3 $V "$B" 2>&1 | grep -q -E "U203|U204" && bad "the sample bank should not warn U203/U204" || ok "no U203/U204 on the sample bank"
rm -rf "$tmp"

grep -q -i "topics only" plugin/skills/unfold-write/SKILL.md && ok "writer skill says the map lists topics only" || bad "writer SKILL.md must say the root map lists topics only"
python3 -m pytest -q tests >/dev/null 2>&1 && ok "tests pass" || bad "tests"
bash checks/check_t6.sh >/dev/null 2>&1 && ok "T6 proof still passes" || bad "T6 proof broke"
[ $fail -eq 0 ] && echo "ALL PASS" || echo "SOME FAIL"
exit $fail
