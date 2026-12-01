#!/usr/bin/env bash
# Installs the red acceptance tests of slice 9 (protected paths). Run from the repository root:
#   bash specs/snakeoil/staging/slice9/install-slice9.sh
# Review first: diff -r specs/snakeoil/staging/slice9/tests tests ; nothing outside tests/ is touched.
# Also run patch-if-002-v8.sh and patch-test-requirements-slice9.sh (the order does not matter),
# and paste the prototype test PRT-18 (specs/snakeoil/prototype/proposed-prototype-test-prt18.yaml).
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
[ -f pyproject.toml ] && [ -d tests/acceptance ] || { echo "run from the repository root" >&2; exit 2; }
for f in acceptance/contract/test_if_002_slice9.py acceptance/vocabulary/test_vocabulary_slice9.py \
         acceptance/reader/test_read_structure_slice9.py acceptance/writer/test_write_structure_slice9.py \
         acceptance/translate/test_translate_slice9.py smoke/test_slice9.py; do
  install -m 644 "$HERE/tests/$f" "tests/$f"
done
install -m 644 "$HERE/golden/corpus_derivation.sysml" tests/helpers/golden/corpus_derivation.sysml
# IF-002 v8 appends four fields to StructureModel: the v6 check of the last four fields looks one step earlier.
python3 - <<'PY'
p = "tests/acceptance/contract/test_if_002_slice8.py"
s = open(p).read()
old = "assert field_names(StructureModel)[-4:] == ["
if old in s:
    open(p, "w").write(s.replace(old, "assert field_names(StructureModel)[-8:-4] == [", 1))
    print("patched", p)
PY
echo "installed; now: git add -A tests && git commit, then tag plan-baseline-slice9"
