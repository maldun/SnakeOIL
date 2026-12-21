#!/usr/bin/env bash
# Correction of a defect in the installed test_vocabulary_slice9.py: the snippet of
# test_tc_lib_034_the_forms_pass_strict_mypy has two `from snakeoil import` lines, which ruff
# rejects (I001); the staged version has one parenthesized import. Run from the repository root.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
install -m 644 "$HERE/tests/acceptance/vocabulary/test_vocabulary_slice9.py" tests/acceptance/vocabulary/test_vocabulary_slice9.py
echo "corrected; run: .venv/bin/python -m pytest -q tests/acceptance/vocabulary"
