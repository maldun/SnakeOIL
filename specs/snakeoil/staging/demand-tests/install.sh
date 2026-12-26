#!/usr/bin/env bash
# Adds the red tests of G-BEHAVIOR.DEMAND to the protected tests/acceptance.
# Run by maldun from the repository root; a second run changes nothing.
set -euo pipefail
python3 specs/snakeoil/staging/demand-tests/install.py
