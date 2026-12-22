#!/usr/bin/env bash
# Amendment A-66: an example run is an error, not dropped in silence (NFR-3).
#  1. nodes/N-2-reader/nodes/N-2.1-structure-reader/requirements.md: REQ-SRD-127 (status Draft), its
#     group and matrix rows; the rationale of REQ-SRD-027 (its text and status stay).
#  2. test-spec.md: TC-SRD-134 (row and section).
#  3. test-requirements.md: TR-A66-001 (protected).
#  4. architecture.sysml: the satisfy link of REQ-SRD-127.
#  5. src/snakeoil/reader/structure.py: the change of the reader (src-a66.patch).
#  6. tests/acceptance/reader/test_example_runs_a66.py (protected); it replaces the unit file
#     tests/unit/test_example_runs.py, which is removed if it is the file of 2026-12-22.
#  7. implementation-log.md: the entry of A-66 (heading "proposed").
#  8. model_sync --write.
# Run from the repository root:  bash specs/snakeoil/staging/a66/install-a66.sh
# Safe to run twice. Commits nothing.
set -euo pipefail
S=specs/snakeoil/staging/a66
SK="${SKILLS_DIR:-$HOME/.claude/skills}"
CHECK=tests/acceptance/reader/test_example_runs_a66.py
UNIT=tests/unit/test_example_runs.py
UNIT_SUM=915452667a99811acc9138105085a2442f98732e90939ce5532aa3be08fde3c8
[ -f "$S/src-a66.patch" ] && [ -f specs/snakeoil/requirements.md ] || { echo "run from the repository root" >&2; exit 2; }

# everything that can refuse comes first, so that a refusal changes nothing
if git apply --check --reverse "$S/src-a66.patch" 2>/dev/null; then PATCHED=yes; else
  PATCHED=no
  git apply --check "$S/src-a66.patch" || { echo "structure.py has changed since the package was built; nothing changed" >&2; exit 1; }
fi
if [ -f "$CHECK" ] && ! cmp -s "$S/tree/$CHECK" "$CHECK"; then echo "$CHECK exists and differs; nothing changed" >&2; exit 1; fi

python3 - "$S" <<'PY'
import re, sys
S = sys.argv[1]
SP = "specs/snakeoil/"
NODE = SP + "nodes/N-2-reader/nodes/N-2.1-structure-reader/requirements.md"
out = {}

def load(p):
    return open(p, encoding="utf-8").read()

def once(t, old, new, what):
    if t.count(old) != 1:
        sys.exit(f"{what}: found {t.count(old)} times, not once; nothing changed")
    return t.replace(old, new)

def after_line(t, start, extra, what):
    rows = [l for l in t.split("\n") if l.startswith(start)]
    if len(rows) != 1:
        sys.exit(f"{what}: row '{start}' found {len(rows)} times; nothing changed")
    return t.replace(rows[0], rows[0] + "\n" + extra, 1)

def add_to_group(t, name, new, what):
    pat = re.compile(rf"^(\| \d+ \| {re.escape(name)} \| [^|]* \| )([^|]*?)( \|)$", re.M)
    if len(pat.findall(t)) != 1:
        sys.exit(f"{what}: group row '{name}' not found once; nothing changed")
    return pat.sub(lambda m: f"{m[1]}{m[2]}, {new}{m[3]}", t)

BLOCK = """### REQ-SRD-127 – Example run
- Level: low   Subject: StructureReader
- Group: Problems
- Text: If a function at the top level of a file has a parameter whose type names a part class or a state machine of that file, then the StructureReader shall report an error at the line of the function, naming the function and saying that example runs are not supported yet.
- Rationale: NFR-3, found with the alarm clock of G-BEHAVIOR.SELF: such a function was dropped with exit code 0 and no message. One error for each function, also for `async def`. A function without such a type cannot be told from a helper and stays silent (REQ-SRD-027). Temporary: G-BEHAVIOR.RUNS replaces it when runs get a meaning. Example: `def one_use(use: Usage) -> None:` with `class Usage(StateMachine)`.
- Parent: REQ-RDR-006
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-134
- Status: Draft
- History: A-66 proposed 2026-12-22

"""
t = load(NODE)
if "### REQ-SRD-127" not in t:
    t = add_to_group(t, "Problems", "REQ-SRD-127", "groups")
    t = once(t, "Function definitions stay silent, because a function may hold a class that the requirement reader reports itself (TC-RQR-022).",
             "A function that takes nothing of the model stays silent, because it may be a helper or hold a class that the requirement reader reports itself (TC-RQR-022); the others are REQ-SRD-127.", "rationale of REQ-SRD-027")
    m = re.search(r"^### REQ-SRD-027 .*?(?=^### )", t, re.S | re.M)
    if not m:
        sys.exit("REQ-SRD-027: block not found; nothing changed")
    old = m.group(0)
    new = re.sub(r"^(- History: .*)$", r"\1; A-66 rationale changed 2026-12-22", old, count=1, flags=re.M)
    if new == old:
        sys.exit("REQ-SRD-027: no History line; nothing changed")
    t = t.replace(old, new, 1)
    t = once(t, "## Assumptions\n", BLOCK + "## Assumptions\n", "end of the requirements")
    t = after_line(t, "| REQ-SRD-126 |", "| REQ-SRD-127 | low | REQ-RDR-006 | StructureReader | – | – | TC-SRD-134 | Draft |", "matrix")
    out[NODE] = t

