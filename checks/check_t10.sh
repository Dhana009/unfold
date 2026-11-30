#!/usr/bin/env bash
# Proof for task T10 (the search test results). Coordinator-written; the builder must not edit it.
set -u
cd "$(dirname "$0")/.."
fail=0
python3 checks/check_t10.py || fail=1
bash checks/check_t5.sh >/dev/null 2>&1 && echo "PASS  T5 proof still passes (search unchanged)" || { echo "FAIL  T5 proof broke"; fail=1; }
git diff --quiet -- trials/testset.json 2>/dev/null; python3 -c "import json;assert len(json.load(open('trials/testset.json')))==35" && echo "PASS  testset.json still has 35 questions" || { echo "FAIL  testset.json changed"; fail=1; }
[ $fail -eq 0 ] && echo "ALL PASS" || echo "SOME FAIL"
exit $fail
