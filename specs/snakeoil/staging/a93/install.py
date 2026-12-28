"""Install A-93: a requirement may not hide an import. Run by maldun.

python3 specs/snakeoil/staging/a93/install.py [--check]

Run from the root of the worktree. `--check` reads only. It writes nothing if one place
is not as expected, and can be run a second time without harm.
"""

import pathlib
import sys

ROOT = pathlib.Path.cwd()
SPEC = ROOT / "specs" / "snakeoil"
HERE = pathlib.Path(__file__).resolve().parent
REQS = SPEC / "requirements.md"
TESTSPEC = SPEC / "test-spec.md"
TESTS = ROOT / "tests" / "acceptance" / "translate"
TABLE = "## Joint amendments\n| ID | Requirement | Agreed by | Date |\n|---|---|---|---|"

# (file, old text, new text)
REPLACE = [
    (REQS, "If a model file gives a class or a usage the name of a module that the file imports, then",
     "If a model file gives a class, a usage, a requirement or the id of a requirement the name of a module that the file imports, then"),
    (REQS, "If a model file defines a class with a name that it also imports, then the SnakeOILSystem shall report an error naming the name, the module and the line of the class.",
     "If a model file defines a class or a requirement with a name that it also imports, or gives a requirement such a name as id, then the SnakeOILSystem shall report an error naming the name, the module and the line of the definition."),
    (TESTSPEC, "in another `class engine(Part)`; each is translated | an error at the line of the usage or the class naming `engine` |",
     "in another `class engine(Part)`, in a third a requirement function `engine`, in a fourth a requirement with the id `engine`; each is translated | an error at the line of the usage, the class or the requirement naming `engine` |"),
    (TESTSPEC, "in another `class engine(Part)`\n- When: each is translated\n- Then: an error at the line of the usage or the class naming `engine`\n",
     "in another `class engine(Part)`, in a third a requirement function `engine`, in a fourth a requirement with the id `engine`\n- When: each is translated\n- Then: an error at the line of the usage, the class or the requirement naming `engine`\n"),
    (TESTSPEC, "once above and once below its use; each is translated | one error at the line of the class naming `Engine` and `engine` |",
     "once above and once below its use; the same import with a requirement function `Engine`, and with a requirement with the id `Engine`; each is translated | one error at the line of the class or the requirement naming `Engine` and `engine` |"),
    (TESTSPEC, "once above and once below its use\n- When: each is translated\n- Then: one error at the line of the class naming `Engine` and `engine`\n",
     "once above and once below its use; the same import with a requirement function `Engine`, and with a requirement with the id `Engine`\n- When: each is translated\n- Then: one error at the line of the class or the requirement naming `Engine` and `engine`\n"),
    (SPEC / "goals/G-IMPORT/goal.md", TABLE,
     TABLE + "\n| A-93 | REQ-IMP-013, REQ-IMP-017 (requirements and their ids too; G-IMPORT.PAIR) | maldun | 2026-12-28 |"),
]
# (test file, tests that go to its end)
APPEND = [
    (TESTS / "test_import_faults.py", HERE / "tc_imp_013.txt"),
    (TESTS / "test_import_names.py", HERE / "tc_imp_017.txt"),
]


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
