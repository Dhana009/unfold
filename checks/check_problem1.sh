#!/usr/bin/env bash
# Proof that problem 1 (store and build the knowledge) is built.
# Written by the coordinator before the build; the builder must not edit this file or checks/check_ideas.py.
set -u
cd "$(dirname "$0")/.."
fail=0
ok() { echo "PASS  $1"; }
bad() { echo "FAIL  $1"; fail=1; }
P=plugin
W=$P/skills/unfold-write
R=$P/skills/unfold-read
B=samples/bank

[ -f .claude-plugin/marketplace.json ] && grep -q '"unfold"' .claude-plugin/marketplace.json \
  && ok "marketplace.json names unfold" || bad "marketplace.json naming unfold"
[ -f $P/.claude-plugin/plugin.json ] && grep -q '"name": *"unfold"' $P/.claude-plugin/plugin.json \
  && ok "plugin.json named unfold" || bad "plugin.json named unfold"
for f in $W/SKILL.md $R/SKILL.md $W/scripts/validate.py $R/scripts/scan.py $W/scripts/build_index.py LICENSE.md; do
  [ -f "$f" ] && ok "exists $f" || bad "missing $f"
done

hits=$(grep -rIl -i -E 'attested computation|attester|executor' $P 2>/dev/null | tr '\n' ' ')
[ -z "$hits" ] && ok "database parts cut" || bad "database parts still in: $hits"
for f in migration.md attested-computations.md; do
  [ -e "$W/references/$f" ] && bad "$f should be cut" || ok "$f cut"
done

grep -q 'McVeety' README.md && grep -q 'Hormati' README.md && ok "README credits the OKF authors" \
  || bad "README credits McVeety and Hormati"
lost=$(grep -L 'Licensed under the Apache License' $W/scripts/validate.py $R/scripts/scan.py 2>/dev/null | tr '\n' ' ')
[ -z "$lost" ] && ok "copied scripts keep their licence header" || bad "licence header lost in: $lost"

n=$(grep -rl --include='*.md' '^type:' $B 2>/dev/null | wc -l | tr -d ' ')
[ "$n" -ge 3 ] && ok "$n idea files in $B" || bad "need at least 3 idea files in $B, found $n"
python3 checks/check_ideas.py $B && ok "idea file rules (check_ideas.py)" || bad "idea file rules (check_ideas.py)"
python3 $W/scripts/validate.py $B --strict >/dev/null 2>&1 && ok "validate.py --strict passes" \
  || bad "validate.py --strict on $B"

tmp=$(mktemp -d)
cp -R $B "$tmp/bank" 2>/dev/null
if python3 $W/scripts/build_index.py "$tmp/bank" >/dev/null 2>&1 && diff -r $B "$tmp/bank" >/dev/null; then
  ok "index.md files match build_index.py output"
else
  bad "index.md files differ from build_index.py output (or the builder failed)"
fi
rm -rf "$tmp"

python3 -m pytest -q tests >/dev/null 2>&1 && ok "tests pass" || bad "tests (python3 -m pytest -q tests)"

[ $fail -eq 0 ] && echo "ALL PASS" || echo "SOME FAIL"
exit $fail
