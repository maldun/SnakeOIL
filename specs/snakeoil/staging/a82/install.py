"""Apply amendment A-82. Every place is checked first; only then the files are written."""

import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent
SPEC = Path("specs/snakeoil")
REVIEW = Path.home() / ".claude/skills/plan-phase/scripts/req_review.py"
TOP = "requirements.md"
AMENDMENT = SPEC / "amendment-a82-overlay-refuses-lost-requirements.md"

ITEM, CHECK = "REQ-DGN-041", "TC-DGN-041"
TITLE = "Requirement that the overlay cannot write"
GROUP = "Problems and diagnostics"
PARENT = "FR-13, FR-24, NFR-3"
TEXT = (
    "If the overlay cannot write a requirement of a model into the plain model, then the"
    " SnakeOILSystem shall report an error naming the requirement and its line, and write no"
    " file."
)
RATIONALE = (
    "NFR-3: a plain model that lacks a requirement looks complete and is not. Today this"
    " holds for a requirement function, a method `constraint` and a version"
    " of it; the translator writes all three without the overlay. The name is that of the"
    " class or function. A requirement of an imported file is not part of the plain model:"
    " that file is imported as before. Example: `def positive(c: Clock) -> bool` below"
    ' `@requirement(id="R1")`.'
)

GIVEN = (
    "a requirement function, with and without code that builds a part; a method `constraint`"
    " with a value, and a version of it; counter cases: a class with a lambda, and a"
    " requirement function in an imported file"
)
WHEN = "the overlay makes the plain model"
THEN = (
    "one error that names the class or function and its line, exit code 1, and no file;"
    " the counter cases are written"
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


def signed_on() -> str:
    """The date of the decision in the amendment."""
    found = re.findall(
        r"^- Date: (\d{4}-\d\d-\d\d)\b",
        AMENDMENT.read_text(encoding="utf-8"),
        re.M,
    )
    if len(found) != 1:
        sys.exit("nothing installed: A-82 has no date of the decision")
    return found[0]


def after(files: Files, path: Path, start: str, new: str) -> None:
    """Write `new` below the one line that begins with `start`."""
    lines = [
        x for x in files.text(path).splitlines(keepends=True) if x.startswith(start)
    ]
    if len(lines) != 1:
        sys.exit(f"nothing installed: {path}: {len(lines)} lines {start!r}")
    files.replace(path, lines[0], lines[0] + new)


def requirement(files: Files) -> None:
    """The text, its group and table rows, and the line in the architecture."""
    top, model = SPEC / TOP, SPEC / "architecture.sysml"
    lines = [
        f"### {ITEM} – {TITLE}",
        "- Level: top   Subject: SnakeOILSystem",
        f"- Group: {GROUP}",
        f"- Text: {TEXT}",
        f"- Rationale: {RATIONALE}",
        f"- Parent: {PARENT}",
        "- Priority: Must",
        "- Verification method: Test",
        "- Acceptance criterion: a test of this requirement passes on its worked example"
        " in the test spec",
        f"- Verified by: {CHECK}",
        "- Whole-node: the overlay is no node of its own; decided by its check on the"
        " whole system",
        "- Binding: fixed",
        "- Status: Approved",
        f"- History: {signed_on()} added by amendment A-82 (signed by maldun)",
    ]
    block = files.block(top, "REQ-DGN-007")
    files.replace(top, block, block + "\n".join(lines) + "\n\n")
    row = f"| {ITEM} | top | {PARENT} | SnakeOILSystem | – | – | {CHECK} | Approved |\n"
    after(files, top, "| REQ-DGN-030 | top |", row)
    path = SPEC / "decomposition.yaml"
    files.replace(path, "REQ-DGN-030, ", f"REQ-DGN-030, {ITEM}, ")
    row = next(
        (x for x in files.text(top).splitlines() if x.startswith(f"| 7 | {GROUP} |")),
        "",
    )
    if not row.endswith("REQ-DGN-007 |"):
        sys.exit(f"nothing installed: {top}: the row of group 7 is not as expected")
    files.replace(top, row, f"{row[:-2]}, {ITEM} |")
    after(
        files,
        model,
        "    satisfy reqDgn030 by ",
        "    requirement reqDgn041 : Spec_snakeoil::requirements::ReqDgn041;\n"
        "    satisfy reqDgn041 by system.diagnostics;\n",
    )


def check(files: Files) -> None:
    path = SPEC / "test-spec.md"
    row = f"| {CHECK} | {ITEM} | component | {GIVEN} | {THEN} | exact (stage 1) |\n"
    block = (
        f"### {CHECK} – {TITLE}\n- Verifies: {ITEM}\n- Given: {GIVEN}\n"
        f"- When: {WHEN}\n- Then: {THEN}\n\n"
    )
    old = files.block(path, "TC-DGN-030")
    after(files, path, "| TC-DGN-030 |", row)
    files.replace(path, old, old + block)


def records(files: Files) -> None:
    """test-requirements.md, binding-map.md and the log."""
    path = SPEC / "test-requirements.md"
    for item in ("TR-DEM-002", "TR-DEM-003"):
        block = files.block(path, item)
        if block.count("TC-DGN-030,") != 1:
            sys.exit(f"nothing installed: {path}: {item}: TC-DGN-030 not found once")
        files.replace(
            path, block, block.replace("TC-DGN-030,", f"TC-DGN-030, {CHECK},")
        )
    path = SPEC / "binding-map.md"
    after(
        files,
        path,
        "| REQ-DGN-030 | Wrong call of limits |",
        f"| {ITEM} | {TITLE} | SnakeOILSystem | fixed | what the author is told |\n",
    )
    head = (
        "| Iteration | Date | Requirement | From → to | Evidence | Amendment | Decided by |\n"
        "|---|---|---|---|---|---|---|\n"
    )
    change = (
        f"| 0 | {signed_on()} | {ITEM} | new → fixed | verification V-31 | A-82 |"
        " maldun |\n"
    )
    files.replace(path, head, head + change)
    path = SPEC / "implementation-log.md"
    files.texts[path] = files.text(path).rstrip("\n") + (
        "\n\n## Amendment A-82 (drafted 2026-12-25): requirements the overlay cannot"
        " write\n"
        "- Source: V-31 of `verification-report-g-behavior-demand-6.md`. Text:"
        " `amendment-a82-overlay-refuses-lost-requirements.md`; installed with"
        " `staging/a82/install.sh`.\n"
        "- Change: new REQ-DGN-041 and TC-DGN-041 in one new protected test file. Four of"
        " its six cases are red until T-73.\n"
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
    """The approvals in review-log.md: maldun signed A-82 and runs this script."""
    subprocess.run(
        [sys.executable, str(REVIEW), "--spec-dir", str(SPEC), "mark", ITEM, CHECK]
        + ["--by", "maldun", "--result", "approved", "--date", signed_on()]
        + ["--note", "amendment A-82, signed by maldun, recorded by install script"],
        check=True,
    )


def main() -> None:
    if not AMENDMENT.is_file():
        sys.exit("run from the repository root")
    if f"### {ITEM} " in (SPEC / TOP).read_text(encoding="utf-8"):
        print("already installed")
        return
    if "\nStatus: Approved\n" not in AMENDMENT.read_text(encoding="utf-8"):
        sys.exit("nothing installed: A-82 is not approved")
    if not REVIEW.is_file():
        sys.exit(f"nothing installed: {REVIEW} is missing")
    files = Files()
    pending: dict[Path, bytes] = {}
    requirement(files)
    check(files)
    records(files)
    tests(pending)
    for path, text in files.texts.items():
        pending[path] = text.encode("utf-8")
    for path, content in pending.items():
        path.write_bytes(content)
        print(f"changed: {path}")
    record()


main()
