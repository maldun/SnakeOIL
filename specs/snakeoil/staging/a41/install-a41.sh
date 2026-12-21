#!/usr/bin/env bash
# Heading states of the signed amendments A-29 to A-40 in implementation-log.md: `proposed` -> `approved`.
#  headings-a41.patch changes the 12 headings to the form `(approved <date of Date:>, drafted <old date>)`;
#  the state word is the owner's to change, so the owner runs this. Then spec-form runs (Emacs batch).
# Run from anywhere in the repository:  bash specs/snakeoil/staging/a41/install-a41.sh
# Safe to run twice. Commits nothing.
set -euo pipefail
cd "$(git -C "$(dirname "$0")" rev-parse --show-toplevel)"
P=specs/snakeoil/staging/a41/headings-a41.patch

if git apply --check --reverse "$P" 2>/dev/null; then
  echo "A-41 headings are already changed"
else
  git apply "$P"
  echo "patched implementation-log.md (12 headings)"
fi
echo "--- spec-form (ERROR lines; none expected)"
REQ="${REQUIREMENT_MODE_DIR:-$HOME/prog/Lisp/requirement-mode}"
SPEC_DIR="$PWD/specs/snakeoil" emacs -Q --batch -L "$REQ" --eval '(progn (require (quote requirement-mode)) (require (quote requirement-check)) (require (quote requirement-sign)) (dolist (f (requirement-spec-form-findings (getenv "SPEC_DIR"))) (when (equal (nth 0 f) "ERROR") (princ (format "%s %s %s\n" (nth 0 f) (nth 1 f) (nth 2 f))))))' 2>&1 | grep . || echo "no spec-form errors"
echo "--- changed files"
git diff --stat | tail -2
echo "Next: read 'git diff', then commit."
