#!/usr/bin/env bash
# Amendment A-19: corrections to protected material found while implementing slice 8 (T-41).
#  1. The goldens lamp_structure and lamp_actions: an attribute definition with documentation is a
#     block (`attribute def Request { doc /* ... */ }`), not `attribute def Request;` (A-18 missed it).
#  2. test_translate_requirements.py: the check counted every `doc` line; it counts the prose lines only.
#  3. test_write_structure_slice8.py (TC-SWR-050, TC-SWR-056): an empty attribute definition is written
#     with a semicolon, and `Car` and `car` are two different names in SysML.
# Run from the repository root:  bash specs/snakeoil/staging/slice8/amend/install-corrections-a19.sh
set -euo pipefail
S=specs/snakeoil/staging/slice8
[ -d "$S/amend/golden2" ] && [ -d tests/helpers/golden ] || { echo "run from the repository root" >&2; exit 2; }
install -m 644 "$S"/amend/golden2/lamp_structure.sysml "$S"/amend/golden2/lamp_actions.sysml tests/helpers/golden/
install -m 644 "$S/tests/acceptance/writer/test_write_structure_slice8.py" tests/acceptance/writer/test_write_structure_slice8.py
python3 - <<'PY'
path = "tests/acceptance/translate/test_translate_requirements.py"
text = open(path, encoding="utf-8").read()
old = 'docs = [line for line in stdout.splitlines() if line.startswith("        doc /*")]'
new = (
    "docs = [\n"
    "        line\n"
    "        for line in stdout.splitlines()\n"
    '        if line.startswith("        doc /*") and "Prose hint" in line\n'
    "    ]"
)
if new in text:
    raise SystemExit(0)
if text.count(old) != 1:
    raise SystemExit("the docs line of TC-RQT-003 was not found exactly once; nothing changed there")
open(path, "w", encoding="utf-8").write(text.replace(old, new))
PY
.venv/bin/ruff format -q tests/acceptance/translate/test_translate_requirements.py || true
echo "done. Check: git diff --stat tests ; then run the suite."
