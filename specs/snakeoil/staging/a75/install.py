"""Apply amendment A-75. Every place is checked first; only then the files are written."""

import hashlib
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent
SPEC = Path("specs/snakeoil")
REVIEW = Path.home() / ".claude/skills/plan-phase/scripts/req_review.py"
TOP = "requirements.md"
READER = "nodes/N-2-reader/requirements.md"
SRD = "nodes/N-2-reader/nodes/N-2.1-structure-reader/requirements.md"
RQR = "nodes/N-2-reader/nodes/N-2.2-requirement-reader/requirements.md"
WRITER = "nodes/N-3-writer/requirements.md"
RQW = "nodes/N-3-writer/nodes/N-3.2-requirement-writer/requirements.md"
SIGNED = "by amendment A-75 (signed by maldun)"
WHOLE_NODE = (
    "- Whole-node: needs reader and writer together; decided on the whole translator"
    " at integration step 6 of N-0\n"
)

# SHA-256 of each protected test file as it was when this change was staged
BEFORE = {
    "tests/acceptance/reader/test_read_requirements_a24.py": "6e9213e2abc860574f9035e0286c65fab28bb9dcc1e526d9ff3b5dbdd55a99c3",
    "tests/acceptance/reader/test_requirement_a09.py": "0be8b2f1c761dfa06dbd96f6f4d31980606985b3b22e5c72801a1754976f6427",
    "tests/acceptance/translate/test_translate_demand_problems.py": "9193e63e96124bd0656da09963618a32196120ded9ac1aa66dc9fb423c8f622f",
}

DRAFTS = {
    READER: ["REQ-RDR-017", "REQ-RDR-018"],
    SRD: ["REQ-SRD-128", "REQ-SRD-129", "REQ-SRD-130"],
    WRITER: ["REQ-WRT-015"],
    RQW: [f"REQ-RQW-{n:03}" for n in range(16, 25)],
}
NO_CHILD = [f"REQ-SYN-{n:03}" for n in (45, 46, 47, 48, 49, 50, 61, 63)] + [
    f"REQ-DGN-{n:03}" for n in (8, 9, 10, 11, 12, 17, 18, 19, 21, 22, 23, 24)
]
# only the text is confirmed again: the fingerprint was stale (P-3)
STALE = ["REQ-RQR-036", "REQ-RQR-054", "REQ-RQR-055", "REQ-RQR-058", "REQ-RQR-059"] + [
    f"REQ-RQR-{n:03}" for n in (46, 47, 49, 50, 51, 52, 53)
]

