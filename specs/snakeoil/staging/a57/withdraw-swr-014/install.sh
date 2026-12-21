#!/usr/bin/env bash
# REQ-SWR-014 is withdrawn (superseded by REQ-SWR-007): its check TC-SWR-014 now carries the marker of REQ-SWR-007
# (protected check tests/acceptance/writer/test_names.py). Run from the repository root; safe to run twice.
set -euo pipefail
P=specs/snakeoil/staging/a57/withdraw-swr-014/tests-withdraw.patch
[ -f "$P" ] || { echo "run from the repository root" >&2; exit 2; }
if git apply --check --reverse "$P" 2>/dev/null; then echo "already applied"; else git apply "$P"; echo "applied"; fi
