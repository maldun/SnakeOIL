#!/usr/bin/env bash
# A-89: install the red tests and the document changes, then regenerate the mirrors.
# Run by maldun from the root of the worktree. It can be run a second time.
set -euo pipefail
here=specs/snakeoil/staging/a89
skills=${SKILLS_DIR:-$HOME/.claude/skills}
[ -f "$here/install.py" ] || { echo "run from the repository root" >&2; exit 2; }
python3 "$here/install.py"
python3 "$skills/dev-workflow/scripts/model_sync.py" --spec-dir specs/snakeoil --write
python3 "$skills/dev-workflow/scripts/model_sync.py" --spec-dir specs/snakeoil
echo "--- trace check (six older errors of the overlay markers are known)"
python3 "$skills/dev-workflow/scripts/trace_check.py" --spec-dir specs/snakeoil --tests-dir tests |
    grep -E "error\(s\)|^\| ERROR" || true
echo "--- the new checks (they are red until the code is written)"
PYTHONPATH=src ../../../.venv/bin/pytest -q -p no:cacheprovider \
    tests/acceptance/translate/test_formula_faults.py \
    tests/acceptance/contract/test_if_002_v12.py 2>&1 | tail -16 || true
