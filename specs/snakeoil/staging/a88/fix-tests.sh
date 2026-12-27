#!/usr/bin/env bash
# A-88: TC-CON-033 and TC-CON-035 passed before the code, because the old message
# quotes the line with the name. Each gets a counter-case. Run by maldun from the root.
set -euo pipefail
file=tests/acceptance/translate/test_relations.py
staged=specs/snakeoil/staging/a88/tree/$file
[ -f "$staged" ] || { echo "run from the repository root" >&2; exit 2; }
cp "$staged" "$file"
PYTHONPATH=src ../../../.venv/bin/pytest -q -p no:cacheprovider "$file" \
    tests/acceptance/contract/test_if_002_v12.py 2>&1 | tail -16 || true
