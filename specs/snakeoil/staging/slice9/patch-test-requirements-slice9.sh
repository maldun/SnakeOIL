#!/usr/bin/env bash
# Pastes TR-SL9-001..005 into the protected specs/snakeoil/test-requirements.md:
# adds the five ids to the Groups table (rows Isolation, Known answers, Type check, Stand-in fidelity)
# and appends the six requirements from test-requirements-slice9-proposal.md.
# Run from the repository root:  bash specs/snakeoil/staging/slice9/patch-test-requirements-slice9.sh
# Safe to run twice (it stops if TR-SL9-001 is already there); a backup is written next to the file.
set -euo pipefail
TR=specs/snakeoil/test-requirements.md
PROPOSAL=specs/snakeoil/test-requirements-slice9-proposal.md
[ -f "$TR" ] && [ -f "$PROPOSAL" ] || { echo "run from the repository root" >&2; exit 2; }
if grep -q "TR-SL9-001" "$TR"; then echo "TR-SL9 is already in $TR; nothing to do"; exit 0; fi
cp "$TR" "$TR.bak-before-slice9"
python3 - "$TR" "$PROPOSAL" <<'PY'
import re, sys
tr_path, proposal_path = sys.argv[1:3]
text = open(tr_path, encoding="utf-8").read()
proposal = open(proposal_path, encoding="utf-8").read()

add = {"Isolation": "TR-SL9-005", "Known answers": "TR-SL9-002, TR-SL9-003",
       "Type check": "TR-SL9-004", "Stand-in fidelity": "TR-SL9-001"}
for group, ids in add.items():
    pattern = re.compile(r"^(\| \d+ \| " + re.escape(group) + r" \| [^|]* \| )([^|]*?)( \|)$", re.M)
    if not pattern.search(text):
        sys.exit(f"Groups row '{group}' not found in {tr_path}; nothing changed")
    text = pattern.sub(lambda m: f"{m.group(1)}{m.group(2)}, {ids}{m.group(3)}", text, count=1)

start = proposal.index("### TR-SL9-001")
block = proposal[start:].strip("\n")
text = text.rstrip("\n") + "\n\n" + block + "\n"
open(tr_path, "w", encoding="utf-8").write(text)
print("patched", tr_path)
PY
echo "done. Check:  git diff $TR   then run  python3 ~/.claude/skills/dev-workflow/scripts/trace_check.py --spec-dir specs/snakeoil --tests-dir tests --src-dir src | grep 'TC-.*SL9\|no test requirement'"
echo "Delete $PROPOSAL and $TR.bak-before-slice9 after the check, then commit."
