#!/usr/bin/env bash
# T-89 (G-REDEFINE) into the worktree `redefine`. Run by maldun from the main checkout.
# 1. The two protected checks of the IF-002 fields learn `replaces` (v14, approved with A-92).
# 2. The commit of T-89 (code, unit tests, log, handover) with `git am`.
# If step 2 fails, step 1 stays and the script says so.
set -euo pipefail
root=$(git rev-parse --show-toplevel)
here=$root/specs/snakeoil/staging/redefine-t89
tree=$root/.claude/worktrees/redefine
[ -d "$tree" ] || { echo "run from the main checkout" >&2; exit 2; }
fields=(
  tests/acceptance/contract/test_if_002_slice4.py
  tests/acceptance/contract/test_if_002_slice7.py
)
cd "$tree"
[ "$(git branch --show-current)" = goal/redefine ] ||
  { echo "not installed: the worktree is not on goal/redefine"; exit 1; }
[ -z "$(git status --porcelain --untracked-files=no)" ] ||
  { echo "not installed: uncommitted changes"; git status --short; exit 1; }
git merge-base --is-ancestor fe3bb3b HEAD ||
  { echo "not installed: fe3bb3b is not in this branch"; exit 1; }
if grep -q 'IF-002 v14' src/snakeoil/model.py; then echo "already installed"; exit 0; fi
git apply --check "$here/if-002-v14-fields.patch" "$here"/0001-*.patch ||
  { echo "not installed: the patches do not apply, nothing changed"; exit 1; }
git apply "$here/if-002-v14-fields.patch"
git commit -q -m "test: IF-002 v14, the field checks know replaces (A-92)" \
  -m "Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>" -- "${fields[@]}" ||
  { git apply -R "$here/if-002-v14-fields.patch"; echo "not installed: the commit failed"; exit 1; }
git am -q "$here"/0001-*.patch ||
  { git am --abort; echo "the checks are installed, the code is not: git am failed"; exit 1; }
echo "installed:"; git log --oneline -2
echo "--- expected: 7 failed (T-90: TC-DGN-052 to 055), all others pass"
"$root/.venv/bin/pytest" -q -p no:cacheprovider --tb=no tests/acceptance/contract \
  tests/acceptance/translate/test_declared_again.py \
  tests/unit/test_declared_again_rules.py | tail -10 || true
