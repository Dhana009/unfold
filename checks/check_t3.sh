#!/usr/bin/env bash
# Proof for task T3 (writer skill: questions step). Written by the coordinator; the builder must not edit it.
set -u
cd "$(dirname "$0")/.."
fail=0
python3 checks/check_t3.py || fail=1
bash checks/check_problem1.sh >/dev/null 2>&1 && echo "PASS  problem 1 proof still passes" || { echo "FAIL  problem 1 proof broke"; fail=1; }
[ $fail -eq 0 ] && echo "ALL PASS" || echo "SOME FAIL"
exit $fail
