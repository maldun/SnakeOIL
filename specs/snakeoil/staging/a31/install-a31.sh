#!/usr/bin/env bash
# Amendment A-31: translations are compared with reference models, by the pilot.
#  1. New checks: TC-REF-011 to 014 in tests/acceptance/reference/.
#  2. Reference files (tests/helpers/references/) and rewrite rules (tests/helpers/omg_rewrites.toml).
#  3. test-requirements.md: TR-A31-001, TR-A31-002.
# Run from the repository root:  bash specs/snakeoil/staging/a31/install-a31.sh
# Safe to run twice.
set -euo pipefail
S=specs/snakeoil/staging/a31
TR=specs/snakeoil/test-requirements.md
[ -d "$S/tests" ] && [ -f "$TR" ] || { echo "run from the repository root" >&2; exit 2; }

# check everything first; stop without changing anything if a file is not as expected
while IFS= read -r f; do
    t="${f#$S/}"
    [ ! -e "$t" ] || cmp -s "$f" "$t" || { echo "$t exists and differs; nothing changed" >&2; exit 1; }
done < <(find "$S/tests" -type f | sort)

python3 - "$TR" "specs/snakeoil/history/test-requirements-a31.txt" <<'PY'
import re, sys
tr_path, block_path = sys.argv[1:3]
text = open(tr_path, encoding="utf-8").read()
if "TR-A31-001" in text:
    print("TR-A31 is already in", tr_path)
    raise SystemExit(0)
for group, item in {"Known answers": "TR-A31-001", "Isolation": "TR-A31-002"}.items():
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
echo "installed; the new checks are expected to fail until tools/model_compare.py exists"
