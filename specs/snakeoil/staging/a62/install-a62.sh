#!/usr/bin/env bash
# Amendment A-62: REQ-CHK-015 (A-60) and REQ-CHK-017 (A-57, A-58) are shared by CORE and CORPUS and are frozen in G-MVP
# (the same decision as for REQ-CHK-012 to 014; clears the four GL5 errors of goal_check).
#  1. nodes/N-5-reference-check/requirements.md: `- Frozen: G-MVP` on both requirements (before `- Verified by:`),
#     and a History note.
#  2. goals/G-MVP/goal.md: two rows in the Frozen requirements table, after REQ-CHK-014.
#  3. implementation-log.md: the entry of A-62 (heading "proposed"; sign it, then set the heading).
#  4. model_sync --write.
# No protected file changes. Run from the repository root:  bash specs/snakeoil/staging/a62/install-a62.sh
# Safe to run twice. Commits nothing.
set -euo pipefail
SK="${SKILLS_DIR:-$HOME/.claude/skills}"
[ -f specs/snakeoil/requirements.md ] || { echo "run from the repository root" >&2; exit 2; }

python3 <<'PY'
import re, sys
SP = "specs/snakeoil/"

def load(p):
    return open(p, encoding="utf-8").read()

def save(p, t):
    open(p, "w", encoding="utf-8").write(t)

p = SP + "nodes/N-5-reference-check/requirements.md"
t = load(p)
for rid, src in (("REQ-CHK-015", "A-60"), ("REQ-CHK-017", "A-57")):
    m = re.search(r"### %s .*?(?=\n### |\n## )" % rid, t, re.S)
    if not m:
        sys.exit(f"{rid}: block not found; nothing changed in this file")
    block = m.group(0)
    if "- Frozen: G-MVP" in block:
        continue
    new = block.replace("- Verified by:", "- Frozen: G-MVP\n- Verified by:", 1)
    body = new.rstrip("\n")
    new = body + "; Frozen: G-MVP by A-62 2026-12-21" + new[len(body):]
    t = t.replace(block, new, 1)
save(p, t)

p = SP + "goals/G-MVP/goal.md"
t = load(p)
anchor = "| REQ-CHK-014 | CORE, CORPUS | A-52: shared by two subgoals (GL5); changed only by joint amendment |\n"
if t.count(anchor) != 1:
    sys.exit("goal.md: anchor not found exactly once; nothing changed in this file")
for rid, src in (("REQ-CHK-017", "A-57"), ("REQ-CHK-015", "A-60")):
    row = f"| {rid} | CORE, CORPUS | A-62: shared by two subgoals (GL5); changed only by joint amendment |\n"
    if row not in t:
        t = t.replace(anchor, anchor + row, 1)
save(p, t)

p = SP + "implementation-log.md"
t = load(p)
if "## Amendment A-62" not in t:
    t = t.rstrip("\n") + """

## Amendment A-62 (proposed 2026-12-21, drafted 2026-12-21): REQ-CHK-015 and REQ-CHK-017 are frozen in G-MVP
- Source: `goal_check` (2026-12-21): GL5 on REQ-CHK-015 (A-60) and REQ-CHK-017 (A-57, A-58), both in the scope of G-MVP.CORE and G-MVP.CORPUS and not frozen. REQ-CHK-012 to 014 were frozen the same way.
- Change: `- Frozen: G-MVP` on both requirements and two rows in the Frozen requirements table of `goals/G-MVP/goal.md`. No text, status or check changes.
- Installed by `staging/a62/install-a62.sh`.
- Decided by:
- Date:
"""
    save(p, t)
PY

python3 "$SK/dev-workflow/scripts/model_sync.py" --spec-dir specs/snakeoil --write
python3 "$SK/dev-workflow/scripts/goal_check.py" --spec-dir specs/snakeoil 2>&1 | grep -E "GL5|^\*\*" || true
