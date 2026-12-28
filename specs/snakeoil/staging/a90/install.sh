#!/usr/bin/env bash
# A-90 and the red tests of G-IMPORT.PAIR: install, then regenerate the mirrors.
# Run by maldun from the root of the worktree. It can be run a second time.
set -euo pipefail
here=specs/snakeoil/staging/a90
skills=${SKILLS_DIR:-$HOME/.claude/skills}
[ -f "$here/install.py" ] || { echo "run from the repository root" >&2; exit 2; }
python3 "$here/install.py"
python3 "$skills/dev-workflow/scripts/model_sync.py" --spec-dir specs/snakeoil --write
python3 "$skills/dev-workflow/scripts/model_sync.py" --spec-dir specs/snakeoil
echo "--- the new checks: 9 are red until the code is written (TC-IMP-014, 018, 019, 027)"
PYTHONPATH=src ../../../.venv/bin/pytest -q -p no:cacheprovider --tb=no \
    tests/acceptance/translate/test_imports.py \
    tests/acceptance/translate/test_import_faults.py \
    tests/acceptance/translate/test_import_names.py \
    tests/acceptance/refcheck/test_together.py \
    tests/acceptance/reader/test_read_structure_a20.py 2>&1 | tail -12 || true
