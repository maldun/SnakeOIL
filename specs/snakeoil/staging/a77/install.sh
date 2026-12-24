#!/usr/bin/env bash
# Applies amendment A-77: requirement texts, test cases, TR-DEM-002 and 003, the protected
# tests, the binding map, step 6 of decomposition.yaml, the review log and the model mirror.
# Run by maldun from the root of the worktree after signing; a second run changes nothing.
# Commits nothing.
set -euo pipefail
python3 specs/snakeoil/staging/a77/install.py
python3 ~/.claude/skills/dev-workflow/scripts/model_sync.py --spec-dir specs/snakeoil --write