p = SP + "test-spec.md"
t = load(p)
if "TC-SRD-134" not in t:
    t = after_line(t, "| TC-SRD-133 |", "| TC-SRD-134 | REQ-SRD-127 | unit | 1 | six top-level functions that take a state machine or a part (also `async`, the type as text, keyword-only, two at once); three helpers without such a parameter | one error naming the function at its line for each of the six; nothing for the helpers | exact (stage 1) |", "test-spec row")
    section = """### TC-SRD-134 – An example run is an error
- Verifies: REQ-SRD-127
- Given: a model with a part and a state machine, and a top-level function that takes one of them as a parameter
- When: it is read
- Then: one error names the function at its line
- And: a function without a type, with a type outside the model, or with a class of the model only as its result gives nothing

"""
    start = t.index("### TC-SRD-133 –")
    end = t.index("\n### ", start) + 1
    out[p] = t[:end] + section + t[end:]

p = SP + "test-requirements.md"
t = load(p)
if "TR-A66-001" not in t:
    t = add_to_group(t, "Known answers", "TR-A66-001", "test-requirements.md")
    out[p] = t.rstrip("\n") + "\n\n" + load(S + "/test-requirements-a66.txt").strip("\n") + "\n"

p = SP + "architecture.sysml"
t = load(p)
if "reqSrd127Node" not in t:
    anchor = "    satisfy reqSrd126Node by system.reader.structureReader;\n"
    link = ("    requirement reqSrd127Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd127;\n"
            "    satisfy reqSrd127Node by system.reader.structureReader;\n")
    out[p] = once(t, anchor, anchor + link, "architecture.sysml")

p = SP + "implementation-log.md"
t = load(p)
if "## Amendment A-66" not in t:
    out[p] = t.rstrip("\n") + """

## Amendment A-66 (proposed 2026-12-22, drafted 2026-12-22): an example run is an error, not dropped in silence (NFR-3)
- Source: the alarm clock of G-BEHAVIOR.SELF (`ideas/alarm-clock-gaps.md`): `def one_use(use: Usage)` was dropped with exit code 0 and no message. Text and decisions: `amendment-a66-example-runs.md` (signed by maldun 2026-12-22).
- Change: REQ-SRD-127, TC-SRD-134 and TR-A66-001 are new (Draft); the rationale of REQ-SRD-027 says which functions stay silent, its text stays; `reader/structure.py` reports a top-level function that takes a part or a state machine of the file. The regression test `tests/unit/test_example_runs.py` moved into the protected check `tests/acceptance/reader/test_example_runs_a66.py`.
- Open: the overlay (`prototype/overlay`) drops such a function itself and needs its own error (G-OVERLAY.PLAIN).
- Installed by `staging/a66/install-a66.sh`.
- Decided by:
- Date:
"""

for p, t in out.items():
    open(p, "w", encoding="utf-8").write(t)
    print("patched", p)
PY

if [ "$PATCHED" = yes ]; then echo "structure.py is already changed"; else git apply "$S/src-a66.patch"; echo "patched src/snakeoil/reader/structure.py"; fi
cp "$S/tree/$CHECK" "$CHECK"
if [ -f "$UNIT" ]; then
  if [ "$(sha256sum < "$UNIT" | cut -d' ' -f1)" = "$UNIT_SUM" ]; then rm "$UNIT"; echo "moved $UNIT"; else echo "$UNIT was changed: it stays, look at it" >&2; fi
fi
echo "--- model_sync --write"
python3 "$SK/dev-workflow/scripts/model_sync.py" --spec-dir specs/snakeoil --write | tail -3
echo "--- checks"
.venv/bin/ruff format --check src tests | tail -1
.venv/bin/ruff check src tests | tail -1
PYTHONPATH="$PWD/src" .venv/bin/pytest -q tests/acceptance/reader tests/unit 2>&1 | tail -1
echo "installed. Next: read 'git status', approve REQ-SRD-127 and TR-A66-001 in Emacs, model_sync --write, commit."
