#!/usr/bin/env bash
# Installs the red acceptance tests of slice 8 (protected paths). Run from the repository root:
#   bash specs/snakeoil/staging/slice8/install-slice8.sh
# Review first: diff -r specs/snakeoil/staging/slice8/tests tests ; nothing outside tests/ is touched.
# Install the amendment A-18 (amend/install-docs-amendment.sh) and patch-if-002-v6.sh first or after;
# the order does not matter, the checks of both are red until slice 8 is implemented.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
[ -f pyproject.toml ] && [ -d tests/acceptance ] || { echo "run from the repository root" >&2; exit 2; }
for f in acceptance/contract/test_if_002_slice8.py acceptance/vocabulary/test_vocabulary_slice8.py \
         acceptance/reader/test_read_structure_slice8.py acceptance/writer/test_write_structure_slice8.py \
         acceptance/translate/test_translate_slice8.py smoke/test_slice8.py; do
  install -m 644 "$HERE/tests/$f" "tests/$f"
done
for g in corpus_packages corpus_comments corpus_documentation; do
  install -m 644 "$HERE/golden/$g.sysml" tests/helpers/golden/$g.sysml
done
echo "installed; now: git add -A tests && git commit, then tag plan-baseline-slice8"
