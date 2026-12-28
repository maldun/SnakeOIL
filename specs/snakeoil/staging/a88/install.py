"""Install A-88: the red tests and the document changes. Run by maldun.

python3 specs/snakeoil/staging/a88/install.py [--check]

Run from the repository root of the worktree. `--check` reads only: it reports whether
every place to change is found. It can be run a second time without harm.
"""

import pathlib
import re
import sys

ROOT = pathlib.Path.cwd()
SPEC = ROOT / "specs" / "snakeoil"
TREE = pathlib.Path(__file__).resolve().parent / "tree"
NODES = SPEC / "nodes"
LIB = NODES / "N-1-language-lib" / "requirements.md"
READER = NODES / "N-2-reader" / "nodes" / "N-2.1-structure-reader" / "requirements.md"
WRITER = NODES / "N-3-writer" / "nodes" / "N-3.1-structure-writer" / "requirements.md"
HISTORY = "new by A-88, 2026-12-27"
CON = [f"TC-CON-0{n}" for n in range(31, 39)]

# id, title, level, subject, parent, checks, text, rationale
TOP = [
    ("REQ-SYN-076", "Asserted relation", "SnakeOILSystem", "HR-005", "TC-CON-031",
     "The SnakeOILSystem shall accept in a part class `assert_constraint(lambda g: formula)`, alone or assigned to a name, as a relation that holds for every such part.",
     "Variant 3. Example: `geared = assert_constraint(lambda g: g.gearbox.input_speed == g.ratio * g.motor.speed)`."),
    ("REQ-SYN-077", "Longer form of a relation", "SnakeOILSystem", "HR-005", "TC-CON-031",
     "The SnakeOILSystem shall accept in a part class a method with the parameter `self` under `@assert_constraint` as a relation with the name of the method, written with the statements that a constraint function of a requirement allows.",
     "A condition with a premise is easier to read as statements."),
    ("REQ-SYN-078", "Formula at a declaration", "SnakeOILSystem", "HR-005", "TC-CON-031",
     "The SnakeOILSystem shall accept `Expression(lambda g: formula)` as the value of an attribute of a part class as the value that the attribute always equals.",
     "A plain formula fails in Python, because an attribute without a value has no name in the class body."),
]
STR = [
    ("REQ-STR-047", "Statements of the OMG examples", "SnakeOILSystem", "HR-012", "TC-CON-038",
     "The SnakeOILSystem shall translate the two statements of `vehicle1` and `vehicle2` of `Derivation Constraints`, written in the language, to statements that mean the same.",
     "FR-10. The original uses `MassValue`, the model `float`."),
]
FAULTS = [
    ("REQ-DGN-046", "Wrong member in a formula", "SnakeOILSystem", "HR-008", "TC-CON-033",
     "If a path in a formula names a member that the part neither has nor inherits, or does not end at an attribute, then the SnakeOILSystem shall report an error naming the member.",
     "The pilot would reject or misread the result."),
    ("REQ-DGN-047", "Types that do not fit in a formula", "SnakeOILSystem", "HR-008", "TC-CON-034",
     "If a formula compares a text with a number, or gives a value whose type does not fit the attribute it is declared for, then the SnakeOILSystem shall report an error naming both.",
     "OC-4. Only number, text and truth value are told apart."),
    ("REQ-DGN-048", "A value from itself", "SnakeOILSystem", "HR-008", "TC-CON-035",
     "If the formula of an attribute names that attribute, then the SnakeOILSystem shall report an error naming the attribute.",
     "Such a value says nothing."),
    ("REQ-DGN-049", "Wrong place or shape", "SnakeOILSystem", "NFR-3", "TC-CON-036",
     "If `assert_constraint` or `Expression` stands at another place or with other arguments than the language defines, then the SnakeOILSystem shall report an error at that line.",
     "Else the statement would be left out."),
    ("REQ-DGN-050", "The overlay stops at a relation", "SnakeOILSystem", "NFR-3", "TC-CON-037",
     "If building code that the overlay runs calls `assert_constraint` or `Expression`, then the overlay shall stop with an error at that line.",
     "The overlay cannot write them, and they leave nothing behind when they run."),
]
NODE = {
    LIB: ("Connecting vocabulary", None, "high", "LanguageLib", [
        ("REQ-LIB-043", "Names for relations", "REQ-SYN-076", "TC-CON-031",
         "The LanguageLib shall provide `assert_constraint` and `Expression` such that the example of TC-CON-031 runs in Python and gets no report from ruff, mypy --strict, pyright and ty.",
         "OC-5."),
    ]),
    READER: ("Relation reading", "Reading asserted relations and formulas", "low", "StructureReader", [
        ("REQ-SRD-135", "Read a relation", "REQ-SYN-076", "TC-CON-031",
         "The StructureReader shall read an asserted relation as a member of the part with its optional name, its formula and its line, in the order of the source.",
         "IF-002 v12."),
        ("REQ-SRD-136", "Read a formula", "REQ-SYN-078", "TC-CON-031",
         "The StructureReader shall read the value `Expression(...)` of an attribute as the formula of that attribute.",
         "IF-002 v12."),
        ("REQ-SRD-137", "Members in a formula", "REQ-SYN-076", "TC-CON-032",
         "The StructureReader shall resolve each path in a formula from the part itself through the members that a part has or inherits, the member being the one that Python finds.",
         "The rule of A-87."),
    ]),
    WRITER: ("Relation writing", "Writing asserted relations and formulas", "low", "StructureWriter", [
        ("REQ-SWR-070", "Write a relation", "REQ-SYN-076", "TC-CON-031",
         "The StructureWriter shall write an asserted relation as `assert constraint name { formula }`, without the name if it has none.",
         "The form of SysML v2."),
        ("REQ-SWR-071", "Write a formula", "REQ-SYN-078", "TC-CON-031",
         "The StructureWriter shall write the formula of an attribute as its value: `attribute name : Type = formula;`.",
         "The form of SysML v2."),
    ]),
}

