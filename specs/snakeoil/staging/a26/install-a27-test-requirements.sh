#!/usr/bin/env bash
# A-27: the new checks join the A-24 test requirements.
# Run by maldun from the repository root; a second run changes nothing.
set -euo pipefail
f=specs/snakeoil/test-requirements.md
python3 - "$f" <<'PY'
import sys
p=sys.argv[1]; s=open(p).read()
old="TC-RQR-036, TC-SRD-125, TC-SRD-126, TC-SRD-127, TC-TRN-011"
new="TC-RQR-036, TC-RQR-037, TC-SRD-125, TC-SRD-126, TC-SRD-127, TC-SRD-128, TC-SRD-129, TC-SRD-130, TC-TRN-011"
if "TC-SRD-130" not in s:
    assert s.count(old)==2
    s=s.replace(old,new)
open(p,'w').write(s)
PY
grep -n "TC-SRD-130" "$f" | cut -c1-80
