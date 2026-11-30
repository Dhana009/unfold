#!/usr/bin/env bash
# Proof for task T4 (round-trip check of each idea's questions). Written by the coordinator; the builder must not edit it.
set -u
cd "$(dirname "$0")/.."
fail=0
ok() { echo "PASS  $1"; }
bad() { echo "FAIL  $1"; fail=1; }
RT=plugin/skills/unfold-write/scripts/roundtrip.py
B=samples/bank
[ -f $RT ] && ok "exists $RT" || bad "missing $RT"
python3 -c "import json;d=json.load(open('plugin/settings.json'));assert int(d['roundtrip_top_k'])==10" 2>/dev/null \
  && ok "settings: roundtrip_top_k is 10" || bad "plugin/settings.json needs roundtrip_top_k: 10"

tmp=$(mktemp -d); cp -R $B "$tmp/bank"
out=$(python3 $RT "$tmp/bank" 2>&1); rc=$?
[ $rc -eq 0 ] && ok "the sample bank passes the round trip (report mode)" || bad "sample bank round trip: exit $rc: $out"

# Plant two bad questions in Hyrum's Law: one about another idea, one with no matching word.
python3 - "$tmp/bank/change-over-time/hyrums-law.md" <<'PY'
import sys
p = sys.argv[1]
t = open(p, encoding="utf-8").read()
t = t.replace("x-unfold-questions:\n", "x-unfold-questions:\n  - How do we keep a README from going stale and out of date?\n  - zzqx qqvv wwkk?\n", 1)
open(p, "w", encoding="utf-8").write(t)
PY
before=$(cat "$tmp/bank/change-over-time/hyrums-law.md")
rep=$(python3 $RT "$tmp/bank" --top-k 1 2>&1); rc=$?
[ $rc -ne 0 ] && ok "report mode exits non-zero when a question fails" || bad "report mode should exit non-zero on failures"
echo "$rep" | grep -q "README from going stale" && ok "flags the question that finds another idea" || bad "did not flag the off-topic question"
echo "$rep" | grep -q "zzqx" && ok "flags the question that finds nothing" || bad "did not flag the no-match question"
[ "$before" = "$(cat "$tmp/bank/change-over-time/hyrums-law.md")" ] && ok "report mode changes no file" || bad "report mode changed a file"

python3 $RT "$tmp/bank" --top-k 1 --drop >/dev/null 2>&1
after=$(cat "$tmp/bank/change-over-time/hyrums-law.md")
echo "$after" | grep -q -E "README from going stale|zzqx" && bad "--drop left a failing question" || ok "--drop removes the failing questions"
d=$(diff <(cat $B/change-over-time/hyrums-law.md) <(echo "$after") | grep -c '^[<>]')
[ "$d" -eq 0 ] && ok "--drop leaves the rest of the file exactly as it was" || bad "--drop changed $d other lines"
python3 $RT "$tmp/bank" --top-k 1 >/dev/null 2>&1 && ok "after --drop the bank passes" || bad "after --drop the bank still fails"
rm -rf "$tmp"

grep -q "roundtrip.py" plugin/skills/unfold-write/SKILL.md && ! grep -q -i "not built yet" plugin/skills/unfold-write/SKILL.md \
  && ok "writer skill runs the round trip" || bad "writer SKILL.md must run roundtrip.py and drop 'not built yet'"
python3 -m pytest -q tests >/dev/null 2>&1 && ok "tests pass" || bad "tests"
bash checks/check_t5.sh >/dev/null 2>&1 && ok "T5 proof still passes" || bad "T5 proof broke"
[ $fail -eq 0 ] && echo "ALL PASS" || echo "SOME FAIL"
exit $fail
