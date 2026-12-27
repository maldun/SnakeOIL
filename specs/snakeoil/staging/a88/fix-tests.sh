#!/usr/bin/env bash
# A-88: put the staged version of the checks of the translation in place. It is
# corrected as the log says. Run by maldun from the root of the worktree.
set -euo pipefail
file=tests/acceptance/translate/test_relations.py
staged=specs/snakeoil/staging/a88/tree/$file
[ -f "$staged" ] || { echo "run from the repository root" >&2; exit 2; }
cp "$staged" "$file"
PYTHONPATH=src ../../../.venv/bin/pytest -q -p no:cacheprovider "$file" \
    tests/acceptance/contract/test_if_002_v12.py 2>&1 | tail -16 || true
