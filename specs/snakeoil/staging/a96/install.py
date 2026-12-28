"""Install A-96: a name declared again below a class that renamed it. Run by maldun.

python3 specs/snakeoil/staging/a96/install.py [--check]

Run from the root of the worktree. `--check` reads only. It writes nothing if one place
is not as expected, and can be run a second time without harm.
"""

import pathlib
import sys

ROOT = pathlib.Path.cwd()
SPEC = ROOT / "specs" / "snakeoil"
HERE = pathlib.Path(__file__).resolve().parent
TOP = SPEC / "requirements.md"
READER = SPEC / "nodes/N-2-reader/nodes/N-2.1-structure-reader/requirements.md"
WRITER = SPEC / "nodes/N-3-writer/nodes/N-3.1-structure-writer/requirements.md"
TESTSPEC = SPEC / "test-spec.md"
TESTREQS = SPEC / "test-requirements.md"
BINDING = SPEC / "binding-map.md"
AMENDMENT = SPEC / "amendment-a96-old-name-below-another-name.md"
TESTS = ROOT / "tests"
SIGNED = "changed by A-96, signed by maldun 2026-12-28"
BATCH = "- History: new by A-92, signed by maldun 2026-12-27; Approved in batch in Emacs on 2026-12-28\n"

ROW_091 = "| TC-SWR-091 | REQ-SWR-072 | contract | 1 | a built structure model | both forms of `:>>` | exact |\n"
ROW_050_END = "the number is written `default =`, the bound end `=`; the pilot accepts both without a warning | exact |\n"
SCENARIO_050_END = "- Then: the number is written `default =`, the bound end `=`; the pilot accepts both without a warning\n"
SCENARIO_091_END = "- Then: the lines are `attribute :>> x : Real;` and `attribute :>> A::y, B::y : Real;`\n"

