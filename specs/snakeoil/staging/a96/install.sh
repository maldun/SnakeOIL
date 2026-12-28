#!/usr/bin/env bash
# A-96: a name declared again below a class that renamed it (REQ-SRD-138, REQ-SWR-072,
# REQ-SWR-043). Run by maldun from the root of the worktree `redefine`: it installs,
# regenerates the mirrors and commits. The new tests are red until T-92 is written.
set -euo pipefail
doc=specs/snakeoil/amendment-a96-old-name-below-another-name.md
here=specs/snakeoil/staging/a96
skills=${SKILLS_DIR:-$HOME/.claude/skills}
reader=specs/snakeoil/nodes/N-2-reader/nodes/N-2.1-structure-reader
writer=specs/snakeoil/nodes/N-3-writer/nodes/N-3.1-structure-writer
files=(
  "$reader/requirements.md" "$reader/specification.sysml"
  "$writer/requirements.md" "$writer/specification.sysml"
  specs/snakeoil/requirements.md specs/snakeoil/specification.sysml
  specs/snakeoil/test-spec.md specs/snakeoil/test-requirements.md
  specs/snakeoil/binding-map.md
)
new=(
  tests/helpers/renamed_models.py
  tests/acceptance/translate/test_declared_again_renamed.py
  tests/acceptance/reference/test_declared_again_renamed_pilot.py
)
[ -f "$here/install.py" ] || { echo "run from the root of the worktree" >&2; exit 2; }
grep -q '^Approved by: *[^< ]' "$doc" || { echo "not signed: $doc"; exit 1; }
git diff --quiet HEAD -- "${files[@]}" ||
  { echo "not installed: uncommitted changes in files of A-96"; git status --short -- "${files[@]}"; exit 1; }
python3 "$here/install.py"
python3 "$skills/dev-workflow/scripts/model_sync.py" --spec-dir specs/snakeoil --write | tail -3
git add -- "${new[@]}" "$here"
if git diff --quiet HEAD -- "${files[@]}" "${new[@]}" "$doc" "$here"; then
  echo "already installed"
else
  git commit -q -m "plan: amend A-96, the old name below a class that renamed it (red)" \
    -m "Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>" \
    -- "${files[@]}" "${new[@]}" "$doc" "$here"
  echo "installed: $(git log --oneline -1)"
fi
echo "--- the new tests (3 red until T-92 is written)"
pytest=.venv/bin/pytest
[ -x "$pytest" ] || pytest=../../../.venv/bin/pytest
"$pytest" -q -p no:cacheprovider --tb=no \
  tests/acceptance/translate/test_declared_again_renamed.py | tail -5 || true