SCENARIOS = [
    ("TC-CON-031", "Relations and a formula", "REQ-SYN-076, REQ-SYN-077, REQ-SYN-078, REQ-LIB-043, REQ-SRD-135, REQ-SRD-136, REQ-SWR-070, REQ-SWR-071",
     "the example of A-88: a formula at a declaration, a named and an unnamed relation, and a method under `@assert_constraint`",
     "it is translated, run in Python and read by the four tools",
     "the four statements in source order, exit code 0, no message and no report"),
    ("TC-CON-032", "Members of general classes", "REQ-SRD-137",
     "a relation and a formula over members of a general class and of an inherited part",
     "it is translated", "exit code 0 and both statements written"),
    ("TC-CON-033", "A wrong member in a formula", "REQ-DGN-046",
     "one model each with an unknown member, a path that ends at a part, and a path through a port",
     "each is translated", "one error at that line naming the member, and no output"),
    ("TC-CON-034", "Types that do not fit", "REQ-DGN-047",
     "one model that compares a text with a number, and one that declares a `float` from a text",
     "each is translated", "one error at that line naming both, and no output"),
    ("TC-CON-035", "A value from itself", "REQ-DGN-048",
     "an attribute `total` whose formula names `total`", "it is translated",
     "one error at that line naming `total`"),
    ("TC-CON-036", "Another place or shape", "REQ-DGN-049",
     "one model each: at module level, in a requirement, two arguments, no lambda, `Expression` as an argument of `bind`",
     "each is translated", "one error at that line, and no output"),
    ("TC-CON-037", "The overlay stops", "REQ-DGN-050",
     "building code that calls `assert_constraint`, and building code that calls `Expression`",
     "the overlay runs", "it stops at that line naming the call, and writes no file"),
    ("TC-CON-038", "The statements of the OMG example", "REQ-STR-047",
     "`vehicle1` and `vehicle2` of `Derivation Constraints`, found in the fetched file, and the same written in the language",
     "the model is translated and the pilot checks the result",
     "both statements as in the original with `Real` for `MassValue`; the pilot reports no error and no warning"),
]

