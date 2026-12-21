#!/usr/bin/env bash
# Amendment A-18 (REQ-SYN-035): documentation by docstring changes the expected output of earlier slices.
# Installs the nine changed golden texts, adds the documentation to the hand-made models of the
# protected writer tests and mocks, and extends the field lists of the two contract checks (IF-002 v6).
# Run from the repository root:  bash specs/snakeoil/staging/slice8/amend/install-docs-amendment.sh
# Stops before changing anything if a file is missing; the old files are copied to tests/.amend-backup-slice8.
set -euo pipefail
A=specs/snakeoil/staging/slice8/amend
[ -d "$A/golden" ] && [ -d tests/helpers/golden ] || { echo "run from the repository root" >&2; exit 2; }
if [ -d tests/.amend-backup-slice8 ]; then echo "amendment already installed (tests/.amend-backup-slice8 exists)"; exit 0; fi
mkdir -p tests/.amend-backup-slice8
cp -r tests/helpers tests/acceptance tests/.amend-backup-slice8/
cp "$A"/golden/*.sysml tests/helpers/golden/
python3 "$A/patch_tests.py"
python3 - <<'PY'
import sys
def sub(path, old, new):
    text = open(path, encoding="utf-8").read()
    if text.count(old) != 1:
        sys.exit(f"{path}: expected exactly one {old!r}; stopped")
    open(path, "w", encoding="utf-8").write(text.replace(old, new))
p4 = "tests/acceptance/contract/test_if_002_slice4.py"
sub(p4, 'field_names(AttributeType) == ["name", "line", "members"]',
    'field_names(AttributeType) == ["name", "line", "members", "doc", "visibility"]')
sub(p4, 'field_names(PortDefinition) == ["name", "features", "line"]',
    'field_names(PortDefinition) == ["name", "features", "line", "doc", "visibility"]')
p7 = "tests/acceptance/contract/test_if_002_slice7.py"
sub(p7, '        "abstract",\n        "general_types",\n    ]', '        "abstract",\n        "general_types",\n        "doc",\n        "visibility",\n    ]')
sub(p7, 'field_names(AttributeType) == ["name", "line", "members"]',
    'field_names(AttributeType) == ["name", "line", "members", "doc", "visibility"]')
PY
.venv/bin/ruff format -q tests/acceptance/contract/test_if_002_slice4.py tests/acceptance/contract/test_if_002_slice7.py || true
echo "done. Check:  git diff --stat tests   (the golden files differ by added doc blocks only, TR-SL8-006)"
echo "The changed checks are red until slice 8 (T-40, T-41) is implemented; the old files are in tests/.amend-backup-slice8 (delete after the check, do not commit it)."
