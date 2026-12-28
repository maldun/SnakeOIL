#!/usr/bin/env bash
# Finishes the merge of goal/connect.value into goal/redefine: resolves the one conflict
# agents may not edit (test-requirements.md, both sides kept, the A-92 group renumbered
# 16 -> 17), regenerates the mirrors and commits the merge.
# Run by maldun from the root of the worktree `redefine`.
set -euo pipefail
tr=specs/snakeoil/test-requirements.md
here=specs/snakeoil/staging/merge-connect
skills=${SKILLS_DIR:-$HOME/.claude/skills}
git rev-parse -q --verify MERGE_HEAD >/dev/null || { echo "no merge in progress" >&2; exit 2; }
others=$(git diff --name-only --diff-filter=U | grep -vx "$tr" || true)
[ -z "$others" ] || { echo "other conflicts are open: $others" >&2; exit 1; }
if grep -q '^<<<<<<< ' "$tr"; then python3 -I "$here/resolve.py" "$tr"; fi
python3 "$skills/dev-workflow/scripts/model_sync.py" --spec-dir specs/snakeoil --write | tail -3
git add -- "$tr" "$here"
git add -u -- specs/snakeoil
git commit -q -m "merge: goal/connect.value into goal/redefine (G-IMPORT.PAIR)" \
  -m "Co-Authored-By: Claude Sonnet 5.6 <noreply@anthropic.com>"
echo "merged: $(git log --oneline -1)"