NEW_TOP = [
    (
        "REQ-DGN-025",
        "Value given twice",
        "Value mistakes",
        "If a requirement class gives a value twice, then the SnakeOILSystem shall report an error"
        " naming the value and the line of the second one.",
        "Python keeps only the second; two attributes of one name are ambiguous, and other tools"
        " only warn. Example: `x = 1.0` and then `x = 2.0`.",
    ),
    (
        "REQ-DGN-026",
        "New value in a version",
        "Value mistakes",
        "If a version gives a value that no requirement it derives from has, then the"
        " SnakeOILSystem shall warn that no constraint uses the value, naming the value and its"
        " line.",
        "A version has no constraint of its own (REQ-DGN-019), so such a value is never used;"
        " often it is a misspelt name. Example: `longets = 5.0` over `longest`.",
    ),
    (
        "REQ-DGN-027",
        "Version with a further base",
        "Version mistakes",
        "If a class derived from a requirement class has a further base class, then the"
        " SnakeOILSystem shall report an error naming the class and the further base.",
        "The core stays clear: one base, one constraint. Python would use only the constraint of"
        " the first base, SysML demands those of all bases. Decided by maldun (2026-12-24): the"
        " overlay resolves several bases into a plain model (G-OVERLAY.INHERIT). Example:"
        " `class Short(Long, Second)`.",
    ),
]
NEW_READER = [
    (
        "REQ-RQR-060",
        "Value given twice",
        "Value problems",
        "If a requirement class gives a value twice, then the RequirementReader shall report an"
        " error naming the value and the line of the second one.",
        "DGN-025.",
    ),
    (
        "REQ-RQR-061",
        "New value in a version",
        "Value problems",
        "If a version gives a value that no requirement it derives from has, then the"
        " RequirementReader shall report a warning that no constraint uses the value, naming the"
        " value and its line.",
        "DGN-026.",
    ),
    (
        "REQ-RQR-062",
        "Version with a further base",
        "Lost member problems",
        "If a class derived from a requirement class has a further base class, then the"
        " RequirementReader shall report an error naming the class and the further base.",
        "DGN-027.",
    ),
]
NEW_CHECKS = [
    (
        "TC-DGN-025",
        "REQ-DGN-025",
        "Value given twice",
        "`x = 1.0` and `x = 2.0` in one requirement, and the same in a version",
        "one error each, naming `x` and the line of the second one",
        ["nothing is written"],
    ),
    (
        "TC-DGN-026",
        "REQ-DGN-026",
        "New value in a version",
        "a base with `longest = 60.0`; a version with `longets = 5.0`, and one with"
        " `longest = 5.0`",
        "one warning naming `longets` and its line, none for `longest`",
        ["the exit code is 0 and the result is written"],
    ),
    (
        "TC-DGN-027",
        "REQ-DGN-027",
        "Version with a further base",
        "`class Short(Long, Second)`, with `Second` another requirement,"
        " `class Short(Long, Part)` and `class Short(Long, Undefined)`",
        "one error each, naming `Short` and the further base",
        ["nothing is written"],
    ),
]


class Files:
    """The changed texts, kept in memory until every change was possible."""

    def __init__(self) -> None:
        self.texts: dict[Path, str] = {}

    def text(self, path: Path) -> str:
        if path not in self.texts:
            self.texts[path] = path.read_text(encoding="utf-8")
        return self.texts[path]

    def replace(self, path: Path, old: str, new: str) -> None:
        text = self.text(path)
        if text.count(old) != 1:
            sys.exit(
                f"nothing installed: {path}: {text.count(old)} times: {old[:90]!r}"
            )
        self.texts[path] = text.replace(old, new)

    def block(self, path: Path, item: str) -> str:
        """The section of one item, from its heading to the next heading."""
        found = re.findall(
            rf"^### {item} .*?(?=^#{{2,3}} |\Z)", self.text(path), re.M | re.S
        )
        if len(found) != 1:
            sys.exit(f"nothing installed: {path}: {len(found)} sections {item}")
        return found[0]

    def in_block(self, path: Path, item: str, old: str, new: str) -> None:
        block = self.block(path, item)
        if block.count(old) != 1:
            sys.exit(f"nothing installed: {path}: {item}: not once: {old[:90]!r}")
        self.replace(path, block, block.replace(old, new))

    def add_to_line(self, path: Path, item: str, label: str, more: str) -> None:
        """Append to the line `- <label>: ...` of an item."""
        lines = [
            line
            for line in self.block(path, item).splitlines()
            if line.startswith(f"- {label}: ")
        ]
        if len(lines) != 1:
            sys.exit(f"nothing installed: {path}: {item}: {len(lines)} lines {label}")
        self.in_block(path, item, lines[0] + "\n", lines[0] + more + "\n")

    def changed(self, path: Path, item: str) -> None:
        self.add_to_line(path, item, "History", f"; 2026-12-24 changed {SIGNED}")


def requirement(new: tuple[str, str, str, str, str], subject: str, *, top: bool) -> str:
    item, title, group, text, rationale = new
    lines = [
        f"### {item} – {title}",
        f"- Level: {'top' if top else 'low'}   Subject: {subject}",
        f"- Group: {group}",
        f"- Text: {text}",
        f"- Rationale: {rationale}",
        f"- Parent: {'FR-13, NFR-3' if top else 'REQ-RDR-009'}",
        "- Priority: Must",
        "- Verification method: Test",
        "- Acceptance criterion: "
        + (
            "a test of this requirement passes on its worked example in the test spec"
            if top
            else "the scenario of the check passes with the stated values"
        ),
        *([WHOLE_NODE.rstrip("\n"), "- Binding: fixed"] if top else []),
        "- Status: Approved",
        f"- History: 2026-12-24 added {SIGNED}",
    ]
    return "\n".join(lines) + "\n\n"