TEST_REQUIREMENTS = [
    ("TR-CON-012", "Expected relations are written by hand", CON, "REQ-SWR-070", "unit",
     "The expected statements shall be written from the requirement texts and the SysML of the examples, not taken from the output of the translator.",
     "A copied output passes whatever it says.", "reference accuracy"),
    ("TR-CON-013", "One fault for each model", CON[2:6], "REQ-DGN-046", "unit",
     "Each faulty model shall hold one fault, and its check shall require an error at that line and no output file.",
     "Two faults hide which one stopped the run.", "reference accuracy"),
    ("TR-CON-014", "The tools are run", CON[:1], "REQ-LIB-043", "setup",
     "The check shall run Python, ruff, mypy --strict, pyright and ty on the model file, at the pins of the lock and with the project's settings.",
     "A model that only translates may still be wrong for an editor.", "measurement conditions"),
]
ALSO_APPLIES = {"TR-CON-003": ["TC-CON-038"], "TR-CON-010": CON, "TR-CON-011": ["TC-CON-038"]}

BINDING = [(r[0], "SnakeOILSystem", r[3], r[4]) for r in TOP + STR + FAULTS] + [
    (r[0], subject, r[2], r[3]) for _, _, _, subject, items in NODE.values() for r in items
]

SATISFY = {  # requirement -> part
    "REQ-SYN-076": "system.reader.structureReader",
    "REQ-SYN-077": "system.reader.structureReader",
    "REQ-SYN-078": "system.reader.structureReader",
    "REQ-STR-047": "system.writer.structureWriter",
    "REQ-DGN-046": "system.reader.structureReader",
    "REQ-DGN-047": "system.reader.structureReader",
    "REQ-DGN-048": "system.reader.structureReader",
    "REQ-DGN-049": "system.reader.structureReader",
    "REQ-DGN-050": "system",
}
NODE_PARTS = {
    LIB: ("Spec_snakeoil_nodes_N_1_language_lib", "system.languageLibrary"),
    READER: ("Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader", "system.reader.structureReader"),
    WRITER: ("Spec_snakeoil_nodes_N_3_writer_nodes_N_3_1_structure_writer", "system.writer.structureWriter"),
}

PLAN = """
## Tasks of variant 3 (A-88, G-CONNECT.VALUE)

| Task | What | Green when | Depends on |
|---|---|---|---|
| T-76 | the names `assert_constraint` and `Expression` | the Python run and the tools of TC-CON-031 | A-88 |
| T-77 | a relation as a lambda: model (IF-002 v12), reader, writer | TC-CON-032, TC-CON-033, IF-002 v12 | T-76 |
| T-78 | a formula at a declaration with the check of types | TC-CON-034, TC-CON-035 | T-77 |
| T-79 | the longer form | TC-CON-031 | T-77 |
| T-80 | faults of place and shape, the overlay | TC-CON-036, TC-CON-037 | T-78, T-79 |
| T-81 | example, the OMG statements, documents, all stages | TC-CON-038, all stages | T-80 |

- Design: the statements of the longer form are read by `BodyReader` (`reader/demand.py`, N-2.2); N-2 wires it into the structure reader, which does not import its sibling. The writer renders expressions with `support/rendering.py`, the paths from the part.
- Demonstrator: after T-77 a ratio between two speeds is written; after T-78 a value from a formula; after T-81 the OMG statements.
- Approved by:
- Date:
"""


def block(rid, title, level, subject, group, parent, tc, text, why):
    return (
        f"### {rid} – {title}\n- Level: {level}   Subject: {subject}\n- Group: {group}\n"
        f"- Text: {text}\n- Rationale: {why}\n- Parent: {parent}\n- Priority: Must\n"
        "- Verification method: Test\n- Acceptance criterion: the scenario of the check passes with the stated values\n"
        f"- Verified by: {tc}\n- Binding: fixed\n- Status: Draft\n- History: {HISTORY}\n\n"
    )


