#!/usr/bin/env bash
# Amendment A-23: integration tests and missing checks from the verification of G-MVP.
#  1. New protected files under tests/ (all new, nothing existing is overwritten):
#     helpers: five stand-ins (IF-001, 003, 005, 007, 008), lamp_model.py, integration_chain.py
#     acceptance: contract suites TC-IFC-001, 003, 005, 007, 008; TC-SYN/STR/DGN/REP/REF checks;
#                 TC-SRD-023 to 029 and TC-SWR-023 (finding F-13)
#     integration: TC-INT-001 to 015 in tests/integration/N-*/step_*/
#  2. test-requirements.md: TR-A23-001 to 005 appended and listed in the Groups table.
#  3. decomposition.yaml: 'decides' on integration steps; 'expr' removed from the IF-001 stand-in.
#  4. stages.yaml: steps 'integrate' (stage 1) and 'integrate-pilot' (stage 3).
# Run from the repository root:  bash specs/snakeoil/staging/a23/install-a23.sh
# Safe to run twice.
set -euo pipefail
S=specs/snakeoil/staging/a23
TR=specs/snakeoil/test-requirements.md
DEC=specs/snakeoil/decomposition.yaml
[ -d "$S/tests" ] && [ -d tests/acceptance ] && [ -f "$TR" ] || { echo "run from the repository root" >&2; exit 2; }

# check everything first; stop without changing anything if a file is not as expected
check_base() { # current, proposal, sha256 of the version the proposal was made from
    cmp -s "$1" "$2" && return 0
    [ "$(sha256sum "$1" | cut -c1-64)" = "$3" ] || { echo "$1 changed since the proposal; nothing changed" >&2; exit 1; }
}
check_base "$DEC" "$S/decomposition.yaml" 634534da4fc5a5a73bdaeca9c481f3143df37c7cca6fe4ccf56c0aa1f0d940e8
check_base stages.yaml "$S/stages.yaml" 6b9171e68be1b1ab2d4db7d685e565da4b54729bbf5db3de3796bd246a726696
while IFS= read -r f; do
    t="tests/${f#$S/tests/}"
    [ ! -e "$t" ] || cmp -s "$f" "$t" || { echo "$t exists and differs; nothing changed" >&2; exit 1; }
done < <(find "$S/tests" -name '*.py' | sort)

python3 - "$TR" "specs/snakeoil/history/test-requirements-a23.txt" <<'PY'
import re, sys
tr_path, block_path = sys.argv[1:3]
text = open(tr_path, encoding="utf-8").read()
if "TR-A23-001" in text:
    print("TR-A23 is already in", tr_path)
    raise SystemExit(0)
groups = {"Known answers": "TR-A23-001", "Contracts": "TR-A23-002",
          "Stand-in fidelity": "TR-A23-003", "Isolation": "TR-A23-004, TR-A23-005"}
for group, item in groups.items():
    pattern = re.compile(r"^(\| \d+ \| " + re.escape(group) + r" \| [^|]* \| )([^|]*?)( \|)$", re.M)
    if not pattern.search(text):
        sys.exit(f"Groups row '{group}' not found in {tr_path}; nothing changed")
    text = pattern.sub(lambda m: f"{m[1]}{m[2]}, {item}{m[3]}", text, count=1)
block = open(block_path, encoding="utf-8").read().strip("\n")
open(tr_path, "w", encoding="utf-8").write(text.rstrip("\n") + "\n\n" + block + "\n")
print("patched", tr_path)
PY

echo "== decomposition.yaml, stages.yaml (review) =="
diff "$DEC" "$S/decomposition.yaml" || true
diff stages.yaml "$S/stages.yaml" || true
install -m 644 "$S/decomposition.yaml" "$DEC"
install -m 644 "$S/stages.yaml" stages.yaml
while IFS= read -r f; do
    install -D -m 644 "$f" "tests/${f#$S/tests/}"
done < <(find "$S/tests" -name '*.py' | sort)

echo "done. Check: git status --short tests specs/snakeoil stages.yaml"
echo "Expected: .venv/bin/pytest -q            -> all pass"
echo "          .venv/bin/pytest -q -m large   -> all pass (real pilot; ports in third_party/omg-ports/)"
echo "Then commit (e.g. 'test: A-23 checks installed') and tag plan-baseline-a23."
