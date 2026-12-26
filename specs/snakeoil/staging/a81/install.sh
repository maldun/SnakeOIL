#!/usr/bin/env bash
# Applies amendment A-81: requirement texts, test cases, one new protected test file (and two
# cases less in an old one), the binding map, the review log, a log entry and the model
# mirror.
# Run by maldun after signing, from anywhere in the worktree; a second run changes nothing.
# Commits nothing.
set -euo pipefail
cd "$(git -C "$(dirname "${BASH_SOURCE[0]}")" rev-parse --show-toplevel)"
python3 specs/snakeoil/staging/a81/install.py
python3 ~/.claude/skills/dev-workflow/scripts/model_sync.py --spec-dir specs/snakeoil --write
python3 ~/.claude/skills/dev-workflow/scripts/trace_check.py --spec-dir specs/snakeoil --tests-dir tests | tail -5 || true
git status --short
git diff --stat
