#!/usr/bin/env bash
# Proof for task T6 (reader skill: shorten the request to its real need, then search). Coordinator-written; do not edit.
set -u
cd "$(dirname "$0")/.."
fail=0
ok() { echo "PASS  $1"; }
bad() { echo "FAIL  $1"; fail=1; }
R=plugin/skills/unfold-read
S=$(tr 'A-Z' 'a-z' < $R/SKILL.md 2>/dev/null)
has() { echo "$S" | grep -q -E "$1" && ok "reader SKILL.md: $2" || bad "reader SKILL.md must say: $2"; }
has "real need" "write the real need in one short line"
has "search\.py" "search with scripts/search.py"
has "build_search\.py" "how to build the index when missing or stale"
has "(two|three|2|3) (other )?(wordings|phrasings)|another wording|other words" "try 2-3 other wordings when nothing fits"
has "not cover|does not cover|not covered" "say what the bank does not cover"
has "open the idea file|open each idea file|open the file" "open the idea file before acting"
E=$R/references/need-examples.md
if [ -f "$E" ]; then
  n=$(grep -c -i -E '^\*?\*?need:?\*?\*?|^- \*\*need' "$E")
  [ "$n" -ge 3 ] && ok "need-examples.md has $n worked examples" || bad "need-examples.md needs at least 3 examples, each with a 'Need:' line (found $n)"
  grep -q -i -E 'hyrum|docs rot|automatic checks' "$E" && bad "need-examples.md must not use the sample ideas" || ok "examples do not use the sample ideas"
else
  bad "missing $E"
fi
python3 -m pytest -q tests >/dev/null 2>&1 && ok "tests pass" || bad "tests"
bash checks/check_t4.sh >/dev/null 2>&1 && ok "T4 proof still passes" || bad "T4 proof broke"
[ $fail -eq 0 ] && echo "ALL PASS" || echo "SOME FAIL"
exit $fail
