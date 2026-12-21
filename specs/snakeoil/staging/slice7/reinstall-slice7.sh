#!/usr/bin/env bash
# Re-installs the corrected red tests of slice 7 and fixes the one pinned line of the v2 contract check.
# Run from the repository root:  bash specs/snakeoil/staging/slice7/reinstall-slice7.sh
# Review first:  diff -r specs/snakeoil/staging/slice7/tests tests   (only *slice7* files differ)
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
[ -f pyproject.toml ] && [ -d tests/acceptance ] || { echo "run from the repository root" >&2; exit 2; }

# 1. all slice 7 test files and golden files (idempotent; the reader file holds the corrected TC-SRD-066)
for f in acceptance/contract/test_if_002_slice7.py acceptance/vocabulary/test_vocabulary_slice7.py \
         acceptance/reader/test_read_structure_slice7.py acceptance/writer/test_write_structure_slice7.py \
         acceptance/translate/test_translate_slice7.py smoke/test_slice7.py; do
  install -m 644 "$HERE/tests/$f" "tests/$f"
done
for g in "$HERE"/golden/*.sysml; do install -m 644 "$g" tests/helpers/golden/"$(basename "$g")"; done

# 2. IF-002 v5 adds `members` to AttributeType: the v2 check pinned [name, line]
F=tests/acceptance/contract/test_if_002_slice4.py
OLD='assert field_names(AttributeType) == ["name", "line"]'
NEW='assert field_names(AttributeType) == ["name", "line", "members"]'
if grep -qF "$OLD" "$F"; then
  sed -i "s/$(printf '%s' "$OLD" | sed 's/[][\\.*^$/]/\\&/g')/$(printf '%s' "$NEW" | sed 's/[&/\\]/\\&/g')/" "$F"
fi
grep -nF "$NEW" "$F" >/dev/null && echo "v2 contract line ok"

echo "done; check:  PYTHONPATH=src .venv/bin/python -m pytest -q tests/acceptance/contract tests/acceptance/reader"
echo "then:  git add -A tests && git commit -m 'test: slice 7 corrections (TC-SRD-066, IF-002 v2 check for v5)'"
