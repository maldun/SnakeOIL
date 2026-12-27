#!/usr/bin/env bash
# A-92: a member declared again (REQ-STR-048 to 050, REQ-DGN-052 to 055, REQ-SRD-138,
# REQ-SWR-072). Run from the root of the worktree `redefine`.
# The new checks and the changed expected texts stay red until the code is written.
set -euo pipefail
doc=specs/snakeoil/amendment-a92-member-declared-again.md
goal=specs/snakeoil/goals/G-REDEFINE/goal.md
here=specs/snakeoil/staging/a92
skills=${SKILLS_DIR:-$HOME/.claude/skills}
[ -f "$here/documents.patch" ] || { echo "run from the repository root" >&2; exit 2; }
grep -q '^Approved by: *[^< ]' "$doc" || { echo "not signed: $doc"; exit 1; }
mapfile -t all < <(git apply --numstat "$here/documents.patch" "$here/tests.patch" | cut -f3)
new=() changed=()
for f in "${all[@]}"; do
    if git cat-file -e "HEAD:$f" 2>/dev/null; then changed+=("$f"); else new+=("$f"); fi
done
git diff --quiet HEAD -- "${changed[@]}" ||
    { echo "not installed: uncommitted changes in files of A-92"; git status --short -- "${changed[@]}"; exit 1; }
git apply --check "$here/documents.patch" "$here/tests.patch" ||
    { echo "not installed: the patches do not apply, nothing changed"; exit 1; }
git apply "$here/documents.patch" "$here/tests.patch"
signed=$(<"$doc")
restore() {
    git reset -q -- "${new[@]}" "$doc" "$goal" "$here"
    rm -f "${new[@]}"
    git checkout -q HEAD -- "${changed[@]}"
    printf '%s\n' "$signed" > "$doc"
    echo "not installed: $1, the files are as before"
    exit 1
}
python3 "$skills/dev-workflow/scripts/model_sync.py" --spec-dir specs/snakeoil --write || restore "model_sync.py failed"
sed -i 's/^Status: proposed\./Status: approved./; s/ (proposed)$/ (approved)/' "$doc"
{
    git add -- "${new[@]}" "$doc" "$goal" "$here" &&
    git commit -q -m "plan: amend A-92, a member declared again (red)" \
        -m "Co-Authored-By: Claude Sonnet 5.6 <noreply@anthropic.com>" \
        -- "$doc" "$goal" "$here" "${changed[@]}" "${new[@]}"
} || restore "the commit failed"
echo "installed: $(git log --oneline -1)"
echo "--- the new checks without the pilot (red until the code is written)"
PYTHONPATH=src "${VENV:-../../../.venv}/bin/pytest" -q -p no:cacheprovider \
    tests/acceptance/translate/test_declared_again.py \
    tests/acceptance/contract/test_if_002_v14.py 2>&1 | tail -16 || true
