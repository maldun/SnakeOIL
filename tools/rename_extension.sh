#!/usr/bin/env bash
# Rename the model file extension everywhere: file names and text.
# Usage: tools/rename_extension.sh OLD NEW [--apply]     (default: dry run)
# Example: tools/rename_extension.sh pyio pyo --apply
# History records stay as they were (CHANGELOG.md, specs/snakeoil/history/).
set -euo pipefail
old=${1:?old extension}
new=${2:?new extension}
apply=${3:-}
cd "$(git rev-parse --show-toplevel)"

skip='^(CHANGELOG\.md|specs/snakeoil/history/|tools/rename_extension\.sh)'

echo "== files to rename"
git ls-files | grep -E "\.${old}\$" | grep -Ev "$skip" || true
# untracked, not ignored (third_party/omg-ports is one of them)
git ls-files --others --exclude-standard | grep -E "\.${old}\$" || true

echo "== text files with matches"
git grep -Il "$old" | grep -Ev "$skip" || true

[ "$apply" = "--apply" ] || { echo "dry run; add --apply to change"; exit 0; }

git grep -Il "$old" | grep -Ev "$skip" | xargs -r sed -i "s/$old/$new/g"
git ls-files | grep -E "\.${old}\$" | grep -Ev "$skip" | while read -r f; do git mv "$f" "${f%.$old}.$new"; done
git ls-files --others --exclude-standard | grep -E "\.${old}\$" | while read -r f; do mv "$f" "${f%.$old}.$new"; done
echo "done; now run the test suite and the requirements check"
