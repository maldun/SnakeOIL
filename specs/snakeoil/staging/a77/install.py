"""Apply amendment A-77. Every place is checked first; only then the files are written."""

import hashlib
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent
SPEC = Path("specs/snakeoil")
REVIEW = Path.home() / ".claude/skills/plan-phase/scripts/req_review.py"
TOP = "requirements.md"
RQR = "nodes/N-2-reader/nodes/N-2.2-requirement-reader/requirements.md"
SIGNED = "by amendment A-77 (signed by maldun)"
WHOLE_NODE = (
    "- Whole-node: needs reader and writer together; decided on the whole translator"
    " at integration step 6 of N-0\n"
)

# SHA-256 of each protected test file as it was when this change was staged
BEFORE = {
    "tests/acceptance/reader/test_read_requirements_demand.py": "fe07718a5b8d083eb9c910e222fd798136756b898cd940c693e1587ccc98b91d",
    "tests/acceptance/translate/test_translate_demand_problems.py": "a8f2575d14ee49bd79c98b81541ee7c11dddd469ef69045aecd6e92c9f57fb0b",
}

NEW_TOP = (
    "REQ-DGN-028",
    "Local name that is not used",
    "Demand mistakes",
    "If a constraint function assigns a local name that nothing reads, then the SnakeOILSystem"
    " shall warn that the name is not used and ask whether an assert is missing, naming the name"
    " and its line.",
    "The expression is not in the result; often an `assert` was forgotten. Decided by maldun"
    " (2026-12-24). Example: `late = c.time > 9.0` and then `assert c.ringing`.",
)
NEW_READER = (
    "REQ-RQR-063",
    "Local name that is not used",
    "Demand problems",
    "If a constraint function assigns a local name that nothing reads, then the RequirementReader"
    " shall report a warning that the name is not used, naming the name and its line.",
    "DGN-028.",
)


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
    top, reader, model = SPEC / TOP, SPEC / RQR, SPEC / "architecture.sysml"
    block = files.block(top, "REQ-DGN-027")
    files.replace(top, block, block + requirement(NEW_TOP, "SnakeOILSystem", top=True))
    row = "| REQ-DGN-027 | top | FR-13, NFR-3 | SnakeOILSystem | – | – | – | Approved |\n"
    files.replace(top, row, row + row.replace("REQ-DGN-027", "REQ-DGN-028"))
    lines = [x for x in files.text(top).splitlines() if x.startswith("| 23 | Demand mistakes |")]
    if len(lines) != 1:
        sys.exit("nothing installed: group 23 not found once")
    files.replace(top, lines[0] + "\n", lines[0].removesuffix(" |") + ", REQ-DGN-028 |\n")
    block = files.block(reader, "REQ-RQR-062")
    files.replace(reader, block, block + requirement(NEW_READER, "RequirementReader", top=False))
    row = "| REQ-RQR-062 | low | REQ-RDR-009 | RequirementReader | – | – | – | Approved |\n"
    files.replace(reader, row, row + row.replace("REQ-RQR-062", "REQ-RQR-063"))
    files.replace(reader, "REQ-RQR-053, REQ-RQR-055 |\n", "REQ-RQR-053, REQ-RQR-055, REQ-RQR-063 |\n")
    line = "    satisfy reqDgn027 by system.diagnostics;\n"
    files.replace(
        model,
        line,
        line
        + "    requirement reqDgn028 : Spec_snakeoil::requirements::ReqDgn028;\n"
        + "    satisfy reqDgn028 by system.diagnostics;\n",
    )
    line = "    satisfy reqRqr062Node by system.reader.requirementReader;\n"
    package = "Spec_snakeoil_nodes_N_2_reader_nodes_N_2_2_requirement_reader"
    files.replace(
        model,
        line,
        line
        + f"    requirement reqRqr063Node : {package}::requirements::ReqRqr063;\n"
        + "    satisfy reqRqr063Node by system.reader.requirementReader;\n",
    )


def changed_requirements(files: Files) -> None:
    reader = SPEC / RQR
    files.in_block(
        reader,
        "REQ-RQR-055",
        "or has a default or a return annotation other than `bool`",
        "or has a default, type parameters or a return annotation other than `bool`",
    )
    files.changed(reader, "REQ-RQR-055")


