"""Apply amendment A-78. Every place is checked first; only then the files are written."""

import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent
SPEC = Path("specs/snakeoil")
REVIEW = Path.home() / ".claude/skills/plan-phase/scripts/req_review.py"
TOP = "requirements.md"
RQR = "nodes/N-2-reader/nodes/N-2.2-requirement-reader/requirements.md"
LIB = "nodes/N-1-language-lib/requirements.md"
SIGNED = "by amendment A-78 (signed by maldun)"
WHOLE_NODE = (
    "- Whole-node: needs reader and writer together; decided on the whole translator"
    " at integration step 6 of N-0\n"
)

AMENDMENT = SPEC / "amendment-a78-limits-of-the-translator.md"
GROUP = "Limits of the translator"
NEW_TOP = [
    (
        "REQ-DGN-029",
        "Constraint that is too large",
        "FR-13, NFR-3",
        "If a written-out constraint has more parts than the part limit, then the SnakeOILSystem"
        " shall report an error naming the requirement, the limit, how to change it and the line of"
        " the constraint.",
        "Every use of a local name is written out again (SYN-049), so a few lines can double the"
        " result each time and the translator seems to hang. A part is a value, an attribute path"
        " or an operator; a chain of `and` or of `or` is one operator, and the condition of an"
        " `if` counts for each assert in it. Example: `a1 = a0 + a0`, `a2 = a1 + a1` and so on,"
        " up to `a13`.",
        "TC-DGN-029",
    ),
    (
        "REQ-TRN-009",
        "Part limit",
        "FR-2, NFR-3",
        "The SnakeOILSystem shall take the part limit of a file from the option `--max-parts N`"
        " (N at least 1), else from `limits(max_parts=N)` in that file, else 10000.",
        "What is too large depends on the machine and on the checker that reads the result. Near"
        " 10000 parts the pilot takes about half a minute for one requirement (measured"
        " 2026-12-25). The option decides only what is refused, never what is written.",
        "TC-TRN-019",
    ),
    (
        "REQ-TRN-010",
        "Recursion limit",
        "FR-2, NFR-3",
        "The SnakeOILSystem shall translate with the recursion limit of the option"
        " `--recursion-limit N` (N at least 1000), else of `limits(recursion=N)` in the named file,"
        " else of Python.",
        "How deeply Python may nest depends on the machine; its default is 1000. The option"
        " decides only what is refused, never what is written.",
        "TC-TRN-020",
    ),
    (
        "REQ-TRN-011",
        "Recursion limit reached",
        "FR-13, NFR-3",
        "If a translation reaches the recursion limit of Python, then the SnakeOILSystem shall"
        " name the file, the limit and how to change it, and end with exit code 2.",
        "The author learns the cause and the way out. Example: 400 local names that each add 1"
        " to the one before.",
        "TC-TRN-020",
    ),
    (
        "REQ-TRN-012",
        "Limit of the parser",
        "FR-13, NFR-3",
        "If the parser of Python cannot read a model because it is nested too deeply, then the"
        " SnakeOILSystem shall name the file and the parser, and end with exit code 2.",
        "The parser has a limit of its own that no option raises, so the message must not name"
        " one. Example: a sum of 200000 terms.",
        "TC-TRN-021",
    ),
    (
        "REQ-TRN-013",
        "Bad limit",
        "FR-13",
        "If an option for a limit is given twice or without an allowed whole number, then the"
        " SnakeOILSystem shall print the usage and end with exit code 2.",
        "As for every bad call. A recursion limit below the default of Python only breaks models.",
        "TC-TRN-022",
    ),
    (
        "REQ-SYN-064",
        "Limits in the file",
        "FR-1, NFR-3",
        "The SnakeOILSystem shall accept one call of `snakeoil.limits` with `max_parts`,"
        " `recursion` or both in a file, above its first definition, and write nothing for it.",
        "A model that is known to be large carries its limits, so nobody has to remember an"
        " option. The call is read, never run. Python can run only one recursion limit, so the"
        " one of an imported file does not count. Example:"
        " `so.limits(max_parts=20000, recursion=5000)`.",
        "TC-SYN-064",
    ),
    (
        "REQ-DGN-030",
        "Wrong call of limits",
        "FR-13, NFR-3",
        "If a call of `snakeoil.limits` stands in another place, stands twice or has anything"
        " but allowed whole numbers, then the SnakeOILSystem shall report an error naming"
        " `limits` and the line.",
        "A setting that is ignored in silence misleads. Allowed are plain whole numbers, for"
        " `max_parts` at least 1 and for `recursion` at least 1000, as for the options.",
        "TC-DGN-030",
    ),
]
NEW_READER = (
    "REQ-RQR-064",
    "Constraint that is too large",
    "REQ-RDR-009",
    "If a written-out constraint has more parts than the part limit, then the RequirementReader"
    " shall report an error naming the requirement, the limit, how to change it and the line of"
    " the constraint.",
    "DGN-029. The size is counted without writing the constraint out.",
    "TC-DGN-029",
)
NEW_LIBRARY = (
    "REQ-LIB-040",
    "Limits in the library",
    "REQ-SYN-064",
    "The LanguageLib shall provide a function `limits` with the optional keyword arguments"
    " `max_parts` and `recursion`, both whole numbers.",
    "Editors and mypy find a misspelt setting without the translator (FR-1).",
    "TC-LIB-040",
)
NEW = [item[0] for item in NEW_TOP]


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


