"""Install A-99: a mark below a class that renamed one declaration, and a class hidden by a member. Run by maldun.

python3 specs/snakeoil/staging/a99/install.py [--check]

Run from the root of the worktree. `--check` reads only. It writes nothing if one place
is not as expected, and can be run a second time without harm.
"""

import pathlib
import sys

ROOT = pathlib.Path.cwd()
SPEC = ROOT / "specs" / "snakeoil"
HERE = pathlib.Path(__file__).resolve().parent
STAGING = HERE.parent
WRITER = SPEC / "nodes/N-3-writer/nodes/N-3.1-structure-writer/requirements.md"
TESTSPEC = SPEC / "test-spec.md"
TESTREQS = SPEC / "test-requirements.md"
TESTS = ROOT / "tests"
AMENDMENT = SPEC / "amendment-a99-mark-renamed-once-and-hidden-class.md"
SIGNED = "text and rationale changed by A-99, signed by maldun 2026-12-29"

TEXT_END = (
    "with the package in front if that class is defined in another file.\n- Rationale:"
)
TEXT_NEW = (
    "with the package in front if that class is defined in another file. If the first "
    "name of the written mark is also the name of a member of the part that holds the "
    "mark, then the StructureWriter shall write the mark from the root of the "
    "namespace, with `$::` in front.\n- Rationale:"
)
RATIONALE_END = "is written `part y : F redefines Car::engine;` (A-98).\n- Parent:"
RATIONALE_NEW = (
    "is written `part y : F redefines Car::engine;` (A-98). Example: `w: F = "
    "redefines(Car.engine)` in `Z(X, Van)`, where `X(Truck, Car)` redefined the "
    "member of `Car` and still hands down the `engine` of `Truck`, is written `part w "
    ": F redefines Car::engine;`; a class that renamed one member of a name hands "
    "down the same name from its other general types (A-99). Example: `part y : F "
    "redefines $::m::Car::engine;` where `Truck` has a member `Car` (A-99).\n- Parent:"
)
ROW_094_END = "(none in the diamond) | exact |\n"
SCENARIO_094_END = "` in the diamond\n"

# (file, heading of the item or "" for the whole file, old text, new text)
REPLACE = [
    (WRITER, "### REQ-SWR-043 ", TEXT_END, TEXT_NEW),
    (WRITER, "### REQ-SWR-043 ", RATIONALE_END, RATIONALE_NEW),
    (
        WRITER,
        "### REQ-SWR-043 ",
        "TC-SWR-093, TC-SWR-094\n",
        "TC-SWR-093, TC-SWR-094, TC-SWR-095\n",
    ),
    (
        WRITER,
        "### REQ-SWR-043 ",
        "text and rationale changed by A-98, signed by maldun 2026-12-28\n",
        "text and rationale changed by A-98, signed by maldun 2026-12-28; "
        + SIGNED
        + "\n",
    ),
    (
        WRITER,
        "",
        "TC-SWR-093, TC-SWR-094 | Draft |",
        "TC-SWR-093, TC-SWR-094, TC-SWR-095 | Draft |",
    ),
    (
        TESTSPEC,
        "",
        "models of TC-SWR-093 and TC-SWR-094 | the pilot",
        "models of TC-SWR-093, TC-SWR-094 and TC-SWR-095 | the pilot",
    ),
    (
        TESTSPEC,
        "### TC-STR-051 ",
        "and the models of TC-SWR-093 and TC-SWR-094 (the two files together)\n",
        "and the models of TC-SWR-093, TC-SWR-094 and TC-SWR-095 (the two files together)\n",
    ),
    (
        TESTSPEC,
        "",
        ROW_094_END,
        ROW_094_END
        + "| TC-SWR-095 | REQ-SWR-043 | end-to-end | 1 | a class `Z` below `X(Truck, Car)` that redefined only the member of `Car` (`Z(X, Van)`, `X(Sport, Truck)` with `Z(X, Car)`, a class between, and over two files), and a class `X` whose general types or whose member are named like the class or the package in the mark (`Truck` with a member `Car`, with the general types in both orders, and with `Car` in another file and a member `cars`) | `part w : F redefines Car::engine;`, `part w : F redefines cars::Car::engine;`, `part y : F redefines $::m::Car::engine;` and `part y : F redefines $::cars::Car::engine;`; exit code 0; every message is a warning | exact |\n",
    ),
    (
        TESTSPEC,
        "",
        SCENARIO_094_END,
        SCENARIO_094_END
        + "\n### TC-SWR-095 – A class that renamed one declaration, and a class hidden by a member\n"
        "- Verifies: REQ-SWR-043\n"
        "- Given: `Car` with `engine: E`, `Truck` with `engine: attribute[float]`, `Van(Car)`, `X(Truck, Car)` with `y: F = redefines(Car.engine)` and `Z(X, Van)` with `w: F = redefines(Car.engine)`; the same with `Sport(Car)` renaming `engine`, `X(Sport, Truck)`, `redefines(Sport.engine)` and `Z(X, Car)`; with `Mid(X)` between `X` and `Z`; with `Car`, `Truck`, `Van` and `X` in `cars.pyoil` and `Z` in a second file that imports four; and `Truck` with a member `Car: E` and `X(Car, Truck)` or `X(Truck, Car)` with `y: F = redefines(Car.engine)`; and `Car` in `cars.pyoil` with a member `cars: F` in `Truck`\n"
        "- When: each is translated\n"
        "- Then: exit code 0, every message a warning; `part def Z` holds `part w : F redefines Car::engine;` (over two files `redefines cars::Car::engine;`), `part def X` keeps `part y : F redefines Car::engine;`, and in the hidden models `part y : F redefines $::m::Car::engine;` (with `Car` in another file `redefines $::cars::Car::engine;`)\n",
    ),
    (
        TESTREQS,
        "### TR-CON-010 ",
        "TC-SWR-093, TC-SWR-094\n",
        "TC-SWR-093, TC-SWR-094, TC-SWR-095\n",
    ),
    (AMENDMENT, "", "a member (proposed)\n", "a member (approved)\n"),
    (AMENDMENT, "", "\nStatus: proposed. ", "\nStatus: approved. "),
]
# (file, its new text, the text it may have now besides none)
NEW = [
    (
        TESTS / "helpers/renamed_models.py",
        HERE / "renamed_models.py",
        STAGING / "a98b/renamed_models.py",
    ),
    (
        TESTS / "acceptance/translate/test_mark_renamed_once.py",
        HERE / "test_mark_renamed_once.py",
        None,
    ),
    (
        TESTS / "acceptance/reference/test_declared_again_renamed_pilot.py",
        HERE / "test_declared_again_renamed_pilot.py",
        STAGING / "a98/test_declared_again_renamed_pilot.py",
    ),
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
                problems.append(
                    f"{path.relative_to(ROOT)} exists and is not the A-98 copy"
                )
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
