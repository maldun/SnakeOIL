#!/usr/bin/env bash
# G-CONNECT.LINK: install the red acceptance tests (TC-CON-041 to 069) and their helper.
# Run from the repository root (worktree of the goal). It overwrites nothing that differs.
set -euo pipefail
tree=specs/snakeoil/staging/connect-link/tree
[ -d "$tree" ] || { echo "run from the repository root" >&2; exit 2; }
(cd "$tree" && find tests -type f -name '*.py') | sort | while read -r file; do
    if [ -e "$file" ] && ! cmp -s "$file" "$tree/$file"; then
        echo "refused: $file exists and differs" >&2
        exit 1
    fi
    install -D -m 644 "$tree/$file" "$file"
    echo "installed $file"
done
