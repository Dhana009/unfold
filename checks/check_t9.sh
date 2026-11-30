#!/usr/bin/env bash
# Proof for task T9 (test banks and blind test set). Coordinator-written; the builder must not edit it.
set -u
cd "$(dirname "$0")/.."
fail=0
python3 checks/check_t9.py || fail=1
bash checks/check_t8.sh >/dev/null 2>&1 && echo "PASS  T8 proof still passes" || { echo "FAIL  T8 proof broke"; fail=1; }
git check-ignore -q trials/banks 2>/dev/null && git check-ignore -q trials/data 2>/dev/null && echo "PASS  trials/banks and trials/data are git-ignored" || { echo "FAIL  trials/banks and trials/data must be git-ignored"; fail=1; }
[ $fail -eq 0 ] && echo "ALL PASS" || echo "SOME FAIL"
exit $fail
