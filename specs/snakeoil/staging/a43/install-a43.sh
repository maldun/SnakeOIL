#!/usr/bin/env bash
# Amendment A-43: docstrings and comments of six protected acceptance tests (test_doc_check, tests/acceptance).
#  tests-docs-a43.patch adds an `Example:` line to TC-SRD-087, 089, 092, 096, 098 (test_read_structure_a20.py)
#  and Given/When/Then comments to TC-SWR-079 (test_write_structure_a32.py). No code line changes.
# Run from anywhere in the repository:  bash specs/snakeoil/staging/a43/install-a43.sh
# Safe to run twice. Runs test_doc_check and the fast acceptance checks. Commits nothing.
set -euo pipefail
cd "$(git -C "$(dirname "$0")" rev-parse --show-toplevel)"
SK="${SKILLS_DIR:-$HOME/.claude/skills}"
P=specs/snakeoil/staging/a43/tests-docs-a43.patch

if git apply --check --reverse "$P" 2>/dev/null; then
  echo "A-43 is already in the tests"
else
  git apply "$P"
  echo "patched the two test files"
fi
echo "--- test_doc_check (tests): errors"
python3 "$SK/dev-workflow/scripts/test_doc_check.py" --tests-dir tests 2>&1 | tail -1
echo "--- acceptance checks (fast)"
find tests -name __pycache__ -prune -exec rm -rf {} +
.venv/bin/python -m pytest tests/acceptance -q -m "not large" -p no:cacheprovider 2>&1 | tail -1
echo "--- changed files"
git diff --stat | tail -1
echo "Next: read 'git diff', then commit (tests/acceptance is protected; the commit is yours)."
