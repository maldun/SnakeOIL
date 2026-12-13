#!/usr/bin/env bash
# Stage 0 `format` fails on three protected slice 8 test files. This copies the copies that
# `ruff format` made of them (layout only). Run by maldun from the repository root; a second
# run changes nothing. It stops if a file is no longer the one that was formatted.
set -euo pipefail
here=specs/snakeoil/staging/format-slice8
files=(tests/acceptance/reader/test_read_structure_slice8.py
       tests/acceptance/writer/test_write_structure_slice8.py
       tests/smoke/test_slice8.py)
sha256sum -c --quiet "$here/expected.sha256" >/dev/null 2>&1 || {
  for f in "${files[@]}"; do cmp -s "$here/$f" "$f" || { echo "$f changed since staging" >&2; exit 1; }; done
  echo "already installed"; exit 0; }
for f in "${files[@]}"; do cp "$here/$f" "$f"; done
.venv/bin/ruff format --check src tools tests
