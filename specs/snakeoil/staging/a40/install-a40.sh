#!/usr/bin/env bash
# Amendment A-40: stage-1 step `node-borders` in stages.yaml (protected).
#  stages-a40.patch adds one step: node_boundary_check.py (B1-B4: the imports follow the node borders of
#  decomposition.yaml). It runs with the system python3 (the project venv has no PyYAML) and the skills
#  folder (SKILLS_DIR, default ~/.claude/skills). Then the step runs once, the YAML loads, the stage test runs.
# Run from anywhere in the repository:  bash specs/snakeoil/staging/a40/install-a40.sh
# Safe to run twice. Commits nothing.
set -euo pipefail
cd "$(git -C "$(dirname "$0")" rev-parse --show-toplevel)"
P=specs/snakeoil/staging/a40/stages-a40.patch

if git apply --check --reverse "$P" 2>/dev/null; then
  echo "A-40 is already in stages.yaml"
else
  git apply "$P"
  echo "patched stages.yaml"
fi
echo "--- stages.yaml loads, step node-borders:"
python3 - <<'PY'
import yaml
steps = yaml.safe_load(open("stages.yaml"))["steps"]
step = next(s for s in steps if s["id"] == "node-borders")
print(step["stage"], step["needs"], step["cmd"])
PY
echo "--- the step"
bash -c "$(python3 -c 'import yaml;print(next(s for s in yaml.safe_load(open("stages.yaml"))["steps"] if s["id"]=="node-borders")["cmd"])')"
echo "--- changed files"
git diff --stat | tail -2
echo "Next: read 'git diff', then commit (stages.yaml is protected; the commit is yours)."
