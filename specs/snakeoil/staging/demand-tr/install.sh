#!/usr/bin/env bash
# Adds TR-DEM-001 to 005 (test requirements of G-BEHAVIOR.DEMAND) to the protected
# specs/snakeoil/test-requirements.md and regenerates the model mirror.
# Run by maldun from the repository root; a second run changes nothing.
set -euo pipefail
python3 specs/snakeoil/staging/demand-tr/install.py
python3 ~/.claude/skills/dev-workflow/scripts/model_sync.py --spec-dir specs/snakeoil --write
