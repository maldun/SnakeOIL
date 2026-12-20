#!/usr/bin/env bash
# Amendment A-39: record of the shared helpers moved to src/snakeoil/support (decomposition.yaml, protected).
#  decomposition-a39.patch: the shared helpers moved to src/snakeoil/support (committed before): `shared:` gets
#  src/snakeoil/support, and source, numbers, names, keywords leave the `code:` lists of N-2.1 and N-3.1.
# node_boundary_check will report 3 B2 errors: the direction of the calls (see log A-39).
# Run from anywhere in the repository:  bash specs/snakeoil/staging/a39/install-a39.sh
# Safe to run twice. Commits nothing.
set -euo pipefail
cd "$(git -C "$(dirname "$0")" rev-parse --show-toplevel)"
SK="${SKILLS_DIR:-$HOME/.claude/skills}"
REC=specs/snakeoil/decomposition.yaml
P=specs/snakeoil/staging/a39/decomposition-a39.patch

if git apply --check --reverse "$P" 2>/dev/null; then
  echo "A-39 is already in $REC"
else
  git apply "$P"
  echo "patched $REC"
fi
echo "--- decomp_check"
python3 "$SK/decomposition/scripts/decomp_check.py" --record "$REC" --root . | grep -E "ERROR|WARN|error\(s\)" || true
echo "--- node_boundary_check (expected: 3 B2 errors, the direction of three calls)"
python3 "$SK/decomposition/scripts/node_boundary_check.py" --record "$REC" --src src | tail -14 || true
echo "--- changed files"
git diff --stat | tail -3
echo "Next: read 'git diff', then commit (decomposition.yaml is protected; the commit is yours)."
