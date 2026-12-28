#!/usr/bin/env bash
# A-93 and its tests: install, then regenerate the mirrors and run the import tests.
# Run by maldun from the root of the worktree. It can be run a second time.
set -euo pipefail
here=specs/snakeoil/staging/a93
skills=${SKILLS_DIR:-$HOME/.claude/skills}
[ -f "$here/install.py" ] || { echo "run from the root of the worktree" >&2; exit 2; }
python3 "$here/install.py"
python3 "$skills/dev-workflow/scripts/model_sync.py" --spec-dir specs/snakeoil --write | tail -3
python3 "$skills/dev-workflow/scripts/model_sync.py" --spec-dir specs/snakeoil | tail -1
echo "--- the import tests"
pytest=.venv/bin/pytest
[ -x "$pytest" ] || pytest=../../../.venv/bin/pytest
PYTHONPATH=src "$pytest" -q -p no:cacheprovider --tb=short \
    tests/acceptance/translate/test_import_faults.py \
    tests/acceptance/translate/test_import_names.py | tail -5
