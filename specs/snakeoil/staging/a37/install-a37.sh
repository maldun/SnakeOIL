#!/usr/bin/env bash
# Amendment A-37: parent links of the requirements (decomp-check M-errors of the requirement tree).
#  1. decomposition.yaml: the whole-node requirements REQ-REF-011, REQ-REF-013 and REQ-REF-014 are
#     decided by the integration step of N-3 in N-0 (step_06), as REQ-REF-010 is.
#  2. model_sync --write (mirror of the new requirements), then the checks and the changed files.
# Run from anywhere in the repository:  bash specs/snakeoil/staging/a37/install-a37.sh
# Safe to run twice. Commits nothing.
set -euo pipefail
cd "$(git -C "$(dirname "$0")" rev-parse --show-toplevel)"
SK="${SKILLS_DIR:-$HOME/.claude/skills}"
REC=specs/snakeoil/decomposition.yaml

python3 - "$REC" <<'PY'
import sys
path = sys.argv[1]
text = open(path, encoding="utf-8").read()
old = "REQ-TRN-003, REQ-REF-004, REQ-REF-010]"
new = "REQ-TRN-003, REQ-REF-004, REQ-REF-010, REQ-REF-011, REQ-REF-013, REQ-REF-014]"
if "REQ-REF-011" in text.split("test: tests/integration/N-0/step_06")[1].split("reason:")[0]:
    print("A-37 is already in", path)
    raise SystemExit(0)
if text.count(old) != 1:
    sys.exit("decides list of step_06 not as expected; nothing changed")
open(path, "w", encoding="utf-8").write(text.replace(old, new, 1))
print("patched", path)
PY

python3 "$SK/dev-workflow/scripts/model_sync.py" --spec-dir specs/snakeoil --write | tail -3

echo "--- decomp_check (errors)"
python3 "$SK/decomposition/scripts/decomp_check.py" --record "$REC" --root . | grep -E "^ERROR|error\(s\)" || true
echo "--- trace_check"
python3 "$SK/dev-workflow/scripts/trace_check.py" --spec-dir specs/snakeoil --tests-dir tests --src-dir src | grep -E "ERROR|error\(s\)" || true
echo "--- changed files"
git diff --stat | tail -12
echo "Next: read 'git diff', then commit (decomposition.yaml is protected; the commit is yours)."
