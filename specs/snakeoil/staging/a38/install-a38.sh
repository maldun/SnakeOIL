#!/usr/bin/env bash
# Amendment A-38: the code map and the trust decisions of decomposition.yaml (protected).
#  decomposition-a38.patch: `code:` for N-0 to N-6 and every leaf, `shared:` model.py, and
#  `trust: internal` for IF-001, IF-003, IF-005. Then decomp_check and node_boundary_check.
# node_boundary_check will report 10 B2 errors: siblings import each other's code (see log A-38).
# Run from anywhere in the repository:  bash specs/snakeoil/staging/a38/install-a38.sh
# Safe to run twice. Commits nothing.
set -euo pipefail
cd "$(git -C "$(dirname "$0")" rev-parse --show-toplevel)"
SK="${SKILLS_DIR:-$HOME/.claude/skills}"
REC=specs/snakeoil/decomposition.yaml
P=specs/snakeoil/staging/a38/decomposition-a38.patch

if git apply --check --reverse "$P" 2>/dev/null; then
  echo "A-38 is already in $REC"
else
  git apply "$P"
  echo "patched $REC"
fi
echo "--- decomp_check"
python3 "$SK/decomposition/scripts/decomp_check.py" --record "$REC" --root . | grep -E "ERROR|WARN|error\(s\)" || true
echo "--- node_boundary_check (expected: 10 B2 errors, the code does not follow the cut)"
python3 "$SK/decomposition/scripts/node_boundary_check.py" --record "$REC" --src src | tail -14 || true
echo "--- changed files"
git diff --stat | tail -3
echo "Next: read 'git diff', then commit (decomposition.yaml is protected; the commit is yours)."
