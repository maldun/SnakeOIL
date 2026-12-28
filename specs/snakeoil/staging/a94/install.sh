#!/usr/bin/env bash
# A-94: `redefines` may name a class that inherits the member (REQ-SRD-070).
# Run by maldun from the root of the worktree `redefine`, when T-91 starts: it installs,
# regenerates the mirrors and commits. The new test is red until T-91 is written.
set -euo pipefail
doc=specs/snakeoil/amendment-a94-redefine-an-inherited-member.md
here=specs/snakeoil/staging/a94
skills=${SKILLS_DIR:-$HOME/.claude/skills}
files=(
  specs/snakeoil/nodes/N-2-reader/nodes/N-2.1-structure-reader/requirements.md
  specs/snakeoil/nodes/N-2-reader/nodes/N-2.1-structure-reader/specification.sysml
  specs/snakeoil/specification.sysml
  specs/snakeoil/test-spec.md
  tests/acceptance/reader/test_read_structure_slice7.py
)
[ -f "$here/install.py" ] || { echo "run from the root of the worktree" >&2; exit 2; }
grep -q '^Approved by: *[^< ]' "$doc" || { echo "not signed: $doc"; exit 1; }
grep -q 'def derives' src/snakeoil/support/inheritance.py ||
  { echo "not installed: G-IMPORT.PAIR is not merged into this branch yet, T-91 needs its code"; exit 1; }
git diff --quiet HEAD -- "${files[@]}" ||
  { echo "not installed: uncommitted changes in files of A-94"; git status --short -- "${files[@]}"; exit 1; }
python3 "$here/install.py"
python3 "$skills/dev-workflow/scripts/model_sync.py" --spec-dir specs/snakeoil --write | tail -3
if git diff --quiet HEAD -- "${files[@]}"; then
  echo "already installed"
else
  git commit -q -m "plan: amend A-94, redefines may name an inherited member (red)" \
    -m "Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>" -- "${files[@]}"
  echo "installed: $(git log --oneline -1)"
fi
echo "--- the test (the case Sport is red until T-91 is written)"
pytest=.venv/bin/pytest
[ -x "$pytest" ] || pytest=../../../.venv/bin/pytest
"$pytest" -q -p no:cacheprovider --tb=no \
  tests/acceptance/reader/test_read_structure_slice7.py | tail -4 || true
