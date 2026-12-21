#!/usr/bin/env bash
# Amendment A-29: a class marked `@usage` holds the members of a part class.
#  1. New protected checks: test_read_structure_a29.py, test_write_structure_a29.py,
#     test_translate_a29.py (TC-SRD-131 to 133, TC-SWR-069 to 071, TC-TRN-012).
#  2. One existing check changes (patch_tc_srd_111.py): warning becomes error.
#  3. test-requirements.md: TR-A29-001, TR-A29-002 appended and listed in the Groups table.
# Run from the repository root:  bash specs/snakeoil/staging/a29/install-a29.sh
# Safe to run twice.
set -euo pipefail
S=specs/snakeoil/staging/a29
TR=specs/snakeoil/test-requirements.md
[ -d "$S/tests" ] && [ -f "$TR" ] || { echo "run from the repository root" >&2; exit 2; }

# check everything first; stop without changing anything if a file is not as expected
while IFS= read -r f; do
    t="${f#$S/}"
    [ ! -e "$t" ] || cmp -s "$f" "$t" || { echo "$t exists and differs; nothing changed" >&2; exit 1; }
done < <(find "$S/tests" -name '*.py' | sort)
python3 "$S/patch_tc_srd_111.py" --check >/dev/null

python3 - "$TR" "specs/snakeoil/history/test-requirements-a29.txt" <<'PY'
import re, sys
tr_path, block_path = sys.argv[1:3]
text = open(tr_path, encoding="utf-8").read()
if "TR-A29-001" in text:
    print("TR-A29 is already in", tr_path)
    raise SystemExit(0)
for group, item in {"Isolation": "TR-A29-001", "Known answers": "TR-A29-002"}.items():
    pattern = re.compile(r"^(\| \d+ \| " + re.escape(group) + r" \| [^|]* \| )([^|]*?)( \|)$", re.M)
    if not pattern.search(text):
        sys.exit(f"Groups row '{group}' not found in {tr_path}; nothing changed")
    text = pattern.sub(lambda m: f"{m[1]}{m[2]}, {item}{m[3]}", text, count=1)
block = open(block_path, encoding="utf-8").read().strip("\n")
open(tr_path, "w", encoding="utf-8").write(text.rstrip("\n") + "\n\n" + block + "\n")
print("patched", tr_path)
PY

echo "== TC-SRD-111: change to an existing check (review) =="
python3 "$S/patch_tc_srd_111.py"
while IFS= read -r f; do
    install -D -m 644 "$f" "${f#$S/}"
done < <(find "$S/tests" -name '*.py' | sort)
echo "installed; the new checks and TC-SRD-111 are expected to fail until A-29 is implemented"
