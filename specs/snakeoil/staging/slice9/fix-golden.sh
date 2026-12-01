#!/usr/bin/env bash
# Correction of the installed golden file: the writer writes an empty part definition as
# `part def X {` and `}` (as in every other golden), the first version had `part def X;`.
# The corrected file was accepted by the real pilot. Run from the repository root.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
install -m 644 "$HERE/golden/corpus_derivation.sysml" tests/helpers/golden/corpus_derivation.sysml
echo "corrected tests/helpers/golden/corpus_derivation.sysml"
