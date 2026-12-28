"""IF-002 v13: the fields of A-88 and A-89 in the contract. Run by maldun.

python3 specs/snakeoil/staging/if002-v13/install.py [--check]

Run from the repository root of the worktree. It can be run a second time without harm.
"""

import pathlib
import sys

PATH = pathlib.Path("contracts/IF-002-structure-model.md")
EDITS = [
    ("# IF-002 – structure model, v11", "# IF-002 – structure model, v13"),
    ("Perform (v3) or Binding (v11)]", "Perform (v3), Binding (v11) or AssertConstraint (v12)]"),
    (
        "bound: tuple (member name, attribute name) or None (v11, default None) |",
        "bound: tuple (member name, attribute name) or None (v11, default None); "
        "formula: expression of IF-006 or None (v12, default None; the value given by `Expression(lambda g: ...)`) |",
    ),
    (
        "| Binding (v11) |",
        "| AssertConstraint (v12) | name: str or None; formula: expression of IF-006; line: int; doc: list[str] "
        "(v13, default empty; the lines of the docstring of the method form) (`assert_constraint(...)`; the paths of "
        "the formula start at the part) |\n| Binding (v11) |",
    ),
    (
        "A value written on a part or port member (`Motor()`) is not recorded.",
        "A value written on a part or port member (`Motor()`) is not recorded. Version 12 adds the asserted relation "
        "and the formula of an attribute (A-88); version 13 the documentation of a relation (A-89).",
    ),
]


def main() -> None:
    if not PATH.is_file():
        sys.exit("run from the repository root")
    text = PATH.read_text("utf-8")
    for old, new in EDITS:
        if new in text:
            continue
        if text.count(old) != 1:
            sys.exit(f"PROBLEM: not found once: {old[:60]}")
        text = text.replace(old, new)
    changed = text != PATH.read_text("utf-8")
    print("change" if changed else "same  ", PATH)
    if changed and "--check" not in sys.argv[1:]:
        PATH.write_text(text, "utf-8")


main()