def signed_on() -> str:
    """The date of the decision in the amendment."""
    found = re.findall(
        r"^- Date: (\d{4}-\d\d-\d\d)$", AMENDMENT.read_text(encoding="utf-8"), re.M
    )
    if len(found) != 1:
        sys.exit("nothing installed: A-78 has no date of the decision")
    return found[0]


def requirement(
    new: tuple[str, ...],
    subject: str,
    *,
    top: bool,
    level: str = "low",
    group: str = GROUP,
) -> str:
    item, title, parent, text, rationale, check = new
    criterion = (
        "a test of this requirement passes on its worked example in the test spec"
        if top
        else "the scenario of the check passes with the stated values"
    )
    lines = [
        f"### {item} – {title}",
        f"- Level: {'top' if top else level}   Subject: {subject}",
        f"- Group: {group}",
        f"- Text: {text}",
        f"- Rationale: {rationale}",
        f"- Parent: {parent}",
        "- Priority: Must",
        "- Verification method: Test",
        f"- Acceptance criterion: {criterion}",
        f"- Verified by: {check}",
        *([WHOLE_NODE.rstrip("\n"), "- Binding: fixed"] if top else []),
        "- Status: Approved",
        f"- History: {signed_on()} added {SIGNED}",
    ]
    return "\n".join(lines) + "\n\n"


def table_row(new: tuple[str, ...], subject: str, level: str) -> str:
    return (
        f"| {new[0]} | {level} | {new[2]} | {subject} | – | – | {new[5]} | Approved |\n"
    )


def new_requirements(files: Files) -> None:
    top, reader, model = SPEC / TOP, SPEC / RQR, SPEC / "architecture.sysml"
    block = files.block(top, "REQ-DGN-028")
    blocks = [requirement(new, "SnakeOILSystem", top=True) for new in NEW_TOP]
    files.replace(top, block, block + "".join(blocks))
    rows = [table_row(new, "SnakeOILSystem", "top") for new in NEW_TOP]
    after(files, top, "| REQ-DGN-028 | top |", "".join(rows))
    after(
        files,
        top,
        "| 26 | Version mistakes |",
        f"| 27 | {GROUP} | What is too large or too deep, the message, and the option and"
        " the call that change the limit. Suggestion: discuss – the author sees and writes them"
        f" | {', '.join(NEW)} |\n",
    )
    block = files.block(reader, "REQ-RQR-063")
    new = requirement(NEW_READER, "RequirementReader", top=False)
    files.replace(reader, block, block + new)
    after(
        files,
        reader,
        "| REQ-RQR-063 | low |",
        table_row(NEW_READER, "RequirementReader", "low"),
    )
    after(
        files,
        reader,
        "| 8 | Value problems |",
        f"| 9 | {GROUP} | The part limit, at the reader. Suggestion: accept – repeats the"
        " approved message | REQ-RQR-064 |\n",
    )
    links = ""
    for item in NEW:
        area, number = item.split("-")[1:]
        part = "system.diagnostics" if area == "DGN" else "system"
        name = f"{area.capitalize()}{number}"
        links += (
            f"    requirement req{name} : Spec_snakeoil::requirements::Req{name};\n"
        )
        links += f"    satisfy req{name} by {part};\n"
    after(files, model, "    satisfy reqDgn028 by ", links)
    package = "Spec_snakeoil_nodes_N_2_reader_nodes_N_2_2_requirement_reader"
    after(
        files,
        model,
        "    satisfy reqRqr063Node by ",
        f"    requirement reqRqr064Node : {package}::requirements::ReqRqr064;\n"
        "    satisfy reqRqr064Node by system.reader.requirementReader;\n",
    )