# (file, heading of the item or "" for the whole file, old text, new text)
REPLACE = [
    (READER, "### REQ-SRD-138 ",
     "shall record the general types from which it is replaced.\n",
     "shall record the general types from which it is replaced. If a general type hands down the name no longer, because a class redefined the member under another name, then the StructureReader shall record the class that declares the member in its place.\n"),
    (READER, "### REQ-SRD-138 ", "- Verified by: TC-SRD-138\n", "- Verified by: TC-SRD-138, TC-SWR-092\n"),
    (READER, "### REQ-SRD-138 ", BATCH, BATCH.rstrip("\n") + f"; text {SIGNED}\n"),
    (WRITER, "### REQ-SWR-072 ",
     "as `:>> name`, and with several as `:>> A::name, B::name`.\n",
     "as `:>> name`, with several as `:>> A::name, B::name`, and with a replaced type that is no direct general type as `:>> G::name`, with the package in front if G is defined in another file.\n"),
    (WRITER, "### REQ-SWR-072 ",
     "- Rationale: Both forms are accepted by the pilot (tried 2026-12-27).\n",
     "- Rationale: All forms are accepted by the pilot (tried 2026-12-27 and 2026-12-28). `:>> name` alone is rejected where a class in between redefined the member under another name. Example: `part :>> cars::G::e : F;`.\n"),
    (WRITER, "### REQ-SWR-072 ", "- Verified by: TC-SWR-091\n", "- Verified by: TC-SWR-091, TC-SWR-092\n"),
    (WRITER, "### REQ-SWR-072 ", BATCH, BATCH.rstrip("\n") + f"; text and rationale {SIGNED}\n"),
    (WRITER, "### REQ-SWR-043 ",
     "from several general types (REQ-SWR-072).\n",
     "from several general types (REQ-SWR-072). If the class named in the mark hands down the name no longer, then the StructureWriter shall write the name with the class that declares it.\n"),
    (WRITER, "### REQ-SWR-043 ", "- Verified by: TC-SWR-047\n", "- Verified by: TC-SWR-047, TC-SWR-092\n"),
    (WRITER, "### REQ-SWR-043 ",
     "by A-95, signed by maldun 2026-12-28\n",
     f"by A-95, signed by maldun 2026-12-28; text {SIGNED}\n"),
    (WRITER, "",
     "| REQ-SWR-043 | low | REQ-WRT-009 | StructureWriter | – | – | TC-SWR-047 | Draft |",
     "| REQ-SWR-043 | low | REQ-WRT-009 | StructureWriter | – | – | TC-SWR-047, TC-SWR-092 | Draft |"),
    (TOP, "### REQ-STR-048 ", "- Verified by: TC-STR-048\n", "- Verified by: TC-STR-048, TC-STR-051\n"),
    (TOP, "### REQ-STR-048 ", BATCH, BATCH.rstrip("\n") + "; TC-STR-051 added by A-96, signed by maldun 2026-12-28\n"),
    (BINDING, "", "| TC-STR-048 | fixed |", "| TC-STR-048, TC-STR-051 | fixed |"),
    (BINDING, "", "| TC-SRD-138 | fixed |", "| TC-SRD-138, TC-SWR-092 | fixed |"),
    (BINDING, "", "| TC-SWR-091 | fixed |", "| TC-SWR-091, TC-SWR-092 | fixed |"),
    (TESTSPEC, "", ROW_050_END, ROW_050_END
     + "| TC-STR-051 | REQ-STR-048 | end-to-end | 4 | the three models of TC-SWR-092 | the pilot accepts each result without an error or a warning | exact |\n"),
    (TESTSPEC, "", ROW_091, ROW_091
     + "| TC-SWR-092 | REQ-SRD-138, REQ-SWR-072, REQ-SWR-043 | end-to-end | 1 | a class that redefines an inherited part under another name, and a class below it that declares the old name again: in one file, in two files, and with a mark | `part :>> G::e : F;`, `part :>> cars::G::e : F;` and `part y : F redefines G::e;`, no message | exact |\n"),
    (TESTSPEC, "", SCENARIO_050_END, SCENARIO_050_END
     + "\n### TC-STR-051 – The old name below a class that renamed it\n"
     "- Verifies: REQ-STR-048\n"
     "- Given: the three models of TC-SWR-092\n"
     "- When: each is translated and the result is checked with the pilot, the two files together\n"
     "- Then: exit code 0; the pilot accepts each without an error or a warning\n"),
    (TESTSPEC, "", SCENARIO_091_END, SCENARIO_091_END
     + "\n### TC-SWR-092 – The declaring class is named\n"
     "- Verifies: REQ-SRD-138, REQ-SWR-072, REQ-SWR-043\n"
     "- Given: `class G(Part)` with `e: E`, `class L(G)` with `h: F = redefines(G.e)`, and `class N(L)`: with `e: F` in the same file; with `e: F` in a second file that imports only `F` and `L` from `cars`; with `y: F = redefines(L.e)` in the same file\n"
     "- When: each is translated\n"
     "- Then: exit code 0 and no message; `part def N` holds `part :>> G::e : F;`, `part :>> cars::G::e : F;` and `part y : F redefines G::e;`\n"),
    (TESTREQS, "### TR-CON-010 ", "TC-SRD-138, TC-SWR-091\n", "TC-SRD-138, TC-SWR-091, TC-STR-051, TC-SWR-092\n"),
    (TESTREQS, "### TR-RDF-001 ", "- Applies to: TC-STR-048, TC-STR-049, TC-STR-050\n",
     "- Applies to: TC-STR-048, TC-STR-049, TC-STR-050, TC-STR-051\n"),
    (AMENDMENT, "", "renamed it (proposed)\n", "renamed it (approved)\n"),
    (AMENDMENT, "", "\nStatus: proposed. ", "\nStatus: approved. "),
]
# (new file, its text)
NEW = [
    (TESTS / "helpers/renamed_models.py", HERE / "renamed_models.py"),
    (TESTS / "acceptance/translate/test_declared_again_renamed.py", HERE / "test_declared_again_renamed.py"),
    (TESTS / "acceptance/reference/test_declared_again_renamed_pilot.py", HERE / "test_declared_again_renamed_pilot.py"),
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
    if not TOP.is_file():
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
    for path, source in NEW:
        text = source.read_text("utf-8")
        if path.exists() and path.read_text("utf-8") != text:
            problems.append(f"{path.relative_to(ROOT)} exists and differs")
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
