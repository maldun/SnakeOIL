#!/usr/bin/env bash
# A-26 (F-1): the large acceptance step fails when a check is skipped.
# Run by maldun from the repository root; a second run changes nothing.
set -euo pipefail
sed -i 's#cmd: ".venv/bin/pytest tests/acceptance -q -m large", needs: \[accept\]#cmd: ".venv/bin/python tools/no_skips.py tests/acceptance -q -m large", needs: [accept]#' stages.yaml
grep -n "accept-pilot" stages.yaml