def new_requirements(files: Files) -> None:
    top, reader = SPEC / TOP, SPEC / RQR
    block = files.block(top, "REQ-DGN-024")
    added = "".join(requirement(n, "SnakeOILSystem", top=True) for n in NEW_TOP)
    files.replace(top, block, block + added)
    row = (
        "| REQ-DGN-024 | top | FR-13, NFR-3 | SnakeOILSystem | – | – | – | Approved |\n"
    )
    files.replace(
        top, row, row + "".join(row.replace("REQ-DGN-024", n[0]) for n in NEW_TOP)
    )
    files.replace(
        top,
        "| REQ-DGN-023, REQ-DGN-024 |\n",
        "| REQ-DGN-023, REQ-DGN-024, REQ-DGN-025, REQ-DGN-026 |\n"
        "| 26 | Version mistakes | Errors for versions the core cannot read clearly."
        " Suggestion: discuss – these are messages the author sees | REQ-DGN-027 |\n",
    )
    block = files.block(reader, "REQ-RQR-059")
    added = "".join(requirement(n, "RequirementReader", top=False) for n in NEW_READER)
    files.replace(reader, block, block + added)
    row = "| REQ-RQR-059 | low | REQ-RDR-009 | RequirementReader | – | – | – | Approved |\n"
    files.replace(
        reader, row, row + "".join(row.replace("REQ-RQR-059", n[0]) for n in NEW_READER)
    )
    files.replace(
        reader,
        "| REQ-RQR-058, REQ-RQR-059 |\n",
        "| REQ-RQR-058, REQ-RQR-059, REQ-RQR-060, REQ-RQR-061 |\n",
    )
    files.replace(
        reader,
        "REQ-RQR-035, REQ-RQR-054 |\n",
        "REQ-RQR-035, REQ-RQR-054, REQ-RQR-062 |\n",
    )
    model = SPEC / "architecture.sysml"
    line = "    satisfy reqDgn024 by system.diagnostics;\n"
    files.replace(
        model,
        line,
        line
        + "".join(
            f"    requirement reqDgn{n} : Spec_snakeoil::requirements::ReqDgn{n};\n"
            f"    satisfy reqDgn{n} by system.diagnostics;\n"
            for n in ("025", "026", "027")
        ),
    )
    line = "    satisfy reqRqr059Node by system.reader.requirementReader;\n"
    package = "Spec_snakeoil_nodes_N_2_reader_nodes_N_2_2_requirement_reader"
    files.replace(
        model,
        line,
        line
        + "".join(
            f"    requirement reqRqr{n}Node : {package}::requirements::ReqRqr{n};\n"
            f"    satisfy reqRqr{n}Node by system.reader.requirementReader;\n"
            for n in ("060", "061", "062")
        ),
    )


