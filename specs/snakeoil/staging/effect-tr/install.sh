#!/usr/bin/env bash
# The test requirements of G-BEHAVIOR.EFFECT: install, regenerate the mirror, check the traces.
# Run by maldun from the root of the worktree. It can be run a second time.
set -euo pipefail
here=specs/snakeoil/staging/effect-tr
skills=${SKILLS_DIR:-$HOME/.claude/skills}
[ -f "$here/install.py" ] || { echo "run from the repository root" >&2; exit 2; }
python3 "$here/install.py"
python3 "$skills/dev-workflow/scripts/model_sync.py" --spec-dir specs/snakeoil --write | tail -3
python3 "$skills/dev-workflow/scripts/trace_check.py" --spec-dir specs/snakeoil --tests-dir tests --src-dir src | grep "EFF" | grep -v "no @pytest.mark.req" | head -20 || true
