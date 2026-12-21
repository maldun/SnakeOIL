#!/usr/bin/env bash
# Amendment A-64: the validation criteria VAL-001 to VAL-004 mean one thing in `test-spec.md` and the goal files (M-4 d).
#  1. test-spec.md: new row VAL-002 (the OMG ports and the Snake model say the same as the originals or the intended model,
#     and the pilot accepts them; checked by M-A, the graph comparison and the acceptance checks). VAL-001, VAL-003, VAL-004 unchanged.
#  2. goals/G-MVP/goal.md: the Exit criterion names OC-1 to OC-6 and VAL-001 to VAL-004 of `test-spec.md` (no "proposed" numbering).
#  3. goals/G-MVP.CORE, .SNAKE, .CORPUS goal.md: their Exit criterion names the VAL-IDs of `test-spec.md`.
#  4. implementation-log.md: the entry of A-64 (heading "proposed"; sign it, then set the heading).
# No protected file changes. Run from the repository root:  bash specs/snakeoil/staging/a64/install-a64.sh
# Safe to run twice. Commits nothing.
set -euo pipefail
[ -f specs/snakeoil/test-spec.md ] || { echo "run from the repository root" >&2; exit 2; }
python3 <<'PY'
import sys
SP = "specs/snakeoil/"
def load(p): return open(p, encoding="utf-8").read()
def save(p, t): open(p, "w", encoding="utf-8").write(t)
def once(t, old, new, what):
    if new in t:
        return t
    if t.count(old) != 1:
        sys.exit(f"{what}: anchor not found exactly once ({t.count(old)}); nothing changed in this file")
    return t.replace(old, new)

p = SP + "test-spec.md"
t = load(p)
anchor = "| VAL-001 | The owner can run `./dev check <file>`-style checks on a SysML file and trusts the verdict | Owner runs the pilot on two own SysML files and compares with the pilot's GUI | Stefan Reiterer | descriptive |\n"
row = "| VAL-002 | The OMG ports (the Flashlight and the six further examples) and the Snake model say the same as the OMG originals or the intended model, and the pilot accepts them | Owner's review of the nine ports (M-A of `manual-tests.md`, A-49), the graph comparison `tools/model_graph.py` and the acceptance checks of the ports | Stefan Reiterer | descriptive |\n"
save(p, once(t, anchor, anchor + row, "test-spec.md"))

goals = {
 "G-MVP": ("- Exit criterion: VAL-001 (Flashlight plus six further OMG examples (training lessons 01 to 05 and RequirementDerivationExample)), VAL-002 (Snake model), both referring to OC-1 to OC-6 (proposed; five more = training lessons 01-10 chosen in step 1b and the Requirements examples).",
           "- Exit criterion: OC-1 to OC-6 hold and the validation criteria VAL-001 to VAL-004 of `test-spec.md` are settled (A-64; the Flashlight, the six further OMG examples (training lessons 01 to 05 and RequirementDerivationExample) and the Snake model are VAL-002)."),
 "G-MVP.CORE": ("- Exit criterion: OC-1 to OC-5 hold (VAL-001 proposed).",
                "- Exit criterion: OC-1 to OC-5 hold (VAL-001 and VAL-002 of `test-spec.md`, A-64)."),
 "G-MVP.SNAKE": ("- Exit criterion: OC-1 and OC-2 hold (VAL-002 proposed).",
                 "- Exit criterion: OC-1 and OC-2 hold (VAL-002 of `test-spec.md`, A-64)."),
 "G-MVP.CORPUS": ("- Exit criterion: OC-1 and OC-2 hold for the six examples (VAL-001 proposed).",
                  "- Exit criterion: OC-1 and OC-2 hold for the six examples (VAL-002 of `test-spec.md`, A-64)."),
}
for g, (old, new) in goals.items():
    p = SP + f"goals/{g}/goal.md"
    save(p, once(load(p), old, new, p))

p = SP + "implementation-log.md"
t = load(p)
if "## Amendment A-64" not in t:
    t = t.rstrip("\n") + """

## Amendment A-64 (proposed 2026-12-22, drafted 2026-12-22): one meaning for VAL-001 to VAL-004 (M-4 d)
- Source: report 4, M-4 (d): the Exit criterion of G-MVP named VAL-001 (the Flashlight and six OMG examples) and VAL-002 (the Snake model), while `test-spec.md` defined VAL-001 as the trust in the pilot verdict (manual test M-C) and had no VAL-002. The manual tests M-A to M-E and your ticks use the numbers of `test-spec.md`.
- Change: `test-spec.md` gets VAL-002 (the OMG ports and the Snake model say the same as the originals or the intended model, and the pilot accepts them; checked by M-A, the graph comparison and the acceptance checks); VAL-001, VAL-003 and VAL-004 stay as they are. The Exit criterion of G-MVP names OC-1 to OC-6 and VAL-001 to VAL-004 of `test-spec.md`; CORE, SNAKE and CORPUS name their VAL-IDs there. The words "proposed" go. No requirement, check or status changes.
- Installed by `staging/a64/install-a64.sh`.
- Decided by:
- Date:
"""
    save(p, t)
PY
