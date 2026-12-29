"""Install A-97: a mark that names a class above the one that renamed the member. Run by maldun.

python3 specs/snakeoil/staging/a97/install.py [--check]

Run from the root of the worktree. `--check` reads only. It writes nothing if one place
is not as expected, and can be run a second time without harm.
"""

import pathlib
import sys

ROOT = pathlib.Path.cwd()
SPEC = ROOT / "specs" / "snakeoil"
HERE = pathlib.Path(__file__).resolve().parent
OLD = HERE.parent / "a96"
WRITER = SPEC / "nodes/N-3-writer/nodes/N-3.1-structure-writer/requirements.md"
TESTSPEC = SPEC / "test-spec.md"
TESTREQS = SPEC / "test-requirements.md"
TESTS = ROOT / "tests"
SIGNED = "changed by A-97, signed by maldun 2026-12-28"

OLD_TEXT = (
    "If the class named in the mark hands down the name no longer, then the "
    "StructureWriter shall write the name with the class that declares it.\n"
)
NEW_TEXT = (
    "If no general type of the part that holds the mark hands down the name, then the "
    "StructureWriter shall write the name with the class that declares it, with the "
    "package in front if that class is defined in another file.\n"
)
RATIONALE_END = "leaves the pilot's warning about the other type (T-89).\n"
ROW_092_END = "`part y : F redefines G::e;`, no message | exact |\n"
SCENARIO_092_END = (
    "`part :>> cars::G::e : F;` and `part y : F redefines G::e;`\n"
)
ROW_051 = (
    "| the three models of TC-SWR-092 | the pilot accepts each result without an error "
    "or a warning | exact |\n"
)

# (file, heading of the item or "" for the whole file, old text, new text)
REPLACE = [
    (WRITER, "### REQ-SWR-043 ", OLD_TEXT, NEW_TEXT),
    (WRITER, "### REQ-SWR-043 ", RATIONALE_END, RATIONALE_END.rstrip("\n")
     + " Example: `y: F = redefines(Car.engine)` in `X(Sport)`, where `Sport` has "
     "`v8: F = redefines(Car.engine)`, is written `part y : F redefines Car::engine;` (A-97).\n"),
    (WRITER, "### REQ-SWR-043 ", "- Verified by: TC-SWR-047, TC-SWR-092\n",
     "- Verified by: TC-SWR-047, TC-SWR-092, TC-SWR-093\n"),
    (WRITER, "### REQ-SWR-043 ", "text changed by A-96, signed by maldun 2026-12-28\n",
     "text changed by A-96, signed by maldun 2026-12-28; text and rationale " + SIGNED + "\n"),
    (WRITER, "",
     "| REQ-SWR-043 | low | REQ-WRT-009 | StructureWriter | – | – | TC-SWR-047, TC-SWR-092 | Draft |",
     "| REQ-SWR-043 | low | REQ-WRT-009 | StructureWriter | – | – | TC-SWR-047, TC-SWR-092, TC-SWR-093 | Draft |"),
    (TESTSPEC, "", ROW_051,
     "| the three models of TC-SWR-092 and the models of TC-SWR-093 | the pilot accepts "
     "each result without an error or a warning | exact |\n"),
    (TESTSPEC, "### TC-STR-051 ", "- Given: the three models of TC-SWR-092\n",
     "- Given: the three models of TC-SWR-092 and the models of TC-SWR-093 (the two files together)\n"),
    (TESTSPEC, "", ROW_092_END, ROW_092_END
     + "| TC-SWR-093 | REQ-SWR-043 | end-to-end | 1 | a class `Sport` that redefines an inherited part under another name, and a class `X` below it with a mark that names the class above: in one file, in two files with the class not imported, and with it imported | `part y : F redefines Car::engine;`, `part y : F redefines cars::Car::engine;` and `part y : F redefines Car::engine;`, no message | exact |\n"),
    (TESTSPEC, "", SCENARIO_092_END, SCENARIO_092_END
     + "\n### TC-SWR-093 – A mark above the class that renamed the member\n"
     "- Verifies: REQ-SWR-043\n"
     "- Given: `class Car(Part)` with `engine: E`, `class Sport(Car)` with `v8: F = redefines(Car.engine)`, and `class X(Sport)` with `y: F = redefines(Car.engine)`: in one file; `Car` and `Sport` in `cars.pyoil` and `X` in a second file that imports only `F` and `Sport` (the mark is `redefines(Sport.engine)`); the same, but the file of `X` also imports `Car` and names it in the mark\n"
     "- When: each is translated\n"
     "- Then: exit code 0 and no message; `part def X` holds `part y : F redefines Car::engine;`, `part y : F redefines cars::Car::engine;` and `part y : F redefines Car::engine;`\n"),
    (TESTREQS, "### TR-CON-010 ", "TC-STR-051, TC-SWR-092\n", "TC-STR-051, TC-SWR-092, TC-SWR-093\n"),
]
# (file, its new text, the text it may have now besides none)
NEW = [
    (TESTS / "helpers/renamed_models.py", HERE / "renamed_models.py", OLD / "renamed_models.py"),
    (TESTS / "acceptance/translate/test_mark_above_renaming.py", HERE / "test_mark_above_renaming.py", None),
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
                problems.append(f"{path.relative_to(ROOT)} exists and is not the A-96 copy")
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
