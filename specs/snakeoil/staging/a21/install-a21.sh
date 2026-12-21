#!/usr/bin/env bash
# Amendment A-21: docstrings of unit types, nested parts, actions, nested actions, state machines
# and states are documentation (REQ-SRD-080, REQ-SWR-049 widened; IF-002 v7).
#  1. contracts/IF-002-structure-model.md to v7 (a `doc` field on six types).
#  2. New protected checks (red until T-43): reader TC-SRD-099, writer TC-SWR-060, contract v7.
#  3. Four golden texts with the added doc blocks (accepted by the real pilot 2026-11-30):
#     thermostat, thermostat_structure (Celsius), lamp_actions (Illuminate), snake (GameFlow).
#  4. `doc` in the hand-made models and field lists of seven protected test and mock files.
#  5. test-requirements.md: TC-SRD-099 / TC-SWR-060 in TR-SL8-002, 003, 005; new TR-SL8-007.
# Run from the repository root:  bash specs/snakeoil/staging/a21/install-a21.sh
set -euo pipefail
A=specs/snakeoil/staging/a21
[ -d "$A/golden" ] && [ -d tests/helpers/golden ] || { echo "run from the repository root" >&2; exit 2; }

echo "== goldens: changes (only added doc blocks expected, TR-SL8-007) =="
for g in "$A"/golden/*.sysml; do diff "tests/helpers/golden/$(basename "$g")" "$g" || true; done

python3 - <<'PY'
import sys
path = "contracts/IF-002-structure-model.md"
text = open(path, encoding="utf-8").read()
if "Version 7 adds" in text:
    print("IF-002: already v7"); sys.exit(0)
def sub(old, new):
    global text
    if text.count(old) != 1:
        sys.exit(f"IF-002: expected exactly one {old!r}; nothing changed")
    text = text.replace(old, new)
sub("# IF-002 – structure model, v6", "# IF-002 – structure model, v7")
doc = "; doc: list[str] (default empty, v7; the lines of the class docstring) |"
for row in ("UnitType", "NestedPart (v2)", "ActionDef (v3)", "NestedAction (v3)",
            "StateMachineDef (v4)", "StateDef (v4)"):
    start = text.index(f"\n| {row} |") + 1
    end = text.index("\n", start)
    line = text[start:end]
    if not line.endswith(" |"):
        sys.exit(f"IF-002: row {row} not as expected; nothing changed")
    text = text[:start] + line[:-2] + doc + text[end:]
sub("Versions 2 to 6 only add: version 1 to 5 models stay valid.",
    "Version 7 adds the documentation of the other elements: a unit type, nested part, action, "
    "nested action, state machine and state keep their docstring as `doc` (REQ-SRD-080). "
    "Versions 2 to 7 only add: version 1 to 6 models stay valid.")
open(path, "w", encoding="utf-8").write(text)
print("IF-002: v7")
PY

install -m 644 "$A"/tests/acceptance/reader/test_read_structure_a21.py tests/acceptance/reader/
install -m 644 "$A"/tests/acceptance/writer/test_write_structure_a21.py tests/acceptance/writer/
install -m 644 "$A"/tests/acceptance/contract/test_if_002_v7.py tests/acceptance/contract/
install -m 644 "$A"/golden/*.sysml tests/helpers/golden/
python3 "$A/patch_tests.py"

python3 - <<'PY'
import sys
path = "specs/snakeoil/test-requirements.md"
text = open(path, encoding="utf-8").read()
def append_to(item, last, new):
    global text
    start = text.index(f"### {item} ")
    line_start = text.index("- Applies to: ", start)
    line_end = text.index("\n", line_start)
    line = text[line_start:line_end]
    if new in line:
        return
    if not line.endswith(last):
        sys.exit(f"{item}: Applies-to line not as expected; nothing changed")
    text = text[:line_end] + f", {new}" + text[line_end:]
append_to("TR-SL8-002", "TC-SRD-098", "TC-SRD-099")
append_to("TR-SL8-003", "TC-SWR-059", "TC-SWR-060")
append_to("TR-SL8-005", "TC-SWR-059", "TC-SRD-099, TC-SWR-060")
if "### TR-SL8-007 " not in text:
    block = """
### TR-SL8-007 – Golden files changed by amendment A-21 credibility
- Applies to: TC-TRN-001, TC-SWR-011, TC-IFC-002, TC-RQT-002, TC-WRT-004, TC-TRN-005, TC-WRT-007, TC-TRN-006, TC-WRT-008
- Requirement: REQ-SRD-080, REQ-SWR-049
- Group: Known answers
- Kind: setup
- Text: Every golden text that amendment A-21 changes shall differ from its previous version by added `doc` blocks only (with the body braces a unit type needs for it), and each added block shall repeat the docstring of the source class word for word.
- Rationale: The four goldens (thermostat, thermostat_structure, lamp_actions, snake) change because maldun decided on 2026-11-30 that the docstrings of all elements are documentation; the change must not hide any other change of the expected output (as TR-SL8-006).
- Credibility aspect: reference accuracy
- Verified by: diff of each changed golden file at the plan gate (printed by install-a21.sh)
- Status: Draft
"""
    anchor = text.index("### TR-SL8-006 ")
    following = text.find("\n### ", anchor + 1)
    text = text + block if following == -1 else text[:following + 1] + block.lstrip("\n") + "\n" + text[following + 1:]
open(path, "w", encoding="utf-8").write(text)
print("test-requirements.md: patched")
PY
.venv/bin/ruff format -q tests/acceptance/contract/test_if_002_slice4.py tests/acceptance/contract/test_if_002_slice5.py \
  tests/acceptance/contract/test_if_002_slice6.py tests/helpers/mocks/if_002_structure_model.py \
  tests/helpers/mocks/thermostat_model.py tests/acceptance/writer/test_write_structure_slice5.py \
  tests/acceptance/writer/test_write_structure_slice6.py tests/acceptance/reader/test_read_structure_a21.py \
  tests/acceptance/writer/test_write_structure_a21.py tests/acceptance/contract/test_if_002_v7.py
echo "done. Check: git diff --stat contracts tests specs/snakeoil/test-requirements.md"
echo "Expected: PYTHONPATH=src .venv/bin/python -m pytest -q  -> red until T-43 (new A-21 checks, contract field lists, the four golden comparisons)"
echo "Then commit (e.g. 'test: A-21 checks installed') and tag plan-baseline-a21."