def changed_requirements(files: Files) -> None:
    top, reader, structure = SPEC / TOP, SPEC / RQR, SPEC / SRD
    files.in_block(
        top,
        "REQ-DGN-011",
        "and the parameter of its constraint has another type",
        "and the parameter of its constraint, its own or that of its base, has another type",
    )
    files.add_to_line(
        top,
        "REQ-SYN-063",
        "Rationale",
        " The operators are `+ - * /`, a leading minus, comparisons, `and`, `or` and `not`."
        " Others, such as `2 ** 10`, `7 // 2` and `+5`, are no constant expression"
        " (REQ-DGN-022).",
    )
    files.in_block(
        reader,
        "REQ-RQR-048",
        "If the subject assignment and the constraint parameter of a requirement class name"
        " different types, then",
        "If the subject assignment of a requirement class names another type than its constraint"
        " parameter or than the subject of its base, then",
    )
    files.in_block(
        reader,
        "REQ-RQR-031",
        "Extra decorator on a requirement class\n",
        "Extra decorator on a requirement\n",
    )
    files.in_block(
        reader,
        "REQ-RQR-031",
        "If a requirement class has a decorator besides its requirement decorator, then the"
        " RequirementReader shall report an error naming the class and the decorator at the"
        " decorator's line. `abstract`, `private` and `public` are reported",
        "If a requirement class or requirement function has a decorator besides its requirement"
        " decorator, then the RequirementReader shall report an error naming the class or function"
        " and the decorator at the decorator's line. `abstract`, `private` and `public` on a class"
        " are reported",
    )
    files.in_block(
        reader,
        "REQ-RQR-029",
        "- Text: If a class has a decorator",
        "- Text: If a class or top-level function has a decorator",
    )
    files.in_block(
        reader,
        "REQ-RQR-029",
        "report an error naming the class, with the two accepted forms, and shall not read the"
        " class.",
        "report an error naming it, with the two accepted forms, and shall not read it.",
    )
    files.add_to_line(
        reader, "REQ-RQR-034", "Rationale", " This holds for requirement functions too."
    )
    files.add_to_line(
        reader,
        "REQ-RQR-056",
        "Rationale",
        " Only the first value problem of a requirement is reported; the next one shows after it"
        " is fixed. Nothing is written in the meantime.",
    )
    files.add_to_line(
        structure,
        "REQ-SRD-077",
        "Rationale",
        " `private` and `public` on a requirement function are reported by the RequirementReader"
        " (REQ-RQR-031), not a second time here.",
    )
    for item in ("REQ-DGN-011", "REQ-SYN-063"):
        files.changed(top, item)
    for item in (29, 31, 34, 48, 56):
        files.changed(reader, f"REQ-RQR-{item:03}")
    files.changed(structure, "REQ-SRD-077")


def bookkeeping(files: Files) -> None:
    """P-2 (status fields) and P-9 (requirements without a child)."""
    top = SPEC / TOP
    for item in NO_CHILD:
        files.in_block(
            top,
            item,
            "- Binding: fixed\n",
            WHOLE_NODE + "- Binding: fixed\n",
        )
    for name, items in DRAFTS.items():
        path = SPEC / name
        for item in items:
            files.in_block(path, item, "- Status: Draft\n", "- Status: Approved\n")
            files.add_to_line(
                path,
                item,
                "History",
                "; approved by maldun in chat on 2026-12-23 (`review-log.md`), status set with A-75",
            )
            rows = re.findall(rf"^\| {item} \|.*\| Draft \|\n", files.text(path), re.M)
            if len(rows) != 1:
                sys.exit(f"nothing installed: {path}: {len(rows)} Draft rows {item}")
            files.replace(path, rows[0], rows[0].replace("| Draft |", "| Approved |"))
    for name in ("a72-unsafe-warns", "a73-subject-of-versions"):
        path = SPEC / f"amendment-{name}.md"
        files.replace(path, "Status: In review\n", "Status: Approved\n")


