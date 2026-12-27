#!/usr/bin/env bash
# G-IMPORT.PAIR: model_set.py and module_names.py join the code of node N-0.
# Run by maldun from the root of the worktree. It can be run a second time.
set -euo pipefail
here=specs/snakeoil/staging/import-pair-nodes
skills=${SKILLS_DIR:-$HOME/.claude/skills}
[ -f "$here/decomposition.patch" ] || { echo "run from the repository root" >&2; exit 2; }
if git apply --reverse --check "$here/decomposition.patch" 2>/dev/null; then
    echo "already installed"
else
    git apply "$here/decomposition.patch"
    echo "changed specs/snakeoil/decomposition.yaml"
fi
python3 "$skills/decomposition/scripts/node_boundary_check.py" \
    --record specs/snakeoil/decomposition.yaml --root .
