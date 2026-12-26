#!/usr/bin/env bash
# A-87: inherited members, one rule for all uses (REQ-SYN-075, REQ-DGN-045).
# Run from the repository root, after signing amendment-a87-inherited-members.md.
# The tests of TC-SYN-075, TC-DGN-045 and TC-CON-030 stay red until the readers are
# changed (Phase 3).
set -euo pipefail
doc=specs/snakeoil/amendment-a87-inherited-members.md
here=specs/snakeoil/staging/a87
grep -q '^Approved by: *[^< ]' "$doc" || { echo "not signed: $doc"; exit 1; }
new=tests/acceptance/translate/test_inherited_members.py
changed=(
    specs/snakeoil/architecture.sysml
    specs/snakeoil/binding-map.md
    specs/snakeoil/plan.md
    specs/snakeoil/requirements.md
    specs/snakeoil/specification.sysml
    specs/snakeoil/test-requirements.md
    specs/snakeoil/test-spec.md
    specs/snakeoil/nodes/N-2-reader/nodes/N-2.1-structure-reader/requirements.md
    specs/snakeoil/nodes/N-2-reader/nodes/N-2.1-structure-reader/specification.sysml
    specs/snakeoil/nodes/N-2-reader/nodes/N-2.2-requirement-reader/requirements.md
    specs/snakeoil/nodes/N-2-reader/nodes/N-2.2-requirement-reader/specification.sysml
    tests/acceptance/translate/test_connect_problems.py
)
git diff --quiet HEAD -- "${changed[@]}" && [ ! -e "$new" ] ||
    { echo "not installed: uncommitted changes in the files of A-87"; git status --short -- "${changed[@]}" "$new"; exit 1; }
git apply --check "$here/documents.patch" "$here/tests.patch" ||
    { echo "not installed: the patches do not apply, nothing changed"; exit 1; }
git apply "$here/documents.patch" "$here/tests.patch"
restore() {
    git reset -q -- "$new"
    rm -f "$new"
    git checkout -q HEAD -- "${changed[@]}"
}
python3 "${SKILLS_DIR:-$HOME/.claude/skills}/dev-workflow/scripts/model_sync.py" --spec-dir specs/snakeoil --write || {
    restore
    echo "not installed: model_sync.py failed, the files are as before"
    exit 1
}
signed=$(<"$doc")
sed -i 's/^Status: proposed\./Status: approved./; s/ (proposed)$/ (approved)/' "$doc"
{
    git add -- "$new" &&
    git commit -m "plan: amend A-87, inherited members, one rule for all uses" \
        -m "Co-Authored-By: Claude Sonnet 5.6 <noreply@anthropic.com>" \
        -- "$doc" "${changed[@]}" "$new"
} || {
    restore
    printf '%s\n' "$signed" > "$doc"
    echo "not installed: the commit failed, the files are as before"
    exit 1
}
