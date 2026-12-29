#!/usr/bin/env bash
# A-98, correction: `ruff format` wants one line of tests/helpers/renamed_models.py
# wrapped (stage 0 of the clean-clone run failed on it). No change of content.
# Run by maldun from the root of the worktree `redefine`.
set -euo pipefail
here=specs/snakeoil/staging/a98b
file=tests/helpers/renamed_models.py
[ -f "$here/install.sh" ] || { echo "run from the root of the worktree" >&2; exit 2; }
git diff --quiet HEAD -- "$file" || { echo "uncommitted changes in $file"; exit 1; }
cmp -s "$here/renamed_models.py" "$file" && { echo "already installed"; exit 0; }
cp "$here/renamed_models.py" "$file"
git add -- "$file" "$here"
git commit -q -m "plan: amend A-98, formatting of the models file (ruff format)" \
  -m "Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>" -- "$file" "$here"
echo "installed: $(git log --oneline -1)"
ruff=.venv/bin/ruff
[ -x "$ruff" ] || ruff=../../../.venv/bin/ruff
"$ruff" format --check src tools tests | tail -1
