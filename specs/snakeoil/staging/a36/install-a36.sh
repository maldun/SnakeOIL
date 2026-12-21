#!/usr/bin/env bash
# Amendment A-36: the findings of verification-report-a35.md.
#  test-requirements.md: new TR-A36-001 (TC-SWR-088, TC-SWR-089), TR-A36-002 (TC-SWR-090),
#  TR-A36-003 (TC-REF-021, TC-REF-022); the text of TR-A35-001 no longer says the check
#  takes its names from the table (finding M-4).
# Run A-35 first:  bash specs/snakeoil/staging/a35/install-a35.sh
# Then, from the repository root:  bash specs/snakeoil/staging/a36/install-a36.sh
# Safe to run twice.
set -euo pipefail
S=specs/snakeoil/staging/a36
TR=specs/snakeoil/test-requirements.md
[ -f "$TR" ] || { echo "run from the repository root" >&2; exit 2; }

python3 - "$TR" "specs/snakeoil/history/test-requirements-a36.txt" <<'PY'
import re, sys
tr_path, block_path = sys.argv[1:3]
text = open(tr_path, encoding="utf-8").read()
if "TR-A36-001" in text:
    print("TR-A36 is already in", tr_path)
    raise SystemExit(0)
if "TR-A35-001" not in text:
    sys.exit("TR-A35-001 not found: run staging/a35/install-a35.sh first; nothing changed")
old = "The check shall use names of `writer/library_features.py` and names the pilot resolves to the package, and require an error for the first and none for the second."
new = "The check shall use names written out in the test, a library feature and names the pilot resolves to the package, and require an error for the first and none for the second."
if old not in text:
    sys.exit("text of TR-A35-001 not as expected; nothing changed")
text = text.replace(old, new, 1)
def add(text, name, items):
    group = re.compile(r"^(\| \d+ \| " + name + r" \| [^|]* \| )([^|]*?)( \|)$", re.M)
    if not group.search(text):
        sys.exit(f"Groups row '{name}' not found; nothing changed")
    return group.sub(lambda m: f"{m[1]}{m[2]}, {items}{m[3]}", text, count=1)
text = add(text, "Known answers", "TR-A36-001")
text = add(text, "Isolation", "TR-A36-002, TR-A36-003")
block = open(block_path, encoding="utf-8").read().strip("\n")
open(tr_path, "w", encoding="utf-8").write(text.rstrip("\n") + "\n\n" + block + "\n")
print("patched", tr_path)
PY
echo "installed"
