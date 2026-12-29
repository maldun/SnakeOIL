"""Install A-98: the plain name in a mark has to reach the part from the declaration the mark names. Run by maldun.

python3 specs/snakeoil/staging/a98/install.py [--check]

Run from the root of the worktree. `--check` reads only. It writes nothing if one place
is not as expected, and can be run a second time without harm.
"""

import pathlib
import sys

ROOT = pathlib.Path.cwd()
SPEC = ROOT / "specs" / "snakeoil"
HERE = pathlib.Path(__file__).resolve().parent
OLD = HERE.parent / "a97"
WRITER = SPEC / "nodes/N-3-writer/nodes/N-3.1-structure-writer/requirements.md"
TESTSPEC = SPEC / "test-spec.md"
TESTREQS = SPEC / "test-requirements.md"
TESTS = ROOT / "tests"
AMENDMENT = SPEC / "amendment-a98-mark-reaches-from-the-named-declaration.md"
SIGNED = "changed by A-98, signed by maldun 2026-12-28"

OLD_TEXT = (
    "If no general type of the part that holds the mark hands down the name, then the "
    "StructureWriter shall write the name with the class that declares it, with the "
    "package in front if that class is defined in another file.\n"
)
NEW_TEXT = (
    "If no general type of the part that holds the mark hands down the name, or one "
    "hands down the name from a class that is neither the class that declares the "
    "member nor derives from it, then the StructureWriter shall write the name with the "
    "class that declares it, with the package in front if that class is defined in "
    "another file.\n"
)
RATIONALE_END = "is written `part y : F redefines Car::engine;` (A-97).\n"
ROW_093_END = "in two files, imported or not, no message | exact |\n"
SCENARIO_093_END = "in two files, whether or not `X` imports `Car`\n"
ROW_051 = (
    "| the three models of TC-SWR-092 and the models of TC-SWR-093 | the pilot accepts "
    "each result without an error or a warning | exact |\n"
)

