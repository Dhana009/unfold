#!/usr/bin/env bash
# Proof for task T5 (search builder and search command). Written by the coordinator; the builder must not edit it.
set -u
cd "$(dirname "$0")/.."
fail=0
ok() { echo "PASS  $1"; }
bad() { echo "FAIL  $1"; fail=1; }
S=plugin/skills/unfold-read/scripts
B=samples/bank
for f in $S/build_search.py $S/search.py plugin/settings.json; do [ -f "$f" ] && ok "exists $f" || bad "missing $f"; done
python3 -c "import json;d=json.load(open('plugin/settings.json'));assert int(d['search_top_n'])==10" 2>/dev/null \
  && ok "settings: search_top_n is 10" || bad "plugin/settings.json needs search_top_n: 10"
hits=$(grep -l -i -E 'ollama|embedding|openai|anthropic|sentence_transformers|torch' $S/build_search.py $S/search.py 2>/dev/null | tr '\n' ' ')
[ -z "$hits" ] && ok "no model used at build or search" || bad "a model is referenced in: $hits"

tmp=$(mktemp -d); cp -R $B "$tmp/bank"
python3 $S/build_search.py "$tmp/bank" >/dev/null 2>&1 && [ -f "$tmp/bank/.unfold-search.sqlite" ] \
  && ok "build writes <bank>/.unfold-search.sqlite" || bad "build_search.py did not write <bank>/.unfold-search.sqlite"

top() { python3 $S/search.py "$tmp/bank" "$1" 2>/dev/null | head -"$2"; }
want() { # query, expected path part, within top N
  if top "$1" "$3" | grep -q "$2"; then ok "'$1' finds $2 in top $3"; else bad "'$1' should find $2 in top $3"; fi
}
want "reword the error message a guard prints" hyrums-law 3
want "users rely on output we never promised" hyrums-law 1
want "README steps no longer work" docs-rot 3
want "difference between formatter and linter" automatic-checks 3
want "what's def f(x=[]) and why is it \"dangerous\"?" automatic-checks 3
n=$(python3 $S/search.py "$tmp/bank" "code rules docs change users" 2>/dev/null | grep -c .)
[ "$n" -ge 1 ] && [ "$n" -le 10 ] && ok "a broad query returns 1-10 lines ($n)" || bad "a broad query returned $n lines, expected 1-10"
python3 $S/search.py "$tmp/bank" "zzqx nonexistentword" >/dev/null 2>&1 && ok "a query with no match exits cleanly" || bad "a query with no match crashed"

a=$(python3 $S/search.py "$tmp/bank" "change output users" 2>/dev/null)
python3 $S/build_search.py "$tmp/bank" >/dev/null 2>&1
b=$(python3 $S/search.py "$tmp/bank" "change output users" 2>/dev/null)
[ "$a" = "$b" ] && ok "rebuilding gives the same results" || bad "results differ after a rebuild"

# Changed by the coordinator 2026-11-30 for decision 0017: the cheap check notices added files; --full-check notices edits.
sleep 1; cp "$tmp/bank/writing-it-down/docs-rot.md" "$tmp/bank/writing-it-down/docs-rot-copy.md"
python3 $S/search.py "$tmp/bank" "docs" 2>&1 >/dev/null | grep -q -i -E 'stale|rebuild|out of date|changed' \
  && ok "search warns when an idea was added since the build" || bad "search should warn on stderr when an idea was added since the build"
rm "$tmp/bank/writing-it-down/docs-rot-copy.md"; python3 $S/build_search.py "$tmp/bank" >/dev/null 2>&1
sleep 1; touch "$tmp/bank/writing-it-down/docs-rot.md"
python3 $S/search.py "$tmp/bank" "docs" --full-check 2>&1 >/dev/null | grep -q -i -E 'stale|rebuild|out of date|changed' \
  && ok "search --full-check warns when an idea was edited since the build" || bad "search --full-check should warn when an idea was edited"
rm -rf "$tmp"

python3 -m pytest -q tests >/dev/null 2>&1 && ok "tests pass" || bad "tests"
bash checks/check_t3.sh >/dev/null 2>&1 && ok "T3 proof still passes" || bad "T3 proof broke"
[ $fail -eq 0 ] && echo "ALL PASS" || echo "SOME FAIL"
exit $fail
