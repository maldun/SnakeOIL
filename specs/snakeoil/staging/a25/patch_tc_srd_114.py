"""TC-SRD-114 under A-25: `@snakeoil.private` is a mark now (REQ-SRD-119).

The case "attribute form" keeps its intent (a dotted name that is no mark is an error) with
the module `typing`. Prints the diff; does nothing if already applied.
"""

import difflib
import sys
from pathlib import Path

PATH = Path("tests/acceptance/reader/test_read_structure_a24.py")
CHANGES = [
    (
        (
            '            "@snakeoil.private\\nclass Box(Part):\\n    pass\\n",\n'
            '            "@snakeoil.private",\n'
        ),
        (
            '            "@typing.private\\nclass Box(Part):\\n    pass\\n",\n'
            '            "@typing.private",\n'
        ),
    ),
    (
        "    Example: `@snakeoil.private` on a part is one error naming Box.\n",
        "    Example: `@typing.private` on a part is one error naming Box.\n",
    ),
]

old = PATH.read_text(encoding="utf-8")
if all(new in old and before not in old for before, new in CHANGES):
    print("TC-SRD-114 is already changed")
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
