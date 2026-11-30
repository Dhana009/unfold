#!/usr/bin/env bash
# Proof for the format step (decisions 0019-0021). Coordinator-written; the builder must not edit it.
set -u
cd "$(dirname "$0")/.."
fail=0
python3 checks/check_format.py || fail=1
python3 plugin/skills/unfold-write/scripts/validate.py samples/bank --strict >/dev/null 2>&1 && echo "PASS  validate --strict on samples/bank" || { echo "FAIL  validate --strict on samples/bank"; fail=1; }
tmp=$(mktemp -d); cp -R samples/bank "$tmp/bank"
python3 plugin/skills/unfold-write/scripts/roundtrip.py "$tmp/bank" >/dev/null 2>&1 && echo "PASS  round trip on samples/bank" || { echo "FAIL  round trip on samples/bank"; fail=1; }
rm -rf "$tmp"
python3 -m pytest -q tests -m "not slow" >/dev/null 2>&1 && echo "PASS  tests" || { echo "FAIL  tests"; fail=1; }
[ $fail -eq 0 ] && echo "ALL PASS" || echo "SOME FAIL"
exit $fail
