#!/usr/bin/env bash
# Amendment A-35: the findings of verification-report-a34.md.
#  1. test-requirements.md: TC-SWR-086 joins TR-A34-001, TC-REF-019 and 020 join TR-A34-002,
#     new TR-A35-001 for TC-SWR-087 (REQ-SWR-067).
#  2. tests/acceptance/writer/test_write_structure_a34.py: Given/When/Then comments in
#     TC-SWR-084 (finding L-3; test_doc_check reported 8 code lines without them).
# Run from the repository root:  bash specs/snakeoil/staging/a35/install-a35.sh
# Safe to run twice.
set -euo pipefail
S=specs/snakeoil/staging/a35
TR=specs/snakeoil/test-requirements.md
T=tests/acceptance/writer/test_write_structure_a34.py
[ -f "$TR" ] && [ -f "$T" ] || { echo "run from the repository root" >&2; exit 2; }

python3 - "$TR" "specs/snakeoil/history/test-requirements-a35.txt" <<'PY'
import re, sys
tr_path, block_path = sys.argv[1:3]
text = open(tr_path, encoding="utf-8").read()
if "TR-A35-001" in text:
    print("TR-A35 is already in", tr_path)
    raise SystemExit(0)
def applies(text, item, extra):
    pattern = re.compile(r"(### " + item + r" .*?\n- Applies to: )([^\n]*)", re.S)
    if not pattern.search(text):
        sys.exit(f"{item} not found in {tr_path}; nothing changed")
    return pattern.sub(lambda m: f"{m[1]}{m[2]}, {extra}", text, count=1)
text = applies(text, "TR-A34-001", "TC-SWR-086")
text = applies(text, "TR-A34-002", "TC-REF-019, TC-REF-020")
group = re.compile(r"^(\| \d+ \| Known answers \| [^|]* \| )([^|]*?)( \|)$", re.M)
if not group.search(text):
    sys.exit("Groups row 'Known answers' not found; nothing changed")
text = group.sub(lambda m: f"{m[1]}{m[2]}, TR-A35-001{m[3]}", text, count=1)
block = open(block_path, encoding="utf-8").read().strip("\n")
open(tr_path, "w", encoding="utf-8").write(text.rstrip("\n") + "\n\n" + block + "\n")
print("patched", tr_path)
PY

install -D -m 644 "$S/$T" "$T"
echo "installed"
