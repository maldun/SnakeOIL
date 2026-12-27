#!/usr/bin/env bash
# A-91 and its test: install, then regenerate the mirrors.
# Run by maldun from the root of the worktree. It can be run a second time.
set -euo pipefail
here=specs/snakeoil/staging/a91
skills=${SKILLS_DIR:-$HOME/.claude/skills}
[ -f "$here/install.py" ] || { echo "run from the repository root" >&2; exit 2; }
python3 "$here/install.py"
python3 "$skills/dev-workflow/scripts/model_sync.py" --spec-dir specs/snakeoil --write | tail -3
python3 "$skills/dev-workflow/scripts/model_sync.py" --spec-dir specs/snakeoil | tail -1
echo "--- the import tests"
PYTHONPATH=src ../../../.venv/bin/pytest -q -p no:cacheprovider --tb=no \
    tests/acceptance/translate/test_import_python_modules.py \
    tests/acceptance/translate/test_import_faults.py 2>&1 | tail -5 || true
