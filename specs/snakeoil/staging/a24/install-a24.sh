#!/usr/bin/env bash
# Amendment A-24: finding G-1 (constructs dropped without a message) and G-2 (no stage for the
# large acceptance checks) of the second verification of G-MVP.
#  1. New protected checks (new files):
#     tests/acceptance/reader/test_read_structure_a24.py     TC-SRD-114 to 116
#     tests/acceptance/reader/test_read_states_a24.py        TC-SRD-117 to 123
#     tests/acceptance/reader/test_read_requirements_a24.py  TC-RQR-032 to 035
#     tests/acceptance/translate/test_translate_a24.py       TC-TRN-011
#  2. One approved check changes (patch_tc_rqr_018.py): TC-RQR-018 used a misspelled
#     `constrant`, which is an error now; it uses a class without constraint instead.
#  3. test-requirements.md: TR-A24-001 to 003 appended and listed in the Groups table.
#  4. stages.yaml: step 'accept-pilot' (stage 3), the large checks under tests/acceptance.
# Run from the repository root:  bash specs/snakeoil/staging/a24/install-a24.sh
# Safe to run twice.
set -euo pipefail
S=specs/snakeoil/staging/a24
TR=specs/snakeoil/test-requirements.md
[ -d "$S/tests" ] && [ -d tests/acceptance ] && [ -f "$TR" ] || { echo "run from the repository root" >&2; exit 2; }

# check everything first; stop without changing anything if a file is not as expected
cmp -s stages.yaml "$S/stages.yaml" || [ "$(sha256sum stages.yaml | cut -c1-64)" = "320fb491ff764eb8ae403c5deb4191dc48ebe2e35951dc3150661201ce7c44b7" ] \
    || { echo "stages.yaml changed since the proposal; nothing changed" >&2; exit 1; }
while IFS= read -r f; do
    t="tests/${f#$S/tests/}"
    [ ! -e "$t" ] || cmp -s "$f" "$t" || { echo "$t exists and differs; nothing changed" >&2; exit 1; }
done < <(find "$S/tests" -name '*.py' | sort)
python3 "$S/patch_tc_rqr_018.py" --check >/dev/null

python3 - "$TR" "specs/snakeoil/history/test-requirements-a24.txt" <<'PY'
import re, sys
tr_path, block_path = sys.argv[1:3]
text = open(tr_path, encoding="utf-8").read()
if "TR-A24-001" in text:
    print("TR-A24 is already in", tr_path)
    raise SystemExit(0)
groups = {"Isolation": "TR-A24-001", "Known answers": "TR-A24-002", "Reference data": "TR-A24-003"}
for group, item in groups.items():
    pattern = re.compile(r"^(\| \d+ \| " + re.escape(group) + r" \| [^|]* \| )([^|]*?)( \|)$", re.M)
    if not pattern.search(text):
        sys.exit(f"Groups row '{group}' not found in {tr_path}; nothing changed")
    text = pattern.sub(lambda m: f"{m[1]}{m[2]}, {item}{m[3]}", text, count=1)
block = open(block_path, encoding="utf-8").read().strip("\n")
open(tr_path, "w", encoding="utf-8").write(text.rstrip("\n") + "\n\n" + block + "\n")
print("patched", tr_path)
PY

echo "== TC-RQR-018: change to an approved check (review) =="
python3 "$S/patch_tc_rqr_018.py"
echo "== stages.yaml (review) =="
diff stages.yaml "$S/stages.yaml" || true
install -m 644 "$S/stages.yaml" stages.yaml
while IFS= read -r f; do
    install -D -m 644 "$f" "tests/${f#$S/tests/}"
done < <(find "$S/tests" -name '*.py' | sort)

echo "done. Check: git status --short tests specs/snakeoil/test-requirements.md stages.yaml"
echo "Expected: .venv/bin/pytest -q            -> 41 failed (the new A-24 checks), 781 passed"
echo "          .venv/bin/pytest -q -m large   -> 50 passed (real pilot; ports in third_party/omg-ports/)"
echo "Then regenerate the mirrors (dev-workflow/scripts/model_sync.py --spec-dir specs/snakeoil --write)."
echo "Then commit (e.g. 'plan: amend A-24 ... (red checks)') and tag plan-baseline-a24."
