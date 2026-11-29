#!/usr/bin/env bash
# Adds TC-SRD-086 to the "Applies to:" lines of TR-SL8-002 and TR-SL8-005 in the protected test-requirements.md.
# Run from the repository root:  bash specs/snakeoil/staging/slice8/patch-test-requirements-addendum.sh
# Safe to run twice; a backup is written next to the file.
set -euo pipefail
TR=specs/snakeoil/test-requirements.md
[ -f "$TR" ] || { echo "run from the repository root" >&2; exit 2; }
cp "$TR" "$TR.bak-before-addendum8"
python3 - "$TR" <<'PY'
import re, sys
path = sys.argv[1]
text = open(path, encoding="utf-8").read()
for tr in ("TR-SL8-002", "TR-SL8-005"):
    pattern = re.compile(r"(### %s .*?\n- Applies to: )([^\n]*)" % tr, re.S)
    m = pattern.search(text)
    if not m:
        sys.exit(f"{tr} not found; nothing changed")
    if "TC-SRD-086" in m.group(2):
        continue
    text = text[:m.start(2)] + m.group(2) + ", TC-SRD-086" + text[m.end(2):]
open(path, "w", encoding="utf-8").write(text)
print("patched", path)
PY
echo "done. Check: git diff $TR ; then delete $TR.bak-before-addendum8 and commit."
