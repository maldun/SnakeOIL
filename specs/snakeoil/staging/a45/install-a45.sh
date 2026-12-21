#!/usr/bin/env bash
# Amendment A-45: the licence of the files is checked (REQ-REP-005, TC-REP-005).
#  1. requirements.md: REQ-REP-005 (group 8 row, block, matrix row), status Draft.
#  2. test-spec.md: TC-REP-005 (table row and section).
#  3. test-requirements.md: TR-A45-001 (protected).
#  4. tests/acceptance/devenv/test_licence_a45.py (protected): red until the files carry the line.
#  5. architecture.sysml: satisfy link of REQ-REP-005 by the system.
#  6. model_sync --write.
# Run from the repository root:  bash specs/snakeoil/staging/a45/install-a45.sh
# Safe to run twice.
set -euo pipefail
S=specs/snakeoil/staging/a45
SK="${SKILLS_DIR:-$HOME/.claude/skills}"
[ -f "$S/tests/test_licence_a45.py" ] && [ -f specs/snakeoil/requirements.md ] || { echo "run from the repository root" >&2; exit 2; }

python3 - "$S" <<'PY'
import re, sys
S = sys.argv[1]
SP = "specs/snakeoil/"

def load(p):
    return open(p, encoding="utf-8").read()

def save(p, t):
    open(p, "w", encoding="utf-8").write(t)

def once(t, old, new, what):
    if t.count(old) != 1:
        sys.exit(f"{what}: anchor not found exactly once; nothing changed in this file")
    return t.replace(old, new)

req = load(SP + "requirements.md")
if "### REQ-REP-005" not in req:
    req = once(req, "REQ-REP-003, REQ-REP-004 |", "REQ-REP-003, REQ-REP-004, REQ-REP-005 |", "group row")
    block = """### REQ-REP-005 – Licence of the files
- Level: top   Subject: SnakeOILSystem
- Group: Reproducibility and environment
- Text: The SnakeOILSystem shall carry the licence MPL-2.0: the file `LICENSE` holds its text, `pyproject.toml` and the README name it, and every Python, example, tool and Java file of `src/`, `examples/` and `tools/` names it in its first lines with the identifier `SPDX-License-Identifier: MPL-2.0`.
- Rationale: HR-003, DEP-9; the licence was changed from LGPL-3.0-or-later to MPL-2.0 on 2026-12-15 (`relicense-mpl2.md`), and nothing checked that every file followed.
- Parent: HR-003
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Verified by: TC-REP-005
- Status: Draft
- History: A-45 proposed 2026-12-20

"""
    req = once(req, "### REQ-REF-001 – Run the pilot", block + "### REQ-REF-001 – Run the pilot", "block")
    req = once(req, "| REQ-REP-004 | top | HR-004 | SnakeOILSystem | – | – | TC-REP-004 | Draft |\n",
               "| REQ-REP-004 | top | HR-004 | SnakeOILSystem | – | – | TC-REP-004 | Draft |\n"
               "| REQ-REP-005 | top | HR-003 | SnakeOILSystem | – | – | TC-REP-005 | Draft |\n", "matrix row")
    save(SP + "requirements.md", req)
    print("patched requirements.md")

ts = load(SP + "test-spec.md")
if "TC-REP-005" not in ts:
    row_old = [l for l in ts.split("\n") if l.startswith("| TC-REP-004 |")]
    if len(row_old) != 1:
        sys.exit("TC-REP-004 row not found; nothing changed in test-spec.md")
    row_new = ("| TC-REP-005 | REQ-REP-005 | unit | 0 | the files of `src/`, `examples/` and `tools/`, `LICENSE`, `pyproject.toml` and the README, and three small files made by the check | every file names MPL-2.0 in its first lines; the scan reports the file without the line and the file with another identifier; `LICENSE` is the MPL-2.0 text and the project and README name it | exact (stage 0) |")
    ts = ts.replace(row_old[0], row_old[0] + "\n" + row_new, 1)
    sec = """### TC-REP-005 – The licence of the files
- Verifies: REQ-REP-005
- Given: the files of `src/`, `examples/` and `tools/`, `LICENSE`, `pyproject.toml` and the README
- When: the first lines of each file are read
- Then: every file names `SPDX-License-Identifier: MPL-2.0`
- And: a scan of one file with the line, one with `LGPL-3.0-or-later` and one without any reports the last two
- And: `LICENSE` is the MPL-2.0 text, `pyproject.toml` and the README name MPL-2.0, and no `COPYING` file is left

"""
    ts = once(ts, "### TC-REF-001 – A file is checked and the verdict reported", sec + "### TC-REF-001 – A file is checked and the verdict reported", "section")
    save(SP + "test-spec.md", ts)
    print("patched test-spec.md")

tr = load(SP + "test-requirements.md")
if "TR-A45-001" in tr:
    print("TR-A45 is already in test-requirements.md")
else:
    group = re.compile(r"^(\| \d+ \| Known answers \| [^|]* \| )([^|]*?)( \|)$", re.M)
    if not group.search(tr):
        sys.exit("Groups row 'Known answers' not found; nothing changed in test-requirements.md")
    tr = group.sub(lambda m: f"{m[1]}{m[2]}, TR-A45-001{m[3]}", tr, count=1)
    block = load(S + "/test-requirements-a45.txt").strip("\n")
    save(SP + "test-requirements.md", tr.rstrip("\n") + "\n\n" + block + "\n")
    print("patched test-requirements.md")
PY

DEST=tests/acceptance/devenv/test_licence_a45.py
if [ -f "$DEST" ] && ! cmp -s "$S/tests/test_licence_a45.py" "$DEST"; then
  echo "$DEST exists and differs; nothing changed there" >&2; exit 1
fi
cp "$S/tests/test_licence_a45.py" "$DEST"
python3 - <<'PY'
P = "specs/snakeoil/architecture.sysml"
t = open(P, encoding="utf-8").read()
if "reqRep005" in t:
    print("architecture.sysml already has reqRep005")
else:
    a = "    satisfy reqRep004 by system.devEnvironment;\n"
    if t.count(a) != 1:
        raise SystemExit("anchor of reqRep004 not found; architecture.sysml unchanged")
    t = t.replace(a, a + "    requirement reqRep005 : Spec_snakeoil::requirements::ReqRep005;\n    satisfy reqRep005 by system;\n")
    open(P, "w", encoding="utf-8").write(t)
    print("patched architecture.sysml")
PY
echo "--- model_sync --write"
python3 "$SK/dev-workflow/scripts/model_sync.py" --spec-dir specs/snakeoil --write | tail -3
echo "installed; the new check fails until the files named in the log entry carry the identifier"
