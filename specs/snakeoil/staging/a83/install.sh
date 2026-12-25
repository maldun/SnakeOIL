#!/usr/bin/env bash
# A-83: only the feature of an end may be inherited (REQ-SRD-133).
# Run from the repository root, after signing amendment-a83-inherited-features.md.
set -euo pipefail
doc=specs/snakeoil/amendment-a83-inherited-features.md
grep -q '^Approved by: *[^< ]' "$doc" || { echo "not signed: $doc"; exit 1; }
git apply specs/snakeoil/staging/a83/a83.patch
python3 "${SKILLS_DIR:-$HOME/.claude/skills}/dev-workflow/scripts/model_sync.py" --spec-dir specs/snakeoil --write
sed -i 's/^Status: proposed\./Status: approved./; s/ (proposed)$/ (approved)/' "$doc"
node=specs/snakeoil/nodes/N-2-reader/nodes/N-2.1-structure-reader
git commit -m "plan: amend A-83, only the feature of an end may be inherited" \
    "$doc" specs/snakeoil/binding-map.md "$node/requirements.md" "$node/specification.sysml"
