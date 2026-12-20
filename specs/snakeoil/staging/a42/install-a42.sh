#!/usr/bin/env bash
# Amendment A-42: freeze the 66 requirements that two subgoals of G-MVP share (goal_check GL5).
#  freeze.py adds `- Frozen: G-MVP` to each requirement and a row to the Frozen table of goals/G-MVP/goal.md.
#  Slices (each can be run alone): syn (13), ref (7), srd (38), nodes (8). No argument: all four.
# Run from anywhere in the repository:  bash specs/snakeoil/staging/a42/install-a42.sh [syn|ref|srd|nodes ...]
# Safe to run twice. Regenerates the model mirror, shows goal_check. Commits nothing.
set -euo pipefail
cd "$(git -C "$(dirname "$0")" rev-parse --show-toplevel)"
SK="${SKILLS_DIR:-$HOME/.claude/skills}"
python3 specs/snakeoil/staging/a42/freeze.py specs/snakeoil "$@"
echo "--- model_sync --write"
python3 "$SK/dev-workflow/scripts/model_sync.py" --spec-dir specs/snakeoil --write 2>&1 | tail -3
echo "--- goal_check (counts by rule)"
python3 "$SK/dev-workflow/scripts/goal_check.py" --spec-dir specs/snakeoil | grep -o "| GL[0-9]* |" | sort | uniq -c || true
echo "--- changed files"
git diff --stat | tail -1
echo "Next: read 'git diff' (the status lines of the requirements are unchanged), then commit."