def new_library(files: Files) -> None:
    path, model = SPEC / LIB, SPEC / "architecture.sysml"
    block = files.block(path, "REQ-LIB-039")
    new = requirement(
        NEW_LIBRARY, "LanguageLib", top=False, level="high", group="Demand vocabulary"
    )
    new = new.replace("- Status: ", "- Binding: fixed\n- Status: ")
    files.replace(path, block, block + new)
    after(
        files,
        path,
        "| REQ-LIB-039 | high |",
        table_row(NEW_LIBRARY, "LanguageLib", "high"),
    )
    files.replace(
        path,
        "REQ-LIB-038, REQ-LIB-039 |\n",
        "REQ-LIB-038, REQ-LIB-039, REQ-LIB-040 |\n",
    )
    package = "Spec_snakeoil_nodes_N_1_language_lib"
    after(
        files,
        model,
        "    satisfy reqLib039Node by ",
        f"    requirement reqLib040Node : {package}::requirements::ReqLib040;\n"
        "    satisfy reqLib040Node by system.languageLibrary;\n",
    )
    after(
        files,
        SPEC / "binding-map.md",
        "| REQ-LIB-039 | Misspelt name",
        f"| REQ-LIB-040 | {NEW_LIBRARY[1]} | LanguageLib | fixed | what the model author writes |\n",
    )


def after(files: Files, path: Path, start: str, new: str) -> None:
    """Write `new` below the one line that begins with `start`."""
    lines = [
        x for x in files.text(path).splitlines(keepends=True) if x.startswith(start)
    ]
    if len(lines) != 1:
        sys.exit(f"nothing installed: {path}: {len(lines)} lines {start!r}")
    files.replace(path, lines[0], lines[0] + new)


CHECKS = [
    (
        "TC-DGN-029",
        "Constraint that is too large",
        ["REQ-DGN-029"],
        "local names that each use the one before twice, 14 of them, in a constraint method and in"
        " a requirement function; 60 of them; asserts with 10001 parts; a lambda with 12 nested"
        " chained comparisons; counter cases: 13 such names (8193 parts) and asserts with exactly"
        " 10000 parts",
        "it is translated",
        "one error at the constraint naming the requirement, the limit 10000, `--max-parts` and `limits`,"
        " and nothing is written; no message for the counter cases",
        "the case with 60 names ends within 20 s",
    ),
    (
        "TC-TRN-019",
        "Part limit as an option",
        ["REQ-TRN-009"],
        "a constraint of 16385 parts; the limits 16385 and 16384 as option, in the file, and both together; the same constraint in an imported file, with the limit raised in one of the two files",
        "it is translated",
        "written with 16385, with 16384 an error naming it; the option goes before the file; only the limit of the file with the constraint counts",
        None,
    ),
    (
        "TC-TRN-020",
        "Recursion limit",
        ["REQ-TRN-010", "REQ-TRN-011"],
        "400 local names that each add 1 to the one before; the recursion limit 20000 as option, in the file, and against 1000 in the other",
        "it is translated",
        "without a limit exit code 2 and a message naming the file, the limit, the option and `limits`; with 20000 it is written with its 399 additions; the option goes before the file",
        "after the call Python has its old recursion limit",
    ),
    (
        "TC-TRN-021",
        "Limit of the parser",
        ["REQ-TRN-012"],
        "a sum of 200000 terms, and a number with 200000 signs",
        "each is translated with `--recursion-limit 20000`",
        "exit code 2 and a message that names the file and the parser of Python, but no option",
        None,
    ),
    (
        "TC-TRN-022",
        "Bad limit",
        ["REQ-TRN-013"],
        "each option without a value and with a value that is no whole number, `--max-parts 0`,"
        " `--recursion-limit 999`, and `--max-parts` twice; counter case: `--max-parts 3"
        " --recursion-limit 1000` for a constraint of 3 parts",
        "a valid model is translated",
        "exit code 2 and the usage with both options; the counter case is written",
        None,
    ),
    (
        "TC-SYN-064",
        "Limits in the file",
        ["REQ-SYN-064"],
        "a model with `so.limits(...)` below its imports: each setting alone, both, and the"
        " imported name `limits`",
        "it is translated",
        "no message, and the same result as without the call",
        None,
    ),
    (
        "TC-DGN-030",
        "Wrong call of limits",
        ["REQ-DGN-030"],
        "a call of `limits` a second time, below a definition, inside an `if` and inside a class;"
        " without an argument, without a keyword, with an unknown keyword, 0 parts, recursion 999,"
        " a bool, a float and an expression",
        "each is translated",
        "one error at the line of the call that names `limits` and what is wrong with it, and nothing is written",
        None,
    ),
    (
        "TC-LIB-040",
        "Limits in the library",
        ["REQ-LIB-040"],
        'calls with each setting and with both; `max_part=20000`, `recursion="5000"` and'
        " `20000` without a keyword",
        "strict mypy checks them",
        "no complaint about the first three; an error at the line of each of the others",
        "Python runs the call without an error",
    ),
]


