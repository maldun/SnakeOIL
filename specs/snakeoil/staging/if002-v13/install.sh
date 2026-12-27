#!/usr/bin/env bash
# IF-002 v13. Run by maldun from the root of the worktree.
set -euo pipefail
python3 specs/snakeoil/staging/if002-v13/install.py
git diff --stat contracts/
