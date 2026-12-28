#!/usr/bin/env bash
# G-CONNECT.LINK: install the protected material of the plan (tests, helper, test requirements).
# Run from the repository root (worktree of the goal), then commit by path:
#   git add tests/acceptance/translate/test_link_forms.py tests/acceptance/translate/test_link_problems.py \
#       tests/acceptance/vocabulary/test_link_python.py tests/acceptance/reference/test_link_pilot.py \
#       tests/acceptance/reference/test_link_flashlight.py tests/helpers/link_models.py \
#       specs/snakeoil/test-requirements.md
set -euo pipefail
here=specs/snakeoil/staging/connect-link
[ -d "$here" ] || { echo "run from the repository root" >&2; exit 2; }
bash "$here/install-tests.sh"
bash "$here/install-test-requirements.sh"
