#!/usr/bin/env python3
"""A-42: freeze the requirements that two subgoals of G-MVP share (goal_check rule GL5).

For each requirement id of the chosen slices: add the line `- Frozen: G-MVP` to its block (once, before
`- Verified by:` or `- Status:`) and a row to the Frozen requirements table of goals/G-MVP/goal.md.
Idempotent. Usage: freeze.py SPEC_DIR [slice ...]   (slices: syn ref srd nodes; default all)
"""

import re
import sys
from pathlib import Path

SLICES = {
    "syn": [f"REQ-SYN-{n:03d}" for n in range(30, 43)],
    "ref": [f"REQ-REF-{n:03d}" for n in range(10, 15)] + ["REQ-CHK-012", "IF-005"],
    "srd": [f"REQ-SRD-{n:03d}" for n in range(71, 108)] + ["REQ-SRD-126"],
    "nodes": ["REQ-LIB-030", "REQ-LIB-031", "REQ-LIB-032", "REQ-LIB-034",
              "REQ-RDR-015", "REQ-RDR-016", "REQ-SWR-035", "REQ-SWR-036"],
}
WITH_SNAKE = {"REQ-REF-014", "REQ-SWR-035", "REQ-SWR-036"}  # shared by CORE and SNAKE, the others by CORE and CORPUS
REASON = "Owner decision 2026-12-20: shared by two subgoals (GL5); changed only by joint amendment"


def block_bounds(text: str, rid: str) -> tuple[int, int]:
    m = re.search(rf"^### {re.escape(rid)} [–-] .*$", text, re.M)
    if not m:
        raise LookupError(rid)
    nxt = re.search(r"^#{2,3} ", text[m.end():], re.M)
    return m.start(), m.end() + (nxt.start() if nxt else len(text) - m.end())


def freeze_block(path: Path, ids: list[str]) -> int:
    text = path.read_text(encoding="utf-8")
    done = 0
    for rid in ids:
        try:
            a, b = block_bounds(text, rid)
        except LookupError:
            continue
        block = text[a:b]
        if re.search(r"^- Frozen:", block, re.M):
            continue
        m = re.search(r"^- (Verified by|Status):", block, re.M)
        if not m:
            raise SystemExit(f"{rid}: no `- Verified by:` or `- Status:` line in {path}")
        block = block[: m.start()] + "- Frozen: G-MVP\n" + block[m.start():]
        text = text[:a] + block + text[b:]
        done += 1
    path.write_text(text, encoding="utf-8")
    return done


def main() -> None:
    spec = Path(sys.argv[1])
    names = sys.argv[2:] or list(SLICES)
    ids = [i for n in names for i in SLICES[n]]
    files = sorted(spec.rglob("requirements.md"))
    total = 0
    for f in files:
        if "staging" in f.parts or "history" in f.parts:
            continue
        total += freeze_block(f, ids)
    goal = spec / "goals" / "G-MVP" / "goal.md"
    text = goal.read_text(encoding="utf-8")
    head = text.index("## Frozen requirements")
    end = text.index("\n## ", head + 5)
    section = text[head:end].rstrip("\n")
    rows = []
    for rid in ids:
        if f"| {rid} |" not in section:
            rows.append(f"| {rid} | {'CORE, SNAKE' if rid in WITH_SNAKE else 'CORE, CORPUS'} | {REASON} |")
    text = text[:head] + section + ("\n" + "\n".join(rows) if rows else "") + "\n" + text[end:]
    goal.write_text(text, encoding="utf-8")
    print(f"slices {', '.join(names)}: {total} requirement blocks marked, {len(rows)} table rows added")


main()
