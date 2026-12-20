#!/usr/bin/env bash
# Amendment A-32: a member must not hide a name used inside its body (A-29 findings H-1, M-1),
# and checks for behaviour of A-29 that no check saw (M-2).
#  1. New checks: TC-SWR-074 to 080.
#  2. test-requirements.md: TR-A32-001, TR-A32-002 appended and listed in the Groups table.
# Run from the repository root:  bash specs/snakeoil/staging/a32/install-a32.sh
# Safe to run twice.
set -euo pipefail
S=specs/snakeoil/staging/a32
TR=specs/snakeoil/test-requirements.md
[ -d "$S/tests" ] && [ -f "$TR" ] || { echo "run from the repository root" >&2; exit 2; }

# check everything first; stop without changing anything if a file is not as expected
while IFS= read -r f; do
    t="${f#$S/}"
    [ ! -e "$t" ] || cmp -s "$f" "$t" || { echo "$t exists and differs; nothing changed" >&2; exit 1; }
done < <(find "$S/tests" -name '*.py' | sort)

python3 - "$TR" "specs/snakeoil/history/test-requirements-a32.txt" <<'PY'
import re, sys
tr_path, block_path = sys.argv[1:3]
text = open(tr_path, encoding="utf-8").read()
if "TR-A32-001" in text:
    print("TR-A32 is already in", tr_path)
    raise SystemExit(0)
for group, item in {"Isolation": "TR-A32-001", "Known answers": "TR-A32-002"}.items():
    pattern = re.compile(r"^(\| \d+ \| " + re.escape(group) + r" \| [^|]* \| )([^|]*?)( \|)$", re.M)
    if not pattern.search(text):
        sys.exit(f"Groups row '{group}' not found in {tr_path}; nothing changed")
    text = pattern.sub(lambda m: f"{m[1]}{m[2]}, {item}{m[3]}", text, count=1)
block = open(block_path, encoding="utf-8").read().strip("\n")
open(tr_path, "w", encoding="utf-8").write(text.rstrip("\n") + "\n\n" + block + "\n")
print("patched", tr_path)
PY

while IFS= read -r f; do
    install -D -m 644 "$f" "${f#$S/}"
done < <(find "$S/tests" -name '*.py' | sort)
echo "installed; TC-SWR-074 and 075 are expected to fail until A-32 is implemented"
