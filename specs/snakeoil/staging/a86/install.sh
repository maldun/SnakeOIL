#!/usr/bin/env bash
# A-86: connect checks port definitions and directions (REQ-DGN-043, 044).
# Run from the repository root, after signing amendment-a86-connect-checks-ports.md.
# The tests of TC-CON-025, 028 and 029 stay red until the reader is changed (Phase 3).
set -euo pipefail
doc=specs/snakeoil/amendment-a86-connect-checks-ports.md
here=specs/snakeoil/staging/a86
grep -q '^Approved by: *[^< ]' "$doc" || { echo "not signed: $doc"; exit 1; }
files=(
    specs/snakeoil/architecture.sysml
    specs/snakeoil/binding-map.md
    specs/snakeoil/plan.md
    specs/snakeoil/requirements.md
    specs/snakeoil/specification.sysml
    specs/snakeoil/test-requirements.md
    specs/snakeoil/test-spec.md
    tests/acceptance/reference/test_connect_omg.py
    tests/acceptance/translate/test_connect_problems.py
)
git diff --quiet HEAD -- "${files[@]}" ||
    { echo "not installed: uncommitted changes in the files of A-86"; git status --short -- "${files[@]}"; exit 1; }
git apply --check "$here/documents.patch" "$here/tests.patch" ||
    { echo "not installed: the patches do not apply, nothing changed"; exit 1; }
git apply "$here/documents.patch" "$here/tests.patch"
python3 "${SKILLS_DIR:-$HOME/.claude/skills}/dev-workflow/scripts/model_sync.py" --spec-dir specs/snakeoil --write || {
    git checkout -q HEAD -- "${files[@]}"
    echo "not installed: model_sync.py failed, the files are as before"
    exit 1
}
signed=$(<"$doc")
sed -i 's/^Status: proposed\./Status: approved./; s/ (proposed)$/ (approved)/' "$doc"
git commit -m "plan: amend A-86, connect checks port definitions and directions" \
    -m "Co-Authored-By: Claude Sonnet 5.6 <noreply@anthropic.com>" \
    -- "$doc" "${files[@]}" || {
    git checkout -q HEAD -- "${files[@]}"
    printf '%s\n' "$signed" > "$doc"
    echo "not installed: the commit failed, the files are as before"
    exit 1
}
