#!/usr/bin/env bash
# Proof for task T8 (code starts the search with every message). Coordinator-written; the builder must not edit it.
set -u
cd "$(dirname "$0")/.."
fail=0
ok() { echo "PASS  $1"; }
bad() { echo "FAIL  $1"; fail=1; }
H=plugin/hooks/hooks.json
HS=plugin/hooks/search_on_prompt.py
[ -f $H ] && python3 -c "import json,sys;d=json.load(open('$H'));e=d['hooks']['UserPromptSubmit'];assert 'search_on_prompt.py' in json.dumps(e)" 2>/dev/null \
  && ok "hooks.json registers UserPromptSubmit -> search_on_prompt.py" || bad "plugin/hooks/hooks.json must register UserPromptSubmit running search_on_prompt.py"
[ -f $HS ] && ok "exists $HS" || bad "missing $HS"
python3 -c "import json;d=json.load(open('plugin/.claude-plugin/plugin.json'));assert int(d['userConfig']['ideasPerMessage']['default'])==5" 2>/dev/null \
  && ok "userConfig: ideasPerMessage defaults to 5 (decision 0026)" || bad "plugin/.claude-plugin/plugin.json needs userConfig.ideasPerMessage default 5"

tmp=$(mktemp -d)
cp -R samples/bank "$tmp/bank"
python3 plugin/skills/unfold-read/scripts/build_search.py "$tmp/bank" >/dev/null 2>&1
mkdir -p "$tmp/proj/.claude" "$tmp/home/.claude"
printf '{"banks": ["%s"]}\n' "$tmp/bank" > "$tmp/proj/.claude/unfold.json"
run() { HOME="$tmp/home" python3 $HS; }

out=$(printf '{"prompt":"can I reword the error message our guard prints?","cwd":"%s","hook_event_name":"UserPromptSubmit"}' "$tmp/proj" | run 2>/dev/null); rc=$?
[ $rc -eq 0 ] && ok "exit 0 on a normal prompt" || bad "exit $rc on a normal prompt"
echo "$out" | python3 -c "import json,sys;d=json.load(sys.stdin);h=d['hookSpecificOutput'];assert h['hookEventName']=='UserPromptSubmit';assert 'hyrums-law' in h['additionalContext']" 2>/dev/null \
  && ok "adds context naming hyrums-law (project scope)" || bad "output must be JSON hookSpecificOutput.additionalContext naming hyrums-law"
n=$(echo "$out" | python3 -c "import json,sys;print(json.load(sys.stdin)['hookSpecificOutput']['additionalContext'].count('.md |'))" 2>/dev/null || echo 99)
[ "$n" -ge 1 ] && [ "$n" -le 5 ] && ok "at most 5 idea lines ($n)" || bad "expected 1-5 idea lines, got $n"

printf '{"banks": ["%s"]}\n' "$tmp/bank" > "$tmp/home/.claude/unfold.json"; mkdir -p "$tmp/other"
out2=$(printf '{"prompt":"README steps no longer work","cwd":"%s"}' "$tmp/other" | run 2>/dev/null)
echo "$out2" | grep -q "docs-rot" && ok "system scope (~/.claude/unfold.json) works" || bad "system scope did not find docs-rot"
rm "$tmp/home/.claude/unfold.json"

out3=$(printf '{"prompt":"hello","cwd":"%s"}' "$tmp/other" | run 2>/dev/null); rc=$?
[ $rc -eq 0 ] && [ -z "$out3" ] && ok "no bank configured: silent, exit 0" || bad "no bank configured must print nothing and exit 0 (rc=$rc)"
printf 'not json' | run >/dev/null 2>&1 && ok "bad input: exit 0, never blocks the prompt" || bad "bad input must still exit 0"
rm -f "$tmp/bank/.unfold-search.sqlite"
printf '{"prompt":"reword the guard message","cwd":"%s"}' "$tmp/proj" | run >/dev/null 2>&1 && ok "missing index: exit 0" || bad "missing index must still exit 0"

python3 plugin/skills/unfold-read/scripts/build_search.py "$tmp/bank" >/dev/null 2>&1
s=$(python3 -c "import time;print(time.time())")
printf '{"prompt":"users rely on output we never promised","cwd":"%s"}' "$tmp/proj" | run >/dev/null 2>&1
e=$(python3 -c "import time;print(time.time())")
python3 -c "import sys;sys.exit(0 if $e-$s < 1.0 else 1)" && ok "runs in under 1 second" || bad "took $(python3 -c "print(round($e-$s,2))")s, must be under 1"
grep -l -i -E 'ollama|embedding|openai|anthropic|torch' $HS >/dev/null 2>&1 && bad "the hook references a model" || ok "no model in the hook"
rm -rf "$tmp"

python3 -m pytest -q tests >/dev/null 2>&1 && ok "tests pass" || bad "tests"
bash checks/check_t7.sh >/dev/null 2>&1 && ok "T7 proof still passes" || bad "T7 proof broke"
[ $fail -eq 0 ] && echo "ALL PASS" || echo "SOME FAIL"
exit $fail