def checks(files: Files) -> None:
    path = SPEC / "test-spec.md"
    rows, blocks = "", ""
    for item, title, verifies, given, when, then, more in CHECKS:
        ids = ", ".join(verifies)
        rows += f"| {item} | {ids} | component | {given} | {then} | exact (stage 1) |\n"
        blocks += (
            f"### {item} – {title}\n- Verifies: {ids}\n- Given: {given}\n- When: {when}\n"
            f"- Then: {then}\n" + (f"- And: {more}\n" if more else "") + "\n"
        )
    block = files.block(path, "TC-DGN-028")
    after(files, path, "| TC-DGN-028 |", rows)
    files.replace(path, block, block + blocks)


def records(files: Files) -> None:
    """test-requirements.md, binding-map.md, decomposition.yaml and the log."""
    path = SPEC / "test-requirements.md"
    names = ", ".join(check[0] for check in CHECKS)
    for item in ("TR-DEM-002", "TR-DEM-003"):
        block = files.block(path, item)
        if block.count("TC-DGN-028,") != 1:
            sys.exit(f"nothing installed: {path}: {item}: TC-DGN-028 not found once")
        files.replace(
            path, block, block.replace("TC-DGN-028,", f"TC-DGN-028, {names},")
        )
    path = SPEC / "binding-map.md"
    rows = "".join(
        f"| {new[0]} | {new[1]} | SnakeOILSystem | fixed | what the author is told or can set |\n"
        for new in NEW_TOP
    )
    after(files, path, "| REQ-DGN-028 |", rows)
    after(
        files,
        path,
        "| REQ-RQR-063 |",
        f"| REQ-RQR-064 | {NEW_READER[1]} | RequirementReader | open |"
        " internal step; its effect is held by a fixed item |\n",
    )
    head = (
        "| Iteration | Date | Requirement | From → to | Evidence | Amendment | Decided by |\n"
        "|---|---|---|---|---|---|---|\n"
    )
    day = signed_on()
    changes = [(item, "new → fixed") for item in NEW] + [
        ("REQ-LIB-040", "new → fixed"),
        ("REQ-RQR-064", "new → open"),
    ]
    rows = "".join(
        f"| 0 | {day} | {item} | {change} | verification V-18 | A-78 | maldun |\n"
        for item, change in changes
    )
    files.replace(path, head, head + rows)
    path = SPEC / "decomposition.yaml"
    files.replace(path, "REQ-DGN-028, ", f"REQ-DGN-028, {', '.join(NEW)}, ")
    path = SPEC / "implementation-log.md"
    files.texts[path] = files.text(path).rstrip("\n") + (
        "\n\n## Amendment A-78 (drafted 2026-12-25): limits of the translator\n"
        "- Source: V-18 of `verification-report-g-behavior-demand-4.md`, and maldun's wishes: a"
        " clear message at the recursion limit, options for both limits, and `limits` in the file. Text:"
        " `amendment-a78-limits-of-the-translator.md`; installed with `staging/a78/install.sh`.\n"
        "- Change: new REQ-DGN-029 and 030, REQ-TRN-009 to 013, REQ-SYN-064, REQ-RQR-064 and REQ-LIB-040;"
        " new TC-DGN-029 and 030, TC-SYN-064, TC-LIB-040 and"
        " TC-TRN-019 to 022 in two new protected test files. The new checks are red until the fix"
        " task.\n"
        "- Decided by: maldun (signature in the amendment)\n"
    )


def tests(pending: dict[Path, bytes]) -> None:
    """The new protected test files; they must not be there yet."""
    for source in sorted((HERE / "files").rglob("*.py")):
        target = source.relative_to(HERE / "files")
        if target.exists():
            sys.exit(f"nothing installed: {target} is there already")
        pending[target] = source.read_bytes()


def record() -> None:
    """The approvals in review-log.md: maldun signed A-78 and runs this script."""
    subprocess.run(
        [sys.executable, str(REVIEW), "--spec-dir", str(SPEC), "mark"]
        + [*NEW, "REQ-RQR-064", "REQ-LIB-040", *(check[0] for check in CHECKS)]
        + ["--by", "maldun", "--result", "approved", "--date", signed_on()]
        + ["--note", "amendment A-78, signed by maldun, recorded by install script"],
        check=True,
    )


def main() -> None:
    if not (SPEC / "test-spec.md").is_file():
        sys.exit("run from the repository root")
    if "### REQ-DGN-029 " in (SPEC / TOP).read_text(encoding="utf-8"):
        print("already installed")
        return
    if "\nStatus: Approved\n" not in AMENDMENT.read_text(encoding="utf-8"):
        sys.exit("nothing installed: A-78 is not approved")
    if not REVIEW.is_file():
        sys.exit(f"nothing installed: {REVIEW} is missing")
    files = Files()
    pending: dict[Path, bytes] = {}
    new_requirements(files)
    new_library(files)
    checks(files)
    records(files)
    tests(pending)
    for path, text in files.texts.items():
        pending[path] = text.encode("utf-8")
    for path, content in pending.items():
        path.write_bytes(content)
        print(f"changed: {path}")
    record()


main()