def checks(files: Files) -> None:
    path = SPEC / "test-spec.md"
    given = (
        "a local name `late` that nothing reads: in a constraint method, before a single return,"
        " in a requirement function, and one that reads another local name; counter cases:"
        " `late` asserted, as the condition of an `if`, read through another name, returned,"
        " and inside `always(...)`"
    )
    then = "one warning naming `late` and its line; no message for the counter cases"
    rows = re.findall(r"^\| TC-DGN-027 \|.*\n", files.text(path), re.M)
    if len(rows) != 1:
        sys.exit("nothing installed: row of TC-DGN-027 not found once")
    block = files.block(path, "TC-DGN-027")
    files.replace(
        path,
        rows[0],
        rows[0]
        + f"| TC-DGN-028 | REQ-DGN-028 | component | {given} | {then} | exact (stage 1) |\n",
    )
    files.replace(
        path,
        block,
        block
        + "### TC-DGN-028 – Local name that is not used\n- Verifies: REQ-DGN-028\n"
        + f"- Given: {given}\n- When: it is translated\n- Then: {then}\n"
        + "- And: the exit code is 0 and the result is written\n\n",
    )
    old = "with two parameters, with a default, and with `-> int`"
    new = "with two parameters, with a default, with `-> int`, and with a type parameter `[T]`"
    files.in_block(path, "TC-RQR-055", old, new)
    files.replace(path, f"| requirement functions {old} |", f"| requirement functions {new} |")


def records(files: Files) -> None:
    """test-requirements.md, binding-map.md, decomposition.yaml and the log."""
    path = SPEC / "test-requirements.md"
    for item in ("TR-DEM-002", "TR-DEM-003"):
        files.in_block(path, item, "TC-DGN-027,", "TC-DGN-027, TC-DGN-028,")
    path = SPEC / "binding-map.md"
    title = "Local name that is not used"
    for old, new, who, how, why in (
        ("REQ-DGN-027", "REQ-DGN-028", "SnakeOILSystem", "fixed", "what the author is told"),
        (
            "REQ-RQR-062",
            "REQ-RQR-063",
            "RequirementReader",
            "open",
            "internal step; its effect is held by a fixed item",
        ),
    ):
        found = re.findall(rf"^\| {old} \|.*\n", files.text(path), re.M)
        if len(found) != 1:
            sys.exit(f"nothing installed: {path}: row of {old} not found once")
        files.replace(path, found[0], found[0] + f"| {new} | {title} | {who} | {how} | {why} |\n")
    head = (
        "| Iteration | Date | Requirement | From → to | Evidence | Amendment | Decided by |\n"
        "|---|---|---|---|---|---|---|\n"
    )
    files.replace(
        path,
        head,
        head
        + "| 0 | 2026-12-24 | REQ-DGN-028 | new → fixed | verification V-15 | A-77 | maldun |\n"
        + "| 0 | 2026-12-24 | REQ-RQR-063 | new → open | verification V-15 | A-77 | maldun |\n",
    )
    path = SPEC / "decomposition.yaml"
    files.replace(path, "REQ-DGN-027, ", "REQ-DGN-027, REQ-DGN-028, ")
    path = SPEC / "implementation-log.md"
    files.texts[path] = files.text(path).rstrip("\n") + (
        "\n\n## Amendment A-77 (drafted 2026-12-24): unused local name, type parameters\n"
        "- Source: V-15 and V-16 of `verification-report-g-behavior-demand-2.md`. Text:"
        " `amendment-a77-unused-name-type-parameters.md`; installed with `staging/a77/install.sh`.\n"
        "- Change: new REQ-DGN-028 and REQ-RQR-063; new text of REQ-RQR-055; new TC-DGN-028,"
        " extended TC-RQR-055. The new checks are red until the fix task T-58.\n"
        "- Decided by: maldun (signature in the amendment)\n"
    )


def tests(pending: dict[Path, bytes]) -> None:
    for source in sorted((HERE / "files").rglob("*.py")):
        target = source.relative_to(HERE / "files")
        found = hashlib.sha256(target.read_bytes()).hexdigest()
        if found != BEFORE[target.as_posix()]:
            sys.exit(f"nothing installed: {target} is not the file this was staged for")
        pending[target] = source.read_bytes()


def record() -> None:
    """The approvals in review-log.md: maldun signed A-77 and runs this script."""
    subprocess.run(
        [sys.executable, str(REVIEW), "--spec-dir", str(SPEC), "mark"]
        + ["REQ-DGN-028", "REQ-RQR-063", "REQ-RQR-055", "TC-DGN-028", "TC-RQR-055"]
        + ["--by", "maldun", "--result", "approved", "--date", "2026-12-24"]
        + ["--note", "amendment A-77, signed by maldun, recorded by install script"],
        check=True,
    )


def main() -> None:
    if not (SPEC / "test-spec.md").is_file():
        sys.exit("run from the repository root")
    if "### REQ-DGN-028 " in (SPEC / TOP).read_text(encoding="utf-8"):
        print("already installed")
        return
    amendment = SPEC / "amendment-a77-unused-name-type-parameters.md"
    if "\nStatus: Approved\n" not in amendment.read_text(encoding="utf-8"):
        sys.exit("nothing installed: A-77 is not approved")
    if not REVIEW.is_file():
        sys.exit(f"nothing installed: {REVIEW} is missing")
    files = Files()
    pending: dict[Path, bytes] = {}
    changed_requirements(files)
    new_requirements(files)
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
