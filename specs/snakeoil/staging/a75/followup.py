"""Follow-up of A-75: step 6 of decomposition.yaml, the binding map and the handover."""

import shutil
import sys
from pathlib import Path

SPEC = Path("specs/snakeoil")
SYN = [f"REQ-SYN-{n:03}" for n in (45, 46, 47, 48, 49, 50, 61, 63)]
DGN = [f"REQ-DGN-{n:03}" for n in (8, 9, 10, 11, 12, 17, 18, 19, *range(21, 28))]
TOLD = "| SnakeOILSystem | fixed | what the author is told |\n"
INNER = "| RequirementReader | open | internal step; its effect is held by a fixed item |\n"
NEW = {"025": "Value given twice", "026": "New value in a version", "027": "Version with a further base"}
NEW_READER = {"060": NEW["025"], "061": NEW["026"], "062": NEW["027"]}


def replaced(text: str, old: str, new: str) -> str:
    if text.count(old) != 1:
        sys.exit(f"nothing changed: {text.count(old)} times: {old[:80]!r}")
    return text.replace(old, new)


def main() -> None:
    record, binding, handover = (
        SPEC / n for n in ("decomposition.yaml", "binding-map.md", "handover.md")
    )
    if not record.is_file():
        sys.exit("run from the root of the worktree")
    if "### REQ-DGN-027 " not in (SPEC / "requirements.md").read_text(encoding="utf-8"):
        sys.exit("nothing changed: install A-75 first (staging/a75/install.sh)")
    if "REQ-DGN-027" in record.read_text(encoding="utf-8"):
        print("follow-up already installed")
        return
    texts = {}
    known = "REQ-DGN-006, REQ-DGN-007, "
    texts[record] = replaced(
        record.read_text(encoding="utf-8"), known, known + ", ".join(SYN + DGN) + ", "
    )
    text = binding.read_text(encoding="utf-8")
    row = "| REQ-DGN-024 | Value of another type in a version " + TOLD
    text = replaced(text, row, row + "".join(f"| REQ-DGN-{n} | {t} {TOLD}" for n, t in NEW.items()))
    row = "| REQ-RQR-059 | Value of another type in a version " + INNER
    text = replaced(text, row, row + "".join(f"| REQ-RQR-{n} | {t} {INNER}" for n, t in NEW_READER.items()))
    head = "| Iteration | Date | Requirement | From → to | Evidence | Amendment | Decided by |\n|---|---|---|---|---|---|---|\n"
    text = replaced(
        text,
        head,
        head
        + "| 0 | 2026-12-24 | REQ-DGN-025 to 027 | new → fixed | verification V-7, V-9, V-11 | A-75 | maldun |\n"
        + "| 0 | 2026-12-24 | REQ-RQR-060 to 062 | new → open | verification V-7, V-9, V-11 | A-75 | maldun |\n",
    )
    texts[binding] = text
    text = handover.read_text(encoding="utf-8")
    start = text.index("1. **Amendment batch**")
    end = text.index("\n", start)
    texts[handover] = (
        text[:start]
        + "1. **Amendment batch**: done. A-75 is signed and installed (`staging/a75/`), 12 acceptance"
        " cases are red until the fix task. Several bases of a requirement belong to the overlay,"
        " later: `goals/G-OVERLAY.INHERIT/goal.md`."
        + text[end:]
    )
    for path, content in texts.items():
        path.write_text(content, encoding="utf-8")
        print(f"changed: {path}")
    shutil.copy(__file__, SPEC / "staging/a75/followup.py")


main()
