#!/usr/bin/env bash
# Amendments A-35 and A-36 in one go: the protected files, then the follow-up checks.
#  1. staging/a35/install-a35.sh  (test-requirements.md, one acceptance file)
#  2. staging/a36/install-a36.sh  (test-requirements.md)
#  3. model_sync --write          (mirror of the Markdown specification in the model)
#  4. trace_check                 (expect 0 errors; the 32 warnings are older)
#  5. git diff --stat             (what changed; read it with `git diff` before you commit)
# Run from anywhere in the repository:  bash specs/snakeoil/staging/install-a35-a36.sh
# Safe to run twice. Commits nothing.
set -euo pipefail
cd "$(git -C "$(dirname "$0")" rev-parse --show-toplevel)"
SCRIPTS="${DEV_WORKFLOW_SCRIPTS:-$HOME/.claude/skills/dev-workflow/scripts}"

bash specs/snakeoil/staging/a35/install-a35.sh
bash specs/snakeoil/staging/a36/install-a36.sh

python3 "$SCRIPTS/model_sync.py" --spec-dir specs/snakeoil --write

echo "--- trace_check"
set +e
python3 "$SCRIPTS/trace_check.py" --spec-dir specs/snakeoil --tests-dir tests --src-dir src \
    | grep -E "^ERROR|findings|error\(s\)" || echo "no errors"
set -e

echo "--- changed files"
git diff --stat
echo "Next: read 'git diff', then commit (the files are protected; the commit is yours)."
