#!/usr/bin/env bash
# Amendment A-54, step 4: the gates of the code standard in the protected files.
#  1. stages.yaml: four new steps after `types`: pyright, ty, constants, complexity.
#  2. Two protected test files that `ruff format` would change since the rename .pyio -> .pyoil
#     (a line became longer): ruff format on exactly these two files, so that step `format` passes.
# Run from the repository root:  bash specs/snakeoil/staging/a54/install-a54-step4.sh
# Safe to run twice. Commits nothing.
set -euo pipefail
Y=stages.yaml
[ -f "$Y" ] && [ -x .venv/bin/ruff ] || { echo "run from the repository root, with .venv" >&2; exit 2; }
python3 - "$Y" <<'PY'
import sys
path = sys.argv[1]
text = open(path, encoding="utf-8").read()
if "id: pyright" in text:
    print("stages.yaml already has the four steps")
    sys.exit(0)
anchor = '  - {id: types,    stage: 1, cmd: ".venv/bin/mypy src tools", needs: []}\n'
if text.count(anchor) != 1:
    sys.exit("stages.yaml: the line of step `types` was not found exactly once; nothing changed")
new = (
    '  - {id: pyright,  stage: 1, cmd: ".venv/bin/pyright", needs: []}   # pyrightconfig.json: src and tools, standard mode\n'
    '  - {id: ty,       stage: 1, cmd: ".venv/bin/ty check src tools", needs: []}\n'
    '  - {id: constants, stage: 1, cmd: \'python3 "${SKILLS_DIR:-$HOME/.claude/skills}/dev-workflow/scripts/constants_check.py" --src src\', needs: []}   # constants live in constants modules (A-54)\n'
    '  - {id: complexity, stage: 1, cmd: ".venv/bin/complexipy src --max-complexity-allowed 8 --failed --plain", needs: []}   # cognitive complexity 8 (ruff C901 limit 8 is in ruff.toml)\n'
)
open(path, "w", encoding="utf-8").write(text.replace(anchor, anchor + new))
print("stages.yaml: pyright, ty, constants, complexity added")
PY
.venv/bin/ruff format tests/acceptance/contract/test_if_002_structure_model.py tests/integration/N-0/step_06/test_tc_int_007.py
.venv/bin/ruff format --check src tools tests | tail -1
echo "--- the four new steps"
python3 ~/.claude/skills/dev-workflow/scripts/run_stages.py --stages "$Y" --only 1 --keep-going 2>&1 | grep -E "^stage" || true
echo "Next: read 'git diff', then commit."
