#!/usr/bin/env bash
# A-99: a mark below a class that renamed one declaration, and a class hidden by a member (REQ-SWR-043).
# Run by maldun from the root of the worktree `redefine`: it installs, regenerates the
# mirrors and commits. TC-SWR-095 is red until T-95 is written.
set -euo pipefail
doc=specs/snakeoil/amendment-a99-mark-renamed-once-and-hidden-class.md
here=specs/snakeoil/staging/a99
skills=${SKILLS_DIR:-$HOME/.claude/skills}
writer=specs/snakeoil/nodes/N-3-writer/nodes/N-3.1-structure-writer
files=(
  "$writer/requirements.md" "$writer/specification.sysml"
  specs/snakeoil/specification.sysml
  specs/snakeoil/test-spec.md specs/snakeoil/test-requirements.md
  specs/snakeoil/binding-map.md
)
new=(
  tests/helpers/renamed_models.py
  tests/acceptance/translate/test_mark_renamed_once.py
  tests/acceptance/reference/test_declared_again_renamed_pilot.py
)
[ -f "$here/install.py" ] || { echo "run from the root of the worktree" >&2; exit 2; }
grep -q '^Approved by: *[^< ]' "$doc" || { echo "not signed: $doc"; exit 1; }
git diff --quiet HEAD -- "${files[@]}" "${new[@]}" ||
  { echo "not installed: uncommitted changes in files of A-99"; git status --short -- "${files[@]}" "${new[@]}"; exit 1; }
python3 "$here/install.py"
python3 "$skills/dev-workflow/scripts/model_sync.py" --spec-dir specs/snakeoil --write | tail -3
git add -- "${new[@]}" "$here"
if git diff --quiet HEAD -- "${files[@]}" "${new[@]}" "$doc" "$here"; then
  echo "already installed"
else
  git commit -q -m "plan: amend A-99, a mark below a class that renamed one declaration, and a class hidden by a member (red)" \
    -m "Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>" \
    -- "${files[@]}" "${new[@]}" "$doc" "$here"
  echo "installed: $(git log --oneline -1)"
fi
echo "--- the new tests (TC-SWR-095: 7 of 8 red until T-95 is written)"
pytest=.venv/bin/pytest
[ -x "$pytest" ] || pytest=../../../.venv/bin/pytest
"$pytest" -q -p no:cacheprovider --tb=no \
  tests/acceptance/translate/test_mark_renamed_once.py | tail -5 || true
