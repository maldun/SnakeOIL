#!/usr/bin/env bash
# G-CONNECT.VALUE, variant B: add reader/connections.py to the code of node N-2.1.
# Run from the repository root.
set -euo pipefail
git apply specs/snakeoil/staging/connect-value/decomposition.patch
git commit -m "plan: G-CONNECT.VALUE, reader/connections.py in node N-2.1" specs/snakeoil/decomposition.yaml
