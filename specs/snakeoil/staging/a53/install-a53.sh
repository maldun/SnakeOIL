#!/usr/bin/env bash
# Amendment A-53: the evidence of REQ-REF-012 (TC-REF-019 to 022) moves from the unprotected
# tests/unit into the protected tests/acceptance/reference (M-2 of verification-report-g-mvp-4.md).
#  1. Copies the two staged files into tests/acceptance/reference/.
#  2. Removes the two unit files they replace (git rm; the content lives on, in the acceptance files).
# Run from the repository root:  bash specs/snakeoil/staging/a53/install-a53.sh
# Safe to run twice. Commits nothing.
set -euo pipefail
S=specs/snakeoil/staging/a53
[ -d "$S/tests" ] && [ -d tests/acceptance/reference ] || { echo "run from the repository root" >&2; exit 2; }
for f in test_model_compare_a34_findings.py test_model_compare_a35_findings.py; do
  cp "$S/tests/acceptance/reference/$f" "tests/acceptance/reference/$f"
  if [ -f "tests/unit/$f" ]; then git rm -q "tests/unit/$f"; echo "moved $f"; else echo "$f already moved"; fi
done
echo "--- checks"
.venv/bin/ruff format --check tests/acceptance/reference
.venv/bin/ruff check tests/acceptance/reference
.venv/bin/python tools/no_skips.py tests/acceptance/reference -q -m large 2>&1 | tail -3
echo "Next: read 'git status', sign the A-53 entry, commit."
