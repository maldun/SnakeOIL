"""Install A-94: `redefines` may name a class that inherits the member. Run by maldun.

python3 specs/snakeoil/staging/a94/install.py [--check]

Run from the root of the worktree. `--check` reads only. It writes nothing if one place
is not as expected, and can be run a second time without harm.
"""

import pathlib
import sys

ROOT = pathlib.Path.cwd()
SPEC = ROOT / "specs" / "snakeoil"
HERE = pathlib.Path(__file__).resolve().parent
REQS = SPEC / "nodes/N-2-reader/nodes/N-2.1-structure-reader/requirements.md"
TESTSPEC = SPEC / "test-spec.md"
TESTS = ROOT / "tests" / "acceptance" / "reader"

# (file, old text, new text)
REPLACE = [
    (REQS, "is no general type of the owner class, or has no such part member, then",
     "is no general type of the owner class, or neither declares nor inherits such a part member, then"),
    (REQS, "Example: `redefines(Engine.cyl)` in a class that does not derive from Engine.\n",
     "Example: `redefines(Engine.cyl)` in a class that does not derive from Engine. The inherited member is the one that Python finds (A-87). Example: `redefines(Sport.engine)`, where `Sport` derives from `Car` and `Car` declares `engine`.\n"),
    (TESTSPEC, "and `redefines(Vehicle.nothing)` | one error each naming the member and its line |",
     "and `redefines(Vehicle.nothing)`; another model with `redefines(Sport.engine)`, where Sport inherits `engine` from Car | one error each naming the member and its line; the other model: no problem, and the usage redefines `engine` as with `redefines(Car.engine)` |"),
    (TESTSPEC, "at line 20 in a class derived from Vehicle\n- When: it is read\n- Then: one error naming x at line 15 and one naming y at line 20\n",
     "at line 20 in a class derived from Vehicle; in another model `redefines(Sport.engine)` in a class derived from Sport, which inherits `engine` from Car\n- When: each is read\n- Then: one error naming x at line 15 and one naming y at line 20; the other model has no problem, and its usage redefines `engine` as with `redefines(Car.engine)`\n"),
]
# (test file, tests that go to its end)
APPEND = [(TESTS / "test_read_structure_slice7.py", HERE / "tc_srd_070.txt")]


def main() -> None:
    """Check every place, then write all files."""
    check = "--check" in sys.argv[1:]
    if not REQS.is_file():
        sys.exit("run from the root of the worktree")
    texts: dict[pathlib.Path, str] = {}
    problems = []
    for path, old, new in REPLACE:
        text = texts.setdefault(path, path.read_text("utf-8"))
        if text.count(new) == 1:
            continue
        if text.count(old) == 1:
            texts[path] = text.replace(old, new)
        else:
            problems.append(f"{path.relative_to(ROOT)}: {old}")
    for path, source in APPEND:
        text = texts.setdefault(path, path.read_text("utf-8"))
        block = source.read_text("utf-8")
        name = block.partition("def ")[2].partition("(")[0]
        if block in text:
            continue
        if name in text:
            problems.append(f"{path.relative_to(ROOT)}: {name} exists and differs")
        else:
            texts[path] = text.rstrip("\n") + "\n\n\n" + block
    for problem in problems:
        print("PROBLEM:", problem)
    if problems:
        sys.exit(1)
    for path, new in texts.items():
        changed = new != path.read_text("utf-8")
        print("change" if changed else "same  ", path.relative_to(ROOT))
        if changed and not check:
            path.write_text(new, "utf-8")


main()