class Doc:
    """One document: each change is skipped if its marker is there already."""

    def __init__(self, path, missing):
        self.path, self.missing = path, missing
        self.text = path.read_text("utf-8")

    def insert(self, marker, pattern, new, *, before=False):
        """Insert `new` before or after the last match of the pattern."""
        if marker in self.text:
            return
        found = list(re.finditer(pattern, self.text, re.M))
        if not found:
            self.missing.append(f"{self.path.relative_to(ROOT)}: {pattern}")
            return
        at = found[-1].start() if before else found[-1].end()
        self.text = self.text[:at] + new + self.text[at:]

    def group(self, name, covers, ids):
        """A row of the groups table: new, or the ids added to the row."""
        row = re.search(rf"^\| (\d+) \| {re.escape(name)} \|.*\|$", self.text, re.M)
        if row and ids[0] not in row[0]:
            new = row[0][:-1].rstrip() + ", " + ", ".join(ids) + " |"
            self.text = self.text.replace(row[0], new, 1)
        elif not row:
            rows = list(re.finditer(r"^\| (\d+) \|.*\|\n", self.text, re.M))
            if not rows:
                self.missing.append(f"{self.path.relative_to(ROOT)}: groups table")
                return
            last = rows[-1]
            new = f"| {int(last[1]) + 1} | {name} | {covers} | {', '.join(ids)} |\n"
            self.text = self.text[: last.end()] + new + self.text[last.end() :]


def requirements(missing):
    doc = Doc(SPEC / "requirements.md", missing)
    for group, covers, items in (
        ("Relations", "Related values: the forms and their translation", TOP + STR),
        ("Relation faults", "The faults of formulas that stop the run", FAULTS),
    ):
        doc.group(group, covers, [r[0] for r in items])
        for rid, title, subject, parent, tc, text, why in items:
            entry = block(rid, title, "top", subject, group, parent, tc, text, why)
            doc.insert(f"### {rid} ", r"^### ASM-001 ", entry, before=True)
    yield doc
    for path, (group, covers, level, subject, items) in NODE.items():
        doc = Doc(path, missing)
        doc.group(group, covers, [r[0] for r in items])
        new = "".join(
            block(rid, title, level, subject, group, parent, tc, text, why)
            for rid, title, parent, tc, text, why in items
        )
        if f"### {items[0][0]} " not in doc.text:
            last = list(re.finditer(r"^### REQ-", doc.text, re.M))[-1].start()
            after = re.compile(r"^## ", re.M).search(doc.text, last)
            at = after.start() if after else len(doc.text)
            doc.text = doc.text[:at].rstrip("\n") + "\n\n" + new + doc.text[at:]
        yield doc


def test_spec(missing):
    doc = Doc(SPEC / "test-spec.md", missing)
    rows = "".join(
        f"| {tc} | {verifies} | end-to-end | {4 if tc == 'TC-CON-038' else 1} | {given}; {when} | {then} | exact (stage {4 if tc == 'TC-CON-038' else 1}) |\n"
        for tc, _, verifies, given, when, then in SCENARIOS
    )
    doc.insert("| TC-CON-031 |", r"^\| TC-CON-030 \|.*\n", rows)
    scenarios = "".join(
        f"\n### {tc} – {title}\n- Verifies: {verifies}\n- Given: {given}\n- When: {when}\n- Then: {then}\n"
        for tc, title, verifies, given, when, then in SCENARIOS
    )
    doc.insert("### TC-CON-031 ", r"^### TC-CON-030 [^\n]*\n(?:- [^\n]*\n)+", scenarios)
    yield doc


