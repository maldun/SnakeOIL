#!/usr/bin/env bash
# H-2 of verification-report-g-mvp-3.md: no stage ran `tests/unit`, although some
# requirements are checked only there. Adds two steps to stages.yaml: `unit` (stage 1) and
# `unit-pilot` (stage 3, the large unit check; a skipped check fails it).
# Run by maldun from the repository root; a second run changes nothing.
set -euo pipefail
if grep -q 'id: unit,' stages.yaml; then echo "already installed"; exit 0; fi
grep -q 'id: accept,' stages.yaml || { echo "stages.yaml: step 'accept' not found" >&2; exit 1; }
sed -i '/id: accept,/i\
  - {id: unit,     stage: 1, cmd: ".venv/bin/pytest tests/unit -q", needs: []}\
  - {id: unit-pilot, stage: 3, cmd: ".venv/bin/python tools/no_skips.py tests/unit -q -m large", needs: [unit]}' stages.yaml
grep -nE 'id: unit' stages.yaml
