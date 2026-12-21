#!/usr/bin/env bash
# Amendment A-54, step 2: the generated module writer/library_features.py is now writer/library_constants.py
# (a constants module for constants_check). decomposition.yaml (protected) lists the file under N-3.1.
# Run from the repository root:  bash specs/snakeoil/staging/a54/install-a54-step2.sh
# Safe to run twice. Commits nothing.
set -euo pipefail
Y=specs/snakeoil/decomposition.yaml
[ -f "$Y" ] || { echo "run from the repository root" >&2; exit 2; }
if grep -q 'src/snakeoil/writer/library_features.py' "$Y"; then
  sed -i 's#src/snakeoil/writer/library_features.py#src/snakeoil/writer/library_constants.py#' "$Y"
  echo "decomposition.yaml: library_features.py -> library_constants.py"
else
  echo "decomposition.yaml already changed"
fi
python3 "${SKILLS_DIR:-$HOME/.claude/skills}/decomposition/scripts/node_boundary_check.py" --record "$Y" --root . 2>&1 | tail -3
git diff --stat -- "$Y" | tail -1
echo "Next: read 'git diff', then commit."
