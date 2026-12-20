#!/usr/bin/env bash
# Amendment A-25: the attribute forms of the class marks (`@snakeoil.private` ...) are accepted.
#  1. New protected check: tests/acceptance/reader/test_read_structure_a25.py (TC-SRD-124)
#  2. One approved check changes (patch_tc_srd_114.py): the case "attribute form" of
#     TC-SRD-114 uses `@typing.private` instead of `@snakeoil.private`.
#  3. test-requirements.md: TR-A25-001, TR-A25-002 appended and listed in the Groups table.
# Run from the repository root:  bash specs/snakeoil/staging/a25/install-a25.sh
# Safe to run twice.
set -euo pipefail
S=specs/snakeoil/staging/a25
TR=specs/snakeoil/test-requirements.md
NEW=tests/acceptance/reader/test_read_structure_a25.py
[ -f "$S/tests/acceptance/reader/test_read_structure_a25.py" ] && [ -f "$TR" ] \
    || { echo "run from the repository root" >&2; exit 2; }

# check everything first; stop without changing anything if a file is not as expected
[ ! -e "$NEW" ] || cmp -s "$S/$NEW" "$NEW" || { echo "$NEW exists and differs; nothing changed" >&2; exit 1; }
python3 "$S/patch_tc_srd_114.py" --check >/dev/null

python3 - "$TR" "specs/snakeoil/history/test-requirements-a25.txt" <<'PY'
import re, sys
tr_path, block_path = sys.argv[1:3]
text = open(tr_path, encoding="utf-8").read()
if "TR-A25-001" in text:
    print("TR-A25 is already in", tr_path)
    raise SystemExit(0)
for group, item in {"Isolation": "TR-A25-001", "Known answers": "TR-A25-002"}.items():
    pattern = re.compile(r"^(\| \d+ \| " + re.escape(group) + r" \| [^|]* \| )([^|]*?)( \|)$", re.M)
    if not pattern.search(text):
        sys.exit(f"Groups row '{group}' not found in {tr_path}; nothing changed")
    text = pattern.sub(lambda m: f"{m[1]}{m[2]}, {item}{m[3]}", text, count=1)
block = open(block_path, encoding="utf-8").read().strip("\n")
open(tr_path, "w", encoding="utf-8").write(text.rstrip("\n") + "\n\n" + block + "\n")
print("patched", tr_path)
PY

echo "== TC-SRD-114: change to an approved check (review) =="
python3 "$S/patch_tc_srd_114.py"
install -D -m 644 "$S/$NEW" "$NEW"

echo "done. Check: git status --short tests specs/snakeoil/test-requirements.md"
echo "Expected: .venv/bin/pytest -q  -> 8 failed (new A-25 checks), 833 passed"
echo "Then regenerate the mirrors (dev-workflow/scripts/model_sync.py --spec-dir specs/snakeoil --write)."
echo "Then commit (e.g. 'plan: amend A-25, attribute forms of class marks (red checks)') and tag plan-baseline-a25."
