#!/usr/bin/env bash
# Amendment A-47: `ruff format` of the protected test tests/acceptance/devenv/test_licence_a45.py (A-45).
#  format-a47.patch only wraps two long lines; the syntax tree is the same before and after.
# Run from anywhere in the repository:  bash specs/snakeoil/staging/a47/install-a47.sh
# Safe to run twice. Commits nothing.
set -euo pipefail
cd "$(git -C "$(dirname "$0")" rev-parse --show-toplevel)"
P=specs/snakeoil/staging/a47/format-a47.patch
if git apply --check --reverse "$P" 2>/dev/null; then
  echo "A-47 is already installed"
else
  git apply "$P"
  echo "patched tests/acceptance/devenv/test_licence_a45.py"
fi
echo "--- ruff format --check (the step 'format' of stages.yaml)"
.venv/bin/ruff format --check src tools tests | tail -1
echo "--- the checks of the file"
PYTHONPATH=src .venv/bin/python -m pytest tests/acceptance/devenv/test_licence_a45.py -q -p no:cacheprovider | tail -1
echo "Next: read 'git diff', then commit."
