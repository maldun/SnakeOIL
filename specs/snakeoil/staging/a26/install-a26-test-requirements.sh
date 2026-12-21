#!/usr/bin/env bash
# A-26: the four new checks join the A-24 test requirements, and TR-A24-003 says
# that the large step fails on a skipped check (F-1).
# Run by maldun from the repository root; a second run changes nothing.
set -euo pipefail
f=specs/snakeoil/test-requirements.md
python3 - "$f" <<'PY'
import sys
p=sys.argv[1]; s=open(p).read()
old="TC-RQR-034, TC-RQR-035, TC-TRN-011"
new="TC-RQR-034, TC-RQR-035, TC-RQR-036, TC-SRD-125, TC-SRD-126, TC-SRD-127, TC-TRN-011"
if "TC-SRD-125" not in s:
    assert s.count(old)==2
    s=s.replace(old,new)
t="shall run every check marked large under tests/acceptance."
if "tools/no_skips.py" not in s:
    assert s.count(t)==1
    s=s.replace(t,"shall run every check marked large under tests/acceptance through tools/no_skips.py, so that a skipped check fails the step (A-26, F-1).")
open(p,'w').write(s)
PY
grep -n "TC-SRD-125\|no_skips" "$f" | cut -c1-120
