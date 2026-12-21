"""TC-RQR-018 under A-24: its misspelled `constrant` is an error now (REQ-RQR-030).

The check keeps its intent (no constraint gives a warning) with a class that has none; the
misspelled case moves to TC-RQR-032. Prints the diff; does nothing if already applied.
"""

import difflib
import sys
from pathlib import Path

PATH = Path("tests/acceptance/reader/test_requirement_problems_a04.py")
CHANGES = [
    (
        "    Example: class `C` at line 22 with a misspelled `constrant`.\n",
        "    Example: class `C` at line 22 with a subject and nothing else.\n",
    ),
    (
        "    # Given a requirement class with a misspelled constraint\n",
        "    # Given a requirement class without a constraint\n",
    ),
    (
        r"""    body = '@requirement(id="R1")\nclass C:\n    subject = T\n    constrant = lambda t: t.target > 0\n'""",
        r"""    body = '@requirement(id="R1")\nclass C:\n    subject = T\n'""",
    ),
]

old = PATH.read_text(encoding="utf-8")
if all(new in old and before not in old for before, new in CHANGES):
    print("TC-RQR-018 is already changed")
    raise SystemExit(0)
text = old
for before, new in CHANGES:
    if text.count(before) != 1:
        sys.exit(f"{PATH} is not as expected; nothing changed")
    text = text.replace(before, new)
sys.stdout.writelines(
    difflib.unified_diff(
        old.splitlines(True), text.splitlines(True), str(PATH), str(PATH)
    )
)
if "--check" not in sys.argv:
    PATH.write_text(text, encoding="utf-8")
