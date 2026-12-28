#!/usr/bin/env bash
# Applies amendment A-75 (signed by maldun, 2026-12-24): requirement texts, test cases,
# TR-DEM-002 to 004, the protected tests, the status fields, the review log and the model mirror.
# Run by maldun from the root of the worktree; a second run changes nothing. Commits nothing.
set -euo pipefail
python3 specs/snakeoil/staging/a75/install.py
python3 ~/.claude/skills/dev-workflow/scripts/model_sync.py --spec-dir specs/snakeoil --write