def test_requirements(missing):
    doc = Doc(SPEC / ("test-" + "requirements.md"), missing)
    for tr, checks in ALSO_APPLIES.items():
        found = re.search(rf"^### {tr} [^\n]*\n- Applies to: ([^\n]*)", doc.text, re.M)
        if not found:
            missing.append(f"{tr}: Applies to")
        elif checks[-1] not in found[1]:
            doc.text = doc.text[: found.end()] + ", " + ", ".join(checks) + doc.text[found.end() :]
    new = "".join(
        f"\n### {tr} – {title}\n- Applies to: {', '.join(checks)}\n- Requirement: {req}\n"
        f"- Group: Relation checks\n- Kind: {kind}\n- Text: {text}\n- Rationale: {why}\n"
        f"- Credibility aspect: {aspect}\n- Verified by: known answer\n- Status: Draft\n"
        for tr, title, checks, req, kind, text, why, aspect in TEST_REQUIREMENTS
    )
    doc.group("Relation checks", "The checks of variant 3", [r[0] for r in TEST_REQUIREMENTS])
    doc.insert("### TR-CON-012 ", r"^### TR-CON-011 [^\n]*\n(?:- [^\n]*\n)+", new)
    yield doc


def other(missing):
    doc = Doc(SPEC / "binding-map.md", missing)
    rows = "".join(
        f"| {rid} |  | {subject} | {parent} | set by A-88 | scenario is the witness | {tc} | fixed |  |  |\n"
        for rid, subject, parent, tc in BINDING
    )
    doc.insert("| REQ-SYN-076 |", r"^\| REQ-SYN-075 \|.*\n", rows)
    yield doc
    doc = Doc(SPEC / "architecture.sysml", missing)
    links = []
    for rid, part in SATISFY.items():
        name = rid.lower().replace("-", " ").title().replace(" ", "")
        usage = name[0].lower() + name[1:]
        links.append(f"    requirement {usage} : Spec_snakeoil::requirements::{name};\n    satisfy {usage} by {part};\n")
    for path, (package, part) in NODE_PARTS.items():
        for item in NODE[path][4]:
            name = item[0].lower().replace("-", " ").title().replace(" ", "")
            usage = name[0].lower() + name[1:] + "Node"
            links.append(f"    requirement {usage} : {package}::requirements::{name};\n    satisfy {usage} by {part};\n")
    doc.insert("reqSyn076 ", r"^    satisfy reqSyn075 by [^\n]*\n", "".join(links))
    yield doc
    doc = Doc(SPEC / "plan.md", missing)
    if "## Tasks of variant 3 (A-88" not in doc.text:
        doc.text = doc.text.rstrip("\n") + "\n" + PLAN
    yield doc


def goal(missing):
    doc = Doc(SPEC / "goals" / "G-CONNECT.VALUE" / "goal.md", missing)
    old = "when the shown value is declared as the speed of the motor, then"
    new = "when the shown value is declared as the speed of the motor, or by a formula, then"
    if new not in doc.text:
        if old not in doc.text:
            missing.append("goal.md: OC-2")
        doc.text = doc.text.replace(old, new)
    yield doc


def main():
    check = "--check" in sys.argv[1:]
    if not (SPEC / "requirements.md").is_file():
        sys.exit("run from the repository root")
    missing, clashes = [], []
    docs = [d for step in (requirements, test_spec, test_requirements, other, goal) for d in step(missing)]
    tests = sorted(p for p in TREE.rglob("*.py"))
    for source in tests:
        target = ROOT / source.relative_to(TREE)
        if target.exists() and target.read_bytes() != source.read_bytes():
            clashes.append(f"{target.relative_to(ROOT)} exists and differs")
    for problem in missing + clashes:
        print("PROBLEM:", problem)
    if missing or clashes:
        sys.exit(1)
    for doc in docs:
        changed = doc.text != doc.path.read_text("utf-8")
        print("change" if changed else "same  ", doc.path.relative_to(ROOT))
        if changed and not check:
            doc.path.write_text(doc.text, "utf-8")
    for source in tests:
        target = ROOT / source.relative_to(TREE)
        print("same  " if target.exists() else "new   ", target.relative_to(ROOT))
        if not check:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(source.read_bytes())


main()
