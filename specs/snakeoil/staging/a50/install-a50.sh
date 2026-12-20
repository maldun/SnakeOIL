#!/usr/bin/env bash
# A-50: the goal records of G-MVP describe the work as it was done (M-4).
# Edits the Status and Phases of G-MVP.CORPUS, G-MVP.SNAKE, G-MVP.CORE and G-MVP, and the names in the
# Agreement table of G-MVP (signed fields: this is why the owner runs it). Not touched: `Accepted by`.
# Run from anywhere in the repository:  bash specs/snakeoil/staging/a50/install-a50.sh
# Safe to run twice. Commits nothing.
set -euo pipefail
cd "$(git -C "$(dirname "$0")" rev-parse --show-toplevel)"
python3 specs/snakeoil/staging/a50/goal-records.py specs/snakeoil/goals
echo "--- model_sync"
python3 "$HOME/.claude/skills/dev-workflow/scripts/model_sync.py" --spec-dir specs/snakeoil | tail -1
echo "--- goal_check (GL1, GL10, GL11 expected; anything else is new)"
python3 "$HOME/.claude/skills/dev-workflow/scripts/goal_check.py" --spec-dir specs/snakeoil 2>&1 | grep "^| \(ERROR\|WARN\)" | cut -c1-120 || true
echo "--- spec-form (ERROR lines; none expected)"
REQ="${REQUIREMENT_MODE_DIR:-$HOME/prog/Lisp/requirement-mode}"
SPEC_DIR="$PWD/specs/snakeoil" emacs -Q --batch -L "$REQ" --eval '(progn (require (quote requirement-mode)) (require (quote requirement-check)) (require (quote requirement-sign)) (dolist (f (requirement-spec-form-findings (getenv "SPEC_DIR"))) (when (equal (nth 0 f) "ERROR") (princ (format "%s %s %s\n" (nth 0 f) (nth 1 f) (nth 2 f))))))' 2>&1 | grep . || echo "no spec-form errors"
echo "--- changed files"
git diff --stat -- specs/snakeoil/goals | tail -5
echo "Next: read 'git diff specs/snakeoil/goals', then commit those four files by path."
