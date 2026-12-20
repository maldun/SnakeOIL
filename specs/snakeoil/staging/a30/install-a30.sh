#!/usr/bin/env bash
# Amendment A-30: the output keeps the order of the model file.
#  1. Existing checks change (patch_a30_checks.py): TC-SWR-022, 030, 038, 060, 066,
#     TC-SRD-109 and the line numbers of the hand-made lamp model (TC-WRT-006).
#  2. One expected file changes: tests/helpers/golden/corpus_comments.sysml.
#  3. New checks: TC-SWR-072, 073, TC-TRN-013.
#  4. test-requirements.md: TR-A30-001, TR-A30-002 appended and listed in the Groups table.
# Run from the repository root:  bash specs/snakeoil/staging/a30/install-a30.sh
# Safe to run twice.
set -euo pipefail
S=specs/snakeoil/staging/a30
TR=specs/snakeoil/test-requirements.md
G=tests/helpers/golden/corpus_comments.sysml
[ -d "$S/tests" ] && [ -f "$TR" ] && [ -f "$G" ] || { echo "run from the repository root" >&2; exit 2; }

# check everything first; stop without changing anything if a file is not as expected
while IFS= read -r f; do
    t="${f#$S/}"
    [ ! -e "$t" ] || cmp -s "$f" "$t" || { echo "$t exists and differs; nothing changed" >&2; exit 1; }
done < <(find "$S/tests" -name '*.py' | sort)
cmp -s "$G" "$S/golden/corpus_comments.sysml" \
    || [ "$(sha256sum "$G" | cut -c1-64)" = "deb04a8a4f1ef621bff6f35218ce00ab783900f8888093150f8e08d9d1a55fdc" ] \
    || { echo "$G changed since the proposal; nothing changed" >&2; exit 1; }
python3 "$S/patch_a30_checks.py" --check

python3 - "$TR" "specs/snakeoil/history/test-requirements-a30.txt" <<'PY'
import re, sys
tr_path, block_path = sys.argv[1:3]
text = open(tr_path, encoding="utf-8").read()
if "TR-A30-001" in text:
    print("TR-A30 is already in", tr_path)
    raise SystemExit(0)
for group, item in {"Isolation": "TR-A30-001", "Known answers": "TR-A30-002"}.items():
    pattern = re.compile(r"^(\| \d+ \| " + re.escape(group) + r" \| [^|]* \| )([^|]*?)( \|)$", re.M)
    if not pattern.search(text):
        sys.exit(f"Groups row '{group}' not found in {tr_path}; nothing changed")
    text = pattern.sub(lambda m: f"{m[1]}{m[2]}, {item}{m[3]}", text, count=1)
block = open(block_path, encoding="utf-8").read().strip("\n")
open(tr_path, "w", encoding="utf-8").write(text.rstrip("\n") + "\n\n" + block + "\n")
print("patched", tr_path)
PY

python3 "$S/patch_a30_checks.py"
install -m 644 "$S/golden/corpus_comments.sysml" "$G"
while IFS= read -r f; do
    install -D -m 644 "$f" "${f#$S/}"
done < <(find "$S/tests" -name '*.py' | sort)
echo "installed; the changed and new checks are expected to fail until A-30 is implemented"
