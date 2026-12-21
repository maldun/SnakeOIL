#!/usr/bin/env bash
# Amendment A-22: findings F-1 and F-2 of the verification of G-MVP.
#  1. New protected checks:
#     tests/acceptance/reader/test_read_structure_a22.py  TC-SRD-113 (class without a base: error)
#     tests/acceptance/translate/test_translate_a22.py    TC-TRN-010
#     tests/acceptance/reference/test_omg_ports.py        TC-REF-010 (large; ports in third_party/omg-ports/)
#  2. tests/acceptance/writer/test_names.py: five more names for TC-SWR-014
#     (an underscore between two digits is kept).
#  3. Two approved checks used a class without a base as scaffolding; changed, same intent:
#     tests/acceptance/reader/test_read_requirements.py   TC-RQR-001 reads `class Plain` without
#                                                         asserting that the structure has no problem
#     tests/acceptance/reader/test_requirement_a06.py     TC-RQR-022 `class Outer:` -> `class Outer(Part):`
#  4. test-requirements.md: TR-A22-001, TR-A22-002 appended and listed in the Groups table.
# Run from the repository root:  bash specs/snakeoil/staging/a22/install-a22.sh
# Safe to run twice.
set -euo pipefail
S=specs/snakeoil/staging/a22
TR=specs/snakeoil/test-requirements.md
[ -d "$S/tests" ] && [ -d tests/acceptance ] && [ -f "$TR" ] || { echo "run from the repository root" >&2; exit 2; }

# test-requirements first: it stops without changing anything if the file is not as expected
python3 - "$TR" "specs/snakeoil/history/test-requirements-a22.txt" <<'PY'
import re, sys
tr_path, block_path = sys.argv[1:3]
text = open(tr_path, encoding="utf-8").read()
if "TR-A22-001" in text:
    print("TR-A22 is already in", tr_path)
    raise SystemExit(0)
for group, item in {"Reference data": "TR-A22-001", "Isolation": "TR-A22-002"}.items():
    pattern = re.compile(r"^(\| \d+ \| " + re.escape(group) + r" \| [^|]* \| )([^|]*?)( \|)$", re.M)
    if not pattern.search(text):
        sys.exit(f"Groups row '{group}' not found in {tr_path}; nothing changed")
    text = pattern.sub(lambda m: f"{m[1]}{m[2]}, {item}{m[3]}", text, count=1)
block = open(block_path, encoding="utf-8").read().strip("\n")
open(tr_path, "w", encoding="utf-8").write(text.rstrip("\n") + "\n\n" + block + "\n")
print("patched", tr_path)
PY

echo "== TC-SWR-014: change to the protected name test (review) =="
diff tests/acceptance/writer/test_names.py "$S/tests/acceptance/writer/test_names.py" || true

echo "== TC-RQR-001, TC-RQR-022: changes to approved checks (review) =="
for f in test_read_requirements.py test_requirement_a06.py; do
  diff "tests/acceptance/reader/$f" "$S/tests/acceptance/reader/$f" || true
done

install -m 644 "$S"/tests/acceptance/reader/test_read_requirements.py "$S"/tests/acceptance/reader/test_requirement_a06.py tests/acceptance/reader/
install -m 644 "$S"/tests/acceptance/reader/test_read_structure_a22.py tests/acceptance/reader/
install -m 644 "$S"/tests/acceptance/translate/test_translate_a22.py tests/acceptance/translate/
install -m 644 "$S"/tests/acceptance/reference/test_omg_ports.py tests/acceptance/reference/
install -m 644 "$S"/tests/acceptance/writer/test_names.py tests/acceptance/writer/

for n in package comment documentation part_definition generalization subsetting redefinition requirement_derivation; do
  [ -f "third_party/omg-ports/${n}_example.pyoil" ] || echo "note: third_party/omg-ports/${n}_example.pyoil is missing; its check will be skipped"
done

echo "done. Check: git status --short tests specs/snakeoil/test-requirements.md"
echo "Expected: PYTHONPATH=src .venv/bin/python -m pytest -q  -> 11 failed (TC-SRD-113 x7, TC-TRN-010, TC-SWR-014 x3), 662 passed;
      .venv/bin/python -m pytest -q -m large (needs PYTHONPATH=src) -> 1 failed (TC-REF-010, derivation example), 36 passed"
echo "Then commit (e.g. 'test: A-22 checks installed') and tag plan-baseline-a22."
