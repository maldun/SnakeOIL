#!/usr/bin/env bash
# Amendment A-34: the rest of the hidden names, and a comparison that sees place and value
# (findings H-1, H-2, H-3 of verification-report-a30-a32.md).
#  1. New checks: TC-SWR-081 to 085, TC-REF-017, 018.
#  2. test-requirements.md: TR-A34-001, TR-A34-002.
# Run from the repository root:  bash specs/snakeoil/staging/a34/install-a34.sh
# Safe to run twice.
set -euo pipefail
S=specs/snakeoil/staging/a34
TR=specs/snakeoil/test-requirements.md
[ -d "$S/tests" ] && [ -f "$TR" ] || { echo "run from the repository root" >&2; exit 2; }

# check everything first; stop without changing anything if a file is not as expected
while IFS= read -r f; do
    t="${f#$S/}"
    [ ! -e "$t" ] || cmp -s "$f" "$t" || { echo "$t exists and differs; nothing changed" >&2; exit 1; }
done < <(find "$S/tests" -type f | sort)

python3 - "$TR" "specs/snakeoil/history/test-requirements-a34.txt" <<'PY'
import re, sys
tr_path, block_path = sys.argv[1:3]
text = open(tr_path, encoding="utf-8").read()
if "TR-A34-001" in text:
    print("TR-A34 is already in", tr_path)
    raise SystemExit(0)
for group, item in {"Known answers": "TR-A34-001", "Isolation": "TR-A34-002"}.items():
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
done < <(find "$S/tests" -type f | sort)
echo "installed; the new checks are expected to fail until A-34 is implemented"
