#!/usr/bin/env bash
# Amendment A-20: checks for the findings of the slice 8 verification (F-1 to F-4, F-6, F-10).
#  1. New protected checks (red until the fixes are made, except the F-6 mutant killers):
#     tests/acceptance/reader/test_read_structure_a20.py  TC-SRD-087..098
#     tests/acceptance/writer/test_write_structure_a20.py TC-SWR-058, TC-SWR-059 (green: pin the writer)
#  2. F-10: the two ruff findings in protected slice 8 tests (RUF015, I001), no change of behavior.
#  3. test-requirements.md: the new TC ids in the Applies-to lines of TR-SL8-002, 003 and 005.
# Run from the repository root:  bash specs/snakeoil/staging/a20/install-a20.sh
set -euo pipefail
S=specs/snakeoil/staging/a20
[ -d "$S/tests" ] && [ -d tests/acceptance ] || { echo "run from the repository root" >&2; exit 2; }

echo "== F-10: changes to the two slice 8 test files (review) =="
diff tests/acceptance/reader/test_read_structure_slice8.py "$S/tests/acceptance/reader/test_read_structure_slice8.py" || true
diff tests/acceptance/writer/test_write_structure_slice8.py "$S/tests/acceptance/writer/test_write_structure_slice8.py" || true

install -m 644 "$S"/tests/acceptance/reader/test_read_structure_a20.py "$S"/tests/acceptance/reader/test_read_structure_slice8.py tests/acceptance/reader/
install -m 644 "$S"/tests/acceptance/writer/test_write_structure_a20.py "$S"/tests/acceptance/writer/test_write_structure_slice8.py tests/acceptance/writer/

python3 - <<'PY'
path = "specs/snakeoil/test-requirements.md"
text = open(path, encoding="utf-8").read()
reader = ", ".join(f"TC-SRD-{n:03d}" for n in range(87, 99))
writer = "TC-SWR-058, TC-SWR-059"
patches = [
    ("TR-SL8-002", "TC-RDR-015, TC-SRD-086\n", f"TC-RDR-015, TC-SRD-086, {reader}\n"),
    ("TR-SL8-003", "TC-TRN-008, TC-WRT-010\n", f"TC-TRN-008, TC-WRT-010, {writer}\n"),
    ("TR-SL8-005", "TC-SWR-057, TC-SRD-086\n", f"TC-SWR-057, TC-SRD-086, {reader}, {writer}\n"),
]
for item, old, new in patches:
    start = text.index(f"### {item} ")
    line_start = text.index("- Applies to: ", start)
    line_end = text.index("\n", line_start) + 1
    line = text[line_start:line_end]
    if "TC-SRD-087" in line or "TC-SWR-058" in line:
        continue  # already patched
    if not line.endswith(old):
        raise SystemExit(f"{item}: Applies-to line not as expected; nothing changed there")
    text = text[:line_start] + line[: -len(old)] + new + text[line_end:]
open(path, "w", encoding="utf-8").write(text)
PY

echo "done. Check: git diff --stat tests specs/snakeoil/test-requirements.md"
echo "Expected: PYTHONPATH=src .venv/bin/python -m pytest -q  -> 9 failed (TC-SRD-087, 088, 089, 090, 091, 095, 096, 097, 098), the rest passed"
echo "Then commit (e.g. 'test: A-20 checks installed') and tag plan-baseline-a20."
