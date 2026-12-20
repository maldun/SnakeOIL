#!/usr/bin/env bash
# Amendment A-48: the graph comparison of translations and OMG originals (REQ-REF-015, 016).
#  1. requirements.md: REQ-REF-015, REQ-REF-016 (group row, blocks, matrix rows), status Draft.
#  2. test-spec.md: TC-REF-023 to 025 (table rows and sections).
#  3. test-requirements.md: TR-A48-001 (protected).
#  4. tests/acceptance/reference/test_model_graph_a48.py and tests/helpers/omg_patterns.toml (protected).
#  5. architecture.sysml: satisfy links of the two requirements by the reference check.
#  6. goals/G-MVP/goal.md: the two requirements in the Frozen table (shared by CORE and CORPUS, GL5);
#     the blocks carry `- Frozen: G-MVP`.
#  7. decomposition.yaml (protected): step 6 of N-0 decides REQ-REF-015 and 016, step 1 decides REQ-REP-005
#     (decomp_check: a whole-node requirement of N-0 must be decided by a step).
#  8. model_sync --write.
# `tools/model_graph.py` and `tests/unit/test_model_graph.py` are committed already.
# Run from the repository root:  bash specs/snakeoil/staging/a48/install-a48.sh
# Safe to run twice.
set -euo pipefail
S=specs/snakeoil/staging/a48
SK="${SKILLS_DIR:-$HOME/.claude/skills}"
[ -f "$S/tests/acceptance/reference/test_model_graph_a48.py" ] && [ -f specs/snakeoil/requirements.md ] || { echo "run from the repository root" >&2; exit 2; }
[ -f tools/model_graph.py ] || { echo "tools/model_graph.py is missing" >&2; exit 2; }

python3 - "$S" <<'PY'
import re, sys
S = sys.argv[1]
SP = "specs/snakeoil/"

def load(p):
    return open(p, encoding="utf-8").read()

def save(p, t):
    open(p, "w", encoding="utf-8").write(t)

def once(t, old, new, what):
    if t.count(old) != 1:
        sys.exit(f"{what}: anchor not found exactly once; nothing changed in this file")
    return t.replace(old, new)

req = load(SP + "requirements.md")
if "### REQ-REF-015" not in req:
    group = re.compile(r"^(\| 9 \| Reference check \| [^|]* \| )([^|]*?)( \|)$", re.M)
    if not group.search(req):
        sys.exit("group row 9 not found; nothing changed in requirements.md")
    req = group.sub(lambda m: f"{m[1]}{m[2]}, REQ-REF-015, REQ-REF-016{m[3]}", req, count=1)
    blocks = """### REQ-REF-015 – OMG ports have the structure of their originals
- Level: top   Subject: SnakeOILSystem
- Group: Reference check
- Text: Where a port and its OMG original are present, the SnakeOILSystem shall find that the graph of the translation of the port and the graph of the original differ in exactly the subtrees that the edits of the listed deviations allow, and shall report any other difference and any edit that matched another number of places than listed.
- Rationale: The text rewrites of REQ-REF-013 already contain the form the translator writes. The graphs have no names, so renamed and unnamed elements need no rewrite, and a person sees the few elements that differ (A-48, B-2).
- Parent: FR-10, FR-2
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-REF-023
- Whole-node: needs reader, writer and the graph comparison together; decided on the whole translator at integration step 6 of N-0 (same as REQ-REF-011 to 013)
- Status: Draft
- History: A-48 proposed 2026-12-20

### REQ-REF-016 – The graph comparison reports changes of structure only
- Level: top   Subject: SnakeOILSystem
- Group: Reference check
- Text: When the graph comparison is given two models that differ in an element kind, an attribute, an owner, a target of a reference, the position of an end, or an element count, the SnakeOILSystem shall report the difference; when they differ only in names or in the order of members, it shall report none.
- Rationale: A comparison that overlooks a change would look like a passing translator, and one that reports names would need a rewrite for each deviation of the names.
- Parent: FR-10, FR-2
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-REF-024, TC-REF-025
- Whole-node: needs the model of a translation and the graph comparison together; decided on the whole translator at integration step 6 of N-0
- Status: Draft
- History: A-48 proposed 2026-12-20

"""
    req = once(req, "## Assumptions\n", blocks + "## Assumptions\n", "blocks")
    rows = [l for l in req.split("\n") if l.startswith("| REQ-REF-014 |")]
    if len(rows) != 1:
        sys.exit("matrix row of REQ-REF-014 not found; nothing changed in requirements.md")
    req = req.replace(rows[0], rows[0]
        + "\n| REQ-REF-015 | top | FR-10, FR-2 | SnakeOILSystem | – | – | TC-REF-023 | Draft |"
        + "\n| REQ-REF-016 | top | FR-10, FR-2 | SnakeOILSystem | – | – | TC-REF-024, TC-REF-025 | Draft |", 1)
    save(SP + "requirements.md", req)
    print("patched requirements.md")

