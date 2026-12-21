#!/usr/bin/env bash
# Installs the red acceptance tests of slice 7 (protected paths). Run from the repository root:
#   bash <path-to-this-stage>/install-slice7.sh
# Review first: diff -r <stage>/tests tests ; nothing outside tests/ is touched.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
[ -f pyproject.toml ] && [ -d tests/acceptance ] || { echo "run from the repository root" >&2; exit 2; }
for f in acceptance/contract/test_if_002_slice7.py acceptance/vocabulary/test_vocabulary_slice7.py \
         acceptance/reader/test_read_structure_slice7.py acceptance/writer/test_write_structure_slice7.py \
         acceptance/translate/test_translate_slice7.py smoke/test_slice7.py; do
  install -m 644 "$HERE/tests/$f" "tests/$f"
done
for g in "$HERE"/golden/*.sysml; do install -m 644 "$g" tests/helpers/golden/"$(basename "$g")"; done
echo "installed; now: git add -A tests && git commit, then tag plan-baseline-slice7"
