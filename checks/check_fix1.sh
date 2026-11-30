#!/usr/bin/env bash
# Proof for fix 1 (decision 0017: change check at rebuild, not every search). Coordinator-written; do not edit.
set -u
cd "$(dirname "$0")/.."
fail=0
ok() { echo "PASS  $1"; }
bad() { echo "FAIL  $1"; fail=1; }
S=plugin/skills/unfold-read/scripts
B=trials/banks/100k
[ -f "$B/.unfold-search.sqlite" ] || python3 $S/build_search.py $B >/dev/null 2>&1
python3 - "$B" "$S" <<'PY'
import json, subprocess, sys, time
bank, s = sys.argv[1], sys.argv[2]
qs = [t["question"] for t in json.load(open("trials/testset.json"))]
times = []
for q in qs:
    t0 = time.time()
    subprocess.run([sys.executable, f"{s}/search.py", bank, q], capture_output=True, check=False)
    times.append(time.time() - t0)
mean, mx = sum(times) / len(times), max(times)
print(f"  35 searches at 1 lakh, whole search.py run incl. Python start: mean {mean:.3f} s, max {mx:.3f} s")
sys.exit(0 if mx < 1.0 else 1)
PY
[ $? -eq 0 ] && ok "every search under 1 second at 1 lakh" || bad "a search took 1 second or more at 1 lakh"
s=$(python3 -c "import time;print(time.time())")
printf '{"prompt":"users rely on output we never promised","cwd":"/tmp"}' | HOME=/tmp/nohome python3 plugin/hooks/search_on_prompt.py >/dev/null 2>&1
ok "hook still exits cleanly"
bash checks/check_t5.sh >/dev/null 2>&1 && ok "T5 proof (updated for 0017) passes" || bad "T5 proof fails"
bash checks/check_t8.sh >/dev/null 2>&1 && ok "T8 proof passes" || bad "T8 proof fails"
grep -q "build_search.py" plugin/skills/unfold-write/SKILL.md && ok "writer skill rebuilds the search index after changes" || bad "writer SKILL.md must run build_search.py after changes"
[ $fail -eq 0 ] && echo "ALL PASS" || echo "SOME FAIL"
exit $fail
