#!/usr/bin/env bash
# Amendment A-65: settle the two provisional requirements before G-MVP is closed (goal_check GL7).
#  1. nodes/N-4-diagnostics/requirements.md, REQ-DIA-007: the line `Provisional: VAL-003 ...` is removed; History says it is settled.
#  2. nodes/N-3-writer/nodes/N-3.1-structure-writer/requirements.md, REQ-SWR-013: the line `Provisional: VAL-004 ...` is removed; History likewise.
#  3. implementation-log.md: the entry of A-65 (heading "proposed"; sign it, then set the heading).
#  4. model_sync --write (the mirrors carry the requirement lines).
# The texts of the requirements, their status and their checks do not change. No protected file changes.
# Run from the repository root:  bash specs/snakeoil/staging/a65/install-a65.sh
# Safe to run twice. Commits nothing.
set -euo pipefail
SK="${SKILLS_DIR:-$HOME/.claude/skills}"
[ -f specs/snakeoil/requirements.md ] || { echo "run from the repository root" >&2; exit 2; }
python3 <<'PY'
import re, sys
SP = "specs/snakeoil/"
def load(p): return open(p, encoding="utf-8").read()
def save(p, t): open(p, "w", encoding="utf-8").write(t)

NOTE = ("; Provisional {val} settled (confirmed for 0.1.0, A-65 2026-12-22): further {what} "
        "found in real models come as feedback items, first from G-CONCEPT.OWN")
ITEMS = [
    (SP + "nodes/N-4-diagnostics/requirements.md", "REQ-DIA-007", "VAL-003", "inherited names"),
    (SP + "nodes/N-3-writer/nodes/N-3.1-structure-writer/requirements.md", "REQ-SWR-013", "VAL-004", "keywords"),
]
for p, rid, val, what in ITEMS:
    t = load(p)
    m = re.search(r"### %s .*?(?=\n### |\n## |\Z)" % rid, t, re.S)
    if not m:
        sys.exit(f"{rid}: block not found; nothing changed in {p}")
    block = m.group(0)
    if f"Provisional {val} settled" in block:
        continue
    new, n = re.subn(r"^- Provisional: %s .*\n" % val, "", block, count=1, flags=re.M)
    if n != 1:
        sys.exit(f"{rid}: Provisional line not found; nothing changed in {p}")
    body = new.rstrip("\n")
    new = body + NOTE.format(val=val, what=what) + new[len(body):]
    save(p, t.replace(block, new, 1))

p = SP + "implementation-log.md"
t = load(p)
if "## Amendment A-65" not in t:
    t = t.rstrip("\n") + """

## Amendment A-65 (proposed 2026-12-22, drafted 2026-12-22): REQ-DIA-007 and REQ-SWR-013 are settled for 0.1.0 (GL7)
- Source: `goal_check` after G-MVP and its subgoals were closed (2026-12-22): GL7, REQ-DIA-007 (`Provisional: VAL-003`, further inherited names) and REQ-SWR-013 (`Provisional: VAL-004`, the keyword list) are provisional while their goals are closed. Both were to be settled by test M-E (your own models), which is deferred to G-CONCEPT.OWN.
- Change: the two `Provisional:` lines are removed and the History of each says the mark is confirmed for 0.1.0 and that further names and keywords found in real models come as feedback items, first from G-CONCEPT.OWN. The texts, the status and the checks of both requirements stay. VAL-003 and VAL-004 stay in `test-spec.md` as descriptive criteria.
- Installed by `staging/a65/install-a65.sh`; the mirrors follow by `model_sync --write`.
- Decided by:
- Date:
"""
    save(p, t)
PY
python3 "$SK/dev-workflow/scripts/model_sync.py" --spec-dir specs/snakeoil --write
python3 "$SK/dev-workflow/scripts/goal_check.py" --spec-dir specs/snakeoil 2>&1 | grep -E "GL7|^\*\*" || true