def checks(files: Files) -> None:
    path = SPEC / "test-spec.md"
    files.replace(
        path,
        "`ringing: attribute[bool]` unless they say otherwise. Status: Draft.",
        "`ringing: attribute[bool]` unless they say otherwise. Status: Approved.",
    )
    for item in ("TC-RQT-008", "TC-WRT-015"):
        rows = re.findall(rf"^\| {item} \|.*\n", files.text(path), re.M)
        if len(rows) != 1 or "(stage 3)" not in rows[0]:
            sys.exit(f"nothing installed: {path}: row of {item}")
        files.replace(path, rows[0], rows[0].replace("(stage 3)", "(stage 4)"))
    row = re.findall(r"^\| TC-DGN-024 \|.*\n", files.text(path), re.M)[0]
    block = files.block(path, "TC-DGN-024")
    rows, blocks = "", ""
    for item, verifies, title, given, then, more in NEW_CHECKS:
        rows += f"| {item} | {verifies} | component | {given} | {then} | exact (stage 1) |\n"
        blocks += (
            f"### {item} – {title}\n- Verifies: {verifies}\n- Given: {given}\n"
            f"- When: it is translated\n- Then: {then}\n"
            + "".join(f"- And: {m}\n" for m in more)
            + "\n"
        )
    files.replace(path, row, row + rows)
    files.replace(path, block, block + blocks)

    subject = "`subject = Clock` and a constraint parameter annotated `Lamp`"
    more = (
        "; `subject = Lamp` in a version of a requirement on `Clock`; counter case:"
        " `subject = Clock` in that version"
    )
    both = "one error naming `Clock` and `Lamp`"
    each = "one error each for the first two, naming `Clock` and `Lamp`; no problem for the counter case"
    files.replace(path, f"| {subject} | {both} |", f"| {subject}{more} | {each} |")
    files.in_block(path, "TC-DGN-011", subject, subject + more)
    files.in_block(path, "TC-DGN-011", f"- Then: {both}", f"- Then: {each}")
    files.in_block(
        path,
        "TC-DGN-011",
        "- And: nothing is written",
        "- And: nothing is written after an error",
    )

    files.replace(
        path,
        "| a decorator in an unknown requirement form is an error |",
        "| a decorator in an unknown requirement form, on a class or a function, is an error |",
    )
    files.in_block(
        path,
        "TC-RQR-029",
        "on class X (class line 22)\n",
        'on class X (class line 22), and `@x.requirement(id="R1")` on function `low`'
        " (function line 22)\n",
    )
    files.in_block(
        path, "TC-RQR-029", "naming X at line 22", "naming X or `low` at line 22"
    )

    files.in_block(
        path,
        "TC-RQR-033",
        "An extra decorator on a requirement class is an error",
        "An extra decorator on a requirement is an error",
    )
    counter = "a requirement class marked `@final`; counter case: the form `@snakeoil.requirement` alone"
    wider = (
        "a requirement class marked `@final`; a requirement function that also has `@unsafe`,"
        " `@private`, `@abstract` or a second `@requirement`; counter cases: the form"
        " `@snakeoil.requirement` alone, and a function with its requirement decorator only"
    )
    files.replace(path, f"| {counter} |", f"| {wider} |")
    files.in_block(path, "TC-RQR-033", counter, wider)
    old = "one error at the line of `@final` naming class and `final`; no error for the counter case"
    new = (
        "one error each at the line of the extra decorator, naming the class or function and the"
        " decorator; no error for the counter cases"
    )
    files.replace(path, f"| {old} |", f"| {new} |")
    files.in_block(path, "TC-RQR-033", old, new)

    function = ", and a requirement function decorated `@requirement(id='X', foo=1)`"
    files.replace(
        path,
        "| `@requirement(id='X', note='y')` | one error naming the argument `note` |",
        "| `@requirement(id='X', note='y')` on a class, and `@requirement(id='X', foo=1)` on a"
        " function | one error each, naming the argument `note` or `foo` |",
    )
    given = "a requirement class decorated `@requirement(id='X', note='y')`"
    files.in_block(path, "TC-RQR-036", given, given + function)
    files.in_block(
        path,
        "TC-RQR-036",
        "one error naming the argument `note`",
        "one error each, naming the argument `note` or `foo`",
    )
    unit = "| test_f6_other_top_level_statements_give_a_warning |"
    files.replace(
        path,
        unit,
        "| TC-DGN-023 (counter case) | `test_translate_demand_problems.py` | yes | the version"
        " gives `d = 4.0`, a value of its base; the new value `e = 3.0` would get the warning of"
        " REQ-DGN-026 | A-75 |\n" + unit,
    )


def test_requirements(files: Files) -> None:
    path = SPEC / "test-requirements.md"
    files.in_block(path, "TR-DEM-004", "run at stage 3,", "run at stage 4,")
    for item in ("TR-DEM-002", "TR-DEM-003"):
        files.in_block(
            path, item, "TC-DGN-024,", "TC-DGN-024, TC-DGN-025, TC-DGN-026, TC-DGN-027,"
        )


