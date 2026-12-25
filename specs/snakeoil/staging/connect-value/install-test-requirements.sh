#!/usr/bin/env bash
# G-CONNECT.VALUE: add the test requirements TR-CON-001 to 011. Run from the repository root.
set -euo pipefail
git apply specs/snakeoil/staging/connect-value/test-requirements.patch
echo "installed: TR-CON-001 to TR-CON-011"
