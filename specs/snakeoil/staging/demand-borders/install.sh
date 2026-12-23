#!/usr/bin/env bash
# T-52 of G-BEHAVIOR.DEMAND: adds reader/demand.py to node N-2.2 in the protected decomposition.yaml.
# Run by maldun from the repository root; a second run changes nothing.
set -euo pipefail
python3 specs/snakeoil/staging/demand-borders/install.py