def log_entry(files: Files) -> None:
    path = SPEC / "implementation-log.md"
    files.texts[path] = files.text(path).rstrip("\n") + (
        "\n\n## Amendment A-75 (approved 2026-12-24, drafted 2026-12-24): findings of the verification\n"
        "- Source: `verification-report-g-behavior-demand.md`. Text:"
        " `amendment-a75-verification-findings.md`; installed with `staging/a75/install.sh`.\n"
        "- Change: new REQ-DGN-025 to 027 and REQ-RQR-060 to 062; new texts of REQ-DGN-011,"
        " REQ-RQR-029, 031 and 048 and of TR-DEM-004; new rationales of REQ-SYN-063, REQ-RQR-034"
        " and 056 and REQ-SRD-077; new TC-DGN-025 to 027, extended TC-DGN-011, TC-RQR-029, 033"
        " and 036, changed counter case of TC-DGN-023. The new checks are red until the fix task.\n"
        "- Bookkeeping: status fields (P-2), fingerprints (P-3), `Whole-node:` lines (P-9).\n"
        "- Decided by: Mal'Dun Finsterschreck\n"
        "- Date: 2026-12-24\n"
    )


def tests(pending: dict[Path, bytes]) -> None:
    for source in sorted((HERE / "files").rglob("*.py")):
        target = source.relative_to(HERE / "files")
        found = hashlib.sha256(target.read_bytes()).hexdigest()
        if found != BEFORE[target.as_posix()]:
            sys.exit(f"nothing installed: {target} is not the file this was staged for")
        pending[target] = source.read_bytes()


def record() -> None:
    """The approvals in review-log.md: maldun signed A-75 and runs this script."""
    changed = [n[0] for n in NEW_TOP + NEW_READER] + [
        "REQ-DGN-011", "REQ-SYN-063", "REQ-SRD-077",
        "REQ-RQR-029", "REQ-RQR-031", "REQ-RQR-034", "REQ-RQR-048", "REQ-RQR-056",
        "TC-DGN-011", "TC-DGN-025", "TC-DGN-026", "TC-DGN-027",
        "TC-RQR-029", "TC-RQR-033", "TC-RQR-036", "TR-DEM-004",
    ]  # fmt: skip
    marks = [n for n in NO_CHILD if n not in changed]
    marks += [n for items in DRAFTS.values() for n in items] + [
        "TR-DEM-002",
        "TR-DEM-003",
    ]
    notes = [
        (changed, "amendment A-75, signed by maldun 2026-12-24"),
        (marks, "only status, history, Whole-node or Applies-to lines changed, A-75"),
        (STALE, "text as approved, fingerprint recorded again, A-75 (P-3)"),
    ]
    for items, note in notes:
        subprocess.run(
            [sys.executable, str(REVIEW), "--spec-dir", str(SPEC), "mark", *items]
            + ["--by", "maldun", "--result", "approved", "--date", "2026-12-24"]
            + ["--note", f"{note}, recorded by install script"],
            check=True,
        )


def main() -> None:
    if not (SPEC / "test-spec.md").is_file():
        sys.exit("run from the repository root")
    if "### REQ-DGN-027 " in (SPEC / TOP).read_text(encoding="utf-8"):
        print("already installed")
        return
    amendment = SPEC / "amendment-a75-verification-findings.md"
    if "\nStatus: Approved\n" not in amendment.read_text(encoding="utf-8"):
        sys.exit("nothing installed: A-75 is not approved")
    if not REVIEW.is_file():
        sys.exit(f"nothing installed: {REVIEW} is missing")
    files = Files()
    pending: dict[Path, bytes] = {}
    changed_requirements(files)
    bookkeeping(files)
    new_requirements(files)
    checks(files)
    test_requirements(files)
    log_entry(files)
    tests(pending)
    for path, text in files.texts.items():
        pending[path] = text.encode("utf-8")
    for path, content in pending.items():
        path.write_bytes(content)
        print(f"changed: {path}")
    record()


main()