# (file, heading of the item or "" for the whole file, old text, new text)
REPLACE = [
    (WRITER, "### REQ-SWR-043 ", OLD_TEXT, NEW_TEXT),
    (WRITER, "### REQ-SWR-043 ", RATIONALE_END, RATIONALE_END.rstrip("\n")
     + " Example: `y: F = redefines(Sport.engine)` in `X(Sport, Truck)`, where `Truck` "
     "declares its own `engine`, is written `part y : F redefines Car::engine;` (A-98).\n"),
    (WRITER, "### REQ-SWR-043 ", "- Verified by: TC-SWR-047, TC-SWR-092, TC-SWR-093\n",
     "- Verified by: TC-SWR-047, TC-SWR-092, TC-SWR-093, TC-SWR-094\n"),
    (WRITER, "### REQ-SWR-043 ", "text and rationale changed by A-97, signed by maldun 2026-12-28\n",
     "text and rationale changed by A-97, signed by maldun 2026-12-28; text and rationale " + SIGNED + "\n"),
    (WRITER, "",
     "| TC-SWR-047, TC-SWR-092, TC-SWR-093 | Draft |",
     "| TC-SWR-047, TC-SWR-092, TC-SWR-093, TC-SWR-094 | Draft |"),
    (TESTSPEC, "", ROW_051,
     "| the three models of TC-SWR-092 and the models of TC-SWR-093 and TC-SWR-094 | the pilot accepts "
     "each result without an error or a warning | exact |\n"),
    (TESTSPEC, "### TC-STR-051 ", "and the models of TC-SWR-093 (the two files together)\n",
     "and the models of TC-SWR-093 and TC-SWR-094 (the two files together)\n"),
    (TESTSPEC, "", ROW_093_END, ROW_093_END
     + "| TC-SWR-094 | REQ-SWR-043 | end-to-end | 1 | a class `X` with two general types, `Sport` (or `Car`) and an unrelated `Truck` that has its own `engine`, and a mark that names the member of `Car`: in one file, with the general types the other way round, without a renaming, in two files, and a diamond in which `Van(Car)` still hands `engine` down | `part y : F redefines Car::engine;` in one file, `part y : F redefines cars::Car::engine;` in two files, and `part y : F redefines engine;` in the diamond; exit code 0; the only message is the warning that `X` inherits `engine` twice (none in the diamond) | exact |\n"),
    (TESTSPEC, "", SCENARIO_093_END, SCENARIO_093_END
     + "\n### TC-SWR-094 – A mark whose plain name would reach another member\n"
     "- Verifies: REQ-SWR-043\n"
     "- Given: `class Car(Part)` with `engine: E`, `class Sport(Car)` with `v8: F = redefines(Car.engine)`, `class Truck(Part)` with `engine: attribute[float]`, and `class X`: `X(Sport, Truck)` with `y: F = redefines(Sport.engine)`; `X(Truck, Sport)` the same; `X(Truck, Car)` with `Car` not renamed and `y: F = redefines(Car.engine)`; `Car`, `Sport` and `Truck` in `cars.pyoil` and `X(Sport, Truck)` in a second file that imports `F`, `Sport` and `Truck`; and `X(Sport, Van)` with `Van(Car)` and `y: F = redefines(Car.engine)`\n"
     "- When: each is translated\n"
     "- Then: exit code 0; the translator warns that `X` inherits `engine` twice, except in the diamond where there is no message; `part def X` holds `part y : F redefines Car::engine;` in the first three, `part y : F redefines cars::Car::engine;` over two files, and `part y : F redefines engine;` in the diamond\n"),
    (TESTREQS, "### TR-CON-010 ", "TC-SWR-092, TC-SWR-093\n", "TC-SWR-092, TC-SWR-093, TC-SWR-094\n"),
    (AMENDMENT, "", "names (proposed)\n", "names (approved)\n"),
    (AMENDMENT, "", "\nStatus: proposed. ", "\nStatus: approved. "),
]
# (file, its new text, the text it may have now besides none)
NEW = [
    (TESTS / "helpers/renamed_models.py", HERE / "renamed_models.py", OLD.parent / "a97b/renamed_models.py"),
    (TESTS / "acceptance/translate/test_mark_not_reached.py", HERE / "test_mark_not_reached.py", None),
    (TESTS / "acceptance/reference/test_declared_again_renamed_pilot.py",
     HERE / "test_declared_again_renamed_pilot.py", OLD / "test_declared_again_renamed_pilot.py"),
]


def item(text: str, heading: str) -> tuple[int, int]:
    """Where the item with this heading starts and ends; the whole text without one."""
    if not heading:
        return 0, len(text)
    if text.count(f"\n{heading}") != 1:
        return 0, 0
    start = text.index(f"\n{heading}") + 1
    end = text.find("\n### ", start)
    return start, len(text) if end < 0 else end + 1


def main() -> None:
    """Check every place, then write all files."""
    check = "--check" in sys.argv[1:]
    if not TESTSPEC.is_file():
        sys.exit("run from the root of the worktree")
    texts: dict[pathlib.Path, str] = {}
    problems = []
    for path, heading, old, new in REPLACE:
        text = texts.setdefault(path, path.read_text("utf-8"))
        start, end = item(text, heading)
        part = text[start:end]
        if part.count(new) == 1:
            continue
        if part.count(old) == 1:
            texts[path] = text[:start] + part.replace(old, new) + text[end:]
        else:
            problems.append(f"{path.relative_to(ROOT)} {heading}: {old}")
    for path, source, before in NEW:
        text = source.read_text("utf-8")
        if path.exists():
            now = path.read_text("utf-8")
            known = before is not None and now == before.read_text("utf-8")
            if now != text and not known:
                problems.append(f"{path.relative_to(ROOT)} exists and is not the A-97 copy")
        texts[path] = text
    for problem in problems:
        print("PROBLEM:", problem)
    if problems:
        sys.exit(1)
    for path, new in texts.items():
        changed = not path.exists() or new != path.read_text("utf-8")
        print("change" if changed else "same  ", path.relative_to(ROOT))
        if changed and not check:
            path.write_text(new, "utf-8")


main()
