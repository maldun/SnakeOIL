#!/usr/bin/env bash
# Amendments A-57 and A-58: names are written as they are; the translator derives no name except the
# `_` of the subject reference (FR-8, REQ-STR-007; M-7 and the hardening before A-55).
#  1. Requirements, test spec, test requirements and architecture (edit_specs.py): 17 requirements of A-57 plus REQ-SWR-015 and REQ-RQR-020,
#     the new REQ-CHK-017 with TC-CHK-017 and TR-A57-001 in N-5, the deviation D-2 removed, D-4 reworded.
#  2. Protected checks (tests-a57.patch): 43 files of tests/acceptance, tests/helpers (golden texts,
#     the fragment mock), the comparison with the originals converts names with tools/model_names.py.
#  3. Files of the product (tree/, not protected, staged so that everything lands together): src/snakeoil
#     (14 files), tools/model_names.py (new), tools/probe_library_features.py, the table
#     src/snakeoil/writer/library_constants.py (re-derived), and 8 files of tests/unit.
#  4. model_sync --write.
# Run from the repository root, after A-57 and A-58 are signed:
#     bash specs/snakeoil/staging/a57/install-a57.sh
# Safe to run twice.
set -euo pipefail
S=specs/snakeoil/staging/a57
SK="${SKILLS_DIR:-$HOME/.claude/skills}"
[ -f "$S/tests-a57.patch" ] && [ -f specs/snakeoil/requirements.md ] || { echo "run from the repository root" >&2; exit 2; }

# 1. the text of the specification ----------------------------------------------------------------
python3 "$S/edit_specs.py"

# 2. protected checks ------------------------------------------------------------------------------
if git apply --check --reverse "$S/tests-a57.patch" 2>/dev/null; then
  echo "the patch of the protected checks is already applied"
else
  git apply "$S/tests-a57.patch"; echo "applied the patch of the protected checks"
fi

# 3. product files ---------------------------------------------------------------------------------
( cd "$S/tree" && find . -type f ! -name '*.pyc' -print0 ) | while IFS= read -r -d '' f; do
  f="${f#./}"
  mkdir -p "$(dirname "$f")"
  cp "$S/tree/$f" "$f"
done
echo "copied the files of the product"

# 4. the model -------------------------------------------------------------------------------------
echo "--- model_sync --write"
python3 "$SK/dev-workflow/scripts/model_sync.py" --spec-dir specs/snakeoil --write | tail -3
echo "installed. Next: all stages (python3 $SK/dev-workflow/scripts/run_stages.py --stages stages.yaml),"
echo "the large checks (pilot) and trace_check."
