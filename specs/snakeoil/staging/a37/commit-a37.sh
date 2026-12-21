#!/usr/bin/env bash
# Commit of amendment A-37 (after install-a37.sh and your approval of the new items).
# Stages the tracked changes below specs/snakeoil plus the two new paths of A-37; nothing else.
set -euo pipefail
cd "$(git -C "$(dirname "$0")" rev-parse --show-toplevel)"
git add -u specs/snakeoil
git add specs/snakeoil/amendment-a37-parent-links.md specs/snakeoil/staging/a37
git commit -m "docs: amendment A-37, parent links of the requirement tree" \
  -m "REQ-WRT-012 to 014 and REQ-CHK-012 refine REQ-STR-041 to 043 and REQ-REF-012; REQ-SWR-063 to 067 re-parented; whole-node marks for REQ-REF-011, 013, 014; decomp-check 0 errors; mirror regenerated."
git log --oneline -1
git status --short
