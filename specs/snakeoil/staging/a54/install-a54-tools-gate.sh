#!/usr/bin/env bash
# Amendment A-54, step 3c: `tools/` is under the complexity gate too (tools/model_graph.py is split).
# stages.yaml (protected): the step `complexity` also covers `tools`.
# Run from the repository root:  bash specs/snakeoil/staging/a54/install-a54-tools-gate.sh
# Safe to run twice. Commits nothing.
set -euo pipefail
Y=stages.yaml
[ -f "$Y" ] || { echo "run from the repository root" >&2; exit 2; }
if grep -q 'complexipy src tools ' "$Y"; then
  echo "stages.yaml already covers tools"
else
  grep -q 'complexipy src --max-complexity-allowed 8' "$Y" || { echo "step complexity not found; nothing changed" >&2; exit 2; }
  sed -i 's#complexipy src --max-complexity-allowed 8#complexipy src tools --max-complexity-allowed 8#' "$Y"
  echo "stages.yaml: complexity covers src and tools"
fi
.venv/bin/complexipy src tools --max-complexity-allowed 8 --failed --plain | tail -2
git diff --stat -- "$Y" | tail -1
echo "Next: read 'git diff', then commit."
