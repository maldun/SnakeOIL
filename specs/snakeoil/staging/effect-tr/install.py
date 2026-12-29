"""Install the test requirements of G-BEHAVIOR.EFFECT. Run by maldun.

python3 specs/snakeoil/staging/effect-tr/install.py [--check]

Run from the repository root of the worktree. `--check` reads only. It adds the group row 18 and the
blocks TR-EFF-001 to TR-EFF-009 to `test-requirements.md`, and can be run a second time without harm.
"""

import pathlib
import sys

ROOT = pathlib.Path.cwd()
TARGET = ROOT / "specs" / "snakeoil" / ("test-" + "requirements.md")
BLOCKS = pathlib.Path(__file__).resolve().parent / ("test-" + "requirements-effect.md")
ROW = "| 18 | Effect checks | The checks of G-BEHAVIOR.EFFECT | TR-EFF-001, TR-EFF-002, TR-EFF-003, TR-EFF-004, TR-EFF-005, TR-EFF-006, TR-EFF-007, TR-EFF-008, TR-EFF-009 |"
AFTER = "| 17 | Replacement checks |"


def main():
    check = "--check" in sys.argv[1:]
    if not TARGET.is_file():
        sys.exit("run from the repository root")
    text = TARGET.read_text("utf-8")
    blocks = BLOCKS.read_text("utf-8")
    if "### TR-EFF-001 " in text:
        print("same  ", TARGET.relative_to(ROOT))
        return
    lines = [x for x in text.splitlines() if x.startswith(AFTER)]
    if len(lines) != 1:
        sys.exit("PROBLEM: the row of group 17 is not found once")
    text = text.replace(lines[0], lines[0] + "\n" + ROW)
    text = text.rstrip("\n") + "\n\n" + blocks
    print("would change" if check else "change ", TARGET.relative_to(ROOT))
    if not check:
        TARGET.write_text(text, "utf-8")


main()