ts = load(SP + "test-spec.md")
if "TC-REF-023" not in ts:
    rows = [l for l in ts.split("\n") if l.startswith("| TC-REF-022 |")]
    if len(rows) != 1:
        sys.exit("TC-REF-022 row not found; nothing changed in test-spec.md")
    ts = ts.replace(rows[0], rows[0]
        + "\n| TC-REF-023 | REQ-REF-015 | large | 3 | each port, its fetched original and the edits of `tests/helpers/omg_patterns.toml` (skipped if not fetched); and each port with one edit left out | no difference outside the edits, every edit matched its count; not equal with an edit left out | exact (stage 3) |"
        + "\n| TC-REF-024 | REQ-REF-016 | large | 3 | a model and eight copies, each with one change of kind, attribute, owner, typing target, order of the ends of a connection, a removed member, an added member, a conjugated port | a difference for each copy | exact (stage 3) |"
        + "\n| TC-REF-025 | REQ-REF-016 | large | 3 | a model, a copy with every name changed and a copy with two definitions swapped | no difference; the changed names are listed | exact (stage 3) |", 1)
    start = ts.index("### TC-REF-022 –")
    nxt = ts.find("\n### ", start + 5)
    sections = """
### TC-REF-023 – Ports have the structure of their originals
- Verifies: REQ-REF-015
- Given: each of the nine ports with an original, the fetched original, and the edits of the listed deviations
- When: the pilot resolves the original and the translation and their graphs are compared with the edits
- Then: there is no difference outside the edits and each edit matched its number of places
- And: with any one edit left out the result is not equal

### TC-REF-024 – Planted changes of structure are reported
- Verifies: REQ-REF-016
- Given: a model and eight copies, each with one change: a kind, an attribute, an owner, a typing target, the order of the ends of a connection, a removed member, an added member, a conjugated port made plain
- When: the pilot resolves them and the graphs are compared with the model
- Then: a difference for each copy

### TC-REF-025 – Names and order are no difference
- Verifies: REQ-REF-016
- Given: a model, a copy with every name changed, and a copy with two definitions in the other order
- When: the pilot resolves them and the graphs are compared with the model
- Then: no difference for either copy
- And: the names that differ between matching elements are listed
"""
    ts = ts[:nxt] + "\n" + sections.rstrip("\n") + ts[nxt:]
    save(SP + "test-spec.md", ts)
    print("patched test-spec.md")

tr = load(SP + "test-requirements.md")
if "TR-A48-001" in tr:
    print("TR-A48 is already in test-requirements.md")
else:
    grp = re.compile(r"^(\| \d+ \| Known answers \| [^|]* \| )([^|]*?)( \|)$", re.M)
    if not grp.search(tr):
        sys.exit("Groups row 'Known answers' not found; nothing changed in test-requirements.md")
    tr = grp.sub(lambda m: f"{m[1]}{m[2]}, TR-A48-001{m[3]}", tr, count=1)
    block = load(S + "/test-requirements-a48.txt").strip("\n")
    save(SP + "test-requirements.md", tr.rstrip("\n") + "\n\n" + block + "\n")
    print("patched test-requirements.md")

dec = load(SP + "decomposition.yaml")
if "REQ-REF-015" in dec:
    print("decomposition.yaml already lists REQ-REF-015")
else:
    dec = once(dec, "REQ-REF-013, REQ-REF-014]", "REQ-REF-013, REQ-REF-014, REQ-REF-015, REQ-REF-016]", "step 6 of N-0")
    dec = once(dec, "      test: tests/integration/N-0/step_01\n", "      test: tests/integration/N-0/step_01\n      decides: [REQ-REP-005]\n", "step 1 of N-0")
    save(SP + "decomposition.yaml", dec)
    print("patched decomposition.yaml")

goal = load(SP + "goals/G-MVP/goal.md")
if "| REQ-REF-015 |" in goal:
    print("goals/G-MVP/goal.md already lists REQ-REF-015")
else:
    row = [l for l in goal.split("\n") if l.startswith("| REQ-REF-014 |")]
    if len(row) != 1:
        sys.exit("Frozen row of REQ-REF-014 not found; nothing changed in goals/G-MVP/goal.md")
    reason = "A-48: shared by two subgoals (GL5); changed only by joint amendment"
    goal = goal.replace(row[0], row[0] + f"\n| REQ-REF-015 | CORE, CORPUS | {reason} |\n| REQ-REF-016 | CORE, CORPUS | {reason} |", 1)
    save(SP + "goals/G-MVP/goal.md", goal)
    print("patched goals/G-MVP/goal.md")

arch = load(SP + "architecture.sysml")
if "reqRef015" in arch:
    print("architecture.sysml already has reqRef015")
else:
    a = "    satisfy reqRef014 by system.referenceCheck;\n"
    arch = once(arch, a, a
        + "    requirement reqRef015 : Spec_snakeoil::requirements::ReqRef015;\n    satisfy reqRef015 by system.referenceCheck;\n"
        + "    requirement reqRef016 : Spec_snakeoil::requirements::ReqRef016;\n    satisfy reqRef016 by system.referenceCheck;\n",
        "architecture.sysml")
    save(SP + "architecture.sysml", arch)
    print("patched architecture.sysml")
PY

for pair in "tests/acceptance/reference/test_model_graph_a48.py" "tests/helpers/omg_patterns.toml"; do
  if [ -f "$pair" ] && ! cmp -s "$S/$pair" "$pair"; then
    echo "$pair exists and differs; nothing changed there" >&2; exit 1
  fi
  mkdir -p "$(dirname "$pair")"
  cp "$S/$pair" "$pair"
done
echo "--- model_sync --write"
python3 "$SK/dev-workflow/scripts/model_sync.py" --spec-dir specs/snakeoil --write | tail -3
echo "installed; the large checks need the pilot and the fetched originals (stage accept-pilot)"
