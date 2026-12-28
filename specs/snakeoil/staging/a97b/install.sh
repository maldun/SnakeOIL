#!/usr/bin/env bash
# A-97, correction: a class in another file is written with its package also if it is
# imported (REQ-SWR-043, "with the package in front if that class is defined in another
# file"). The expected line of the third model of TC-SWR-093 said `Car::engine`.
# Run by maldun from the root of the worktree `redefine`.
set -euo pipefail
here=specs/snakeoil/staging/a97b
new=(tests/helpers/renamed_models.py tests/acceptance/translate/test_mark_above_renaming.py)
[ -f "$here/install.sh" ] || { echo "run from the root of the worktree" >&2; exit 2; }
git diff --quiet HEAD -- "${new[@]}" || { echo "uncommitted changes in the tests"; exit 1; }
cmp -s "$here/renamed_models.py" tests/helpers/renamed_models.py && { echo "already installed"; exit 0; }
cp "$here/renamed_models.py" tests/helpers/renamed_models.py
cp "$here/test_mark_above_renaming.py" tests/acceptance/translate/test_mark_above_renaming.py
git add -- "${new[@]}" "$here"
git commit -q -m "plan: amend A-97, the imported class is written with its package too" \
  -m "Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>" -- "${new[@]}" "$here"
pytest=.venv/bin/pytest
[ -x "$pytest" ] || pytest=../../../.venv/bin/pytest
echo "installed: $(git log --oneline -1)"
"${pytest}" -q -p no:cacheprovider --tb=short tests/acceptance/translate/test_mark_above_renaming.py | tail -5
