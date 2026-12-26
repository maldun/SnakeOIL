"""Apply amendment A-80. Every place is checked first; only then the files are written."""

import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent
SPEC = Path("specs/snakeoil")
REVIEW = Path.home() / ".claude/skills/plan-phase/scripts/req_review.py"
TOP = "requirements.md"
RQR = "nodes/N-2-reader/nodes/N-2.2-requirement-reader/requirements.md"
AMENDMENT = SPEC / "amendment-a80-limit-texts-and-warning-exception.md"

READING = (
    " Error-free: no error is reported between the first decorator and the last line of"
    " the requirement while the file is read. A name clash of two definitions is found"
    " later and keeps the warning."
)

# item -> (file, new text, sentences added to the rationale)
CHANGES = {
    "REQ-DGN-017": (
        TOP,
        "If a constraint of an error-free requirement has the constant False as a possible"
        " result, then the SnakeOILSystem shall warn that the requirement fails in this case,"
        " naming the requirement and the line.",
        " A warning waits until the error is repaired." + READING,
    ),
    "REQ-RQR-050": (
        RQR,
        "If a constraint of an error-free requirement has the constant False as a possible"
        " result, then the RequirementReader shall report a warning naming the requirement and the"
        " line.",
        "",
    ),
    "REQ-DGN-030": (
        TOP,
        "If a call of `snakeoil.limits` stands in another place, stands twice, gives a"
        " setting twice or has anything but allowed whole numbers, then the SnakeOILSystem"
        " shall report an error naming `limits` and the line.",
        " Allowed are also no more than 2147483647. Python refuses a setting twice only"
        " when it runs the file, and the call is never run.",
    ),
    "REQ-TRN-009": (
        TOP,
        "The SnakeOILSystem shall take the part limit of a file from the option"
        " `--max-parts N` (N from 1 to 2147483647), else from `limits(max_parts=N)` in that"
        " file, else 10000.",
        "",
    ),
    "REQ-TRN-010": (
        TOP,
        "The SnakeOILSystem shall translate with the recursion limit of the option"
        " `--recursion-limit N` (N from 1000 to 2147483647), else of `limits(recursion=N)`"
        " in the named file, else of Python.",
        " Python takes no larger one than 2147483647.",
    ),
    "REQ-TRN-011": (
        TOP,
        "If a translation reaches the recursion limit of Python, then the SnakeOILSystem"
        " shall name the file it is reading or writing, the limit and how to change it, and"
        " end with exit code 2.",
        " For an imported file the message also says that `limits(recursion=N)` belongs"
        " in the translated file, the only one where it counts.",
    ),
    "REQ-TRN-012": (
        TOP,
        "If the parser of Python refuses a model as nested too deeply without a syntax"
        " error, then the SnakeOILSystem shall name the file and the parser, and end with"
        " exit code 2.",
        " More than 200 nested parentheses or 99 levels of indentation are syntax errors"
        " with a line in Python 3.12, reported as such with exit code 1.",
    ),
}
RELAXED = {"REQ-DGN-017", "REQ-TRN-012"}

# check -> (added to "Given" in the table and the scenario, added "And" line)
CHECKS = {
    "TC-DGN-017": (
        "; a written False beside an error of the same requirement, and beside an error of"
        " another one",
        "the error alone in the first case, the warning and the error in the second",
    ),
    "TC-DGN-030": (
        "; a setting twice; a value of 2147483648",
        "for these too one error at the line of the call",
    ),
    "TC-TRN-020": (
        "; the 400 names and a sum of 1000 terms in an imported file, and the names in a"
        " named file that imports another",
        "the message names the file with the names; for the imported one also the named"
        " file as the place for `limits`",
    ),
    "TC-TRN-021": (
        "; counter cases: 201 nested parentheses and 100 levels of indentation",
        "the counter cases are syntax errors with a line, exit code 1",
    ),
    "TC-TRN-022": (
        "; 2147483647 and 2147483648 for both options",
        "2147483647 is accepted, 2147483648 gives the usage",
    ),
}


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
        sys.exit("nothing installed: A-80 has no date of the decision")
    return found[0]


def line(block: str, label: str) -> str:
    found = re.findall(rf"^- {label}: .*$", block, re.M)
    if len(found) != 1:
        sys.exit(f"nothing installed: {len(found)} lines '{label}' in {block[:40]!r}")
    return found[0]


def requirements(files: Files) -> None:
    for item, (name, text, more) in CHANGES.items():
        path = SPEC / name
        block = files.block(path, item)
        new = block.replace(line(block, "Text"), f"- Text: {text}")
        rationale = line(block, "Rationale")
        new = new.replace(rationale, rationale + more)
        history = line(block, "History")
        new = new.replace(
            history,
            f"{history}; {signed_on()} changed by amendment A-80 (signed by maldun)",
        )
        files.replace(path, block, new)


def checks(files: Files) -> None:
    path = SPEC / "test-spec.md"
    for item, (given, more) in CHECKS.items():
        rows = re.findall(rf"^\| {item} \|.*$", files.text(path), re.M)
        if len(rows) != 1:
            sys.exit(f"nothing installed: {path}: {len(rows)} rows {item}")
        cells = rows[0].split(" | ")
        cells[3] += given
        cells[4] += f"; {more}"
        files.replace(path, rows[0], " | ".join(cells))
        block = files.block(path, item)
        old = line(block, "Given")
        new = block.replace(old, old + given).rstrip("\n") + f"\n- And: {more}\n\n"
        files.replace(path, block, new)


def records(files: Files) -> None:
    """binding-map.md and the log."""
    path = SPEC / "binding-map.md"
    head = (
        "| Iteration | Date | Requirement | From → to | Evidence | Amendment | Decided by |\n"
        "|---|---|---|---|---|---|---|\n"
    )
    rows = "".join(
        f"| 0 | {signed_on()} | {item} | {'relax' if item in RELAXED else 'tighten'} |"
        " verification report 5 | A-80 | maldun |\n"
        for item in CHANGES
        if item != "REQ-RQR-050"  # open
    )
    files.replace(path, head, head + rows)
    path = SPEC / "implementation-log.md"
    files.texts[path] = files.text(path).rstrip("\n") + (
        "\n\n## Amendment A-80 (drafted 2026-12-25): texts of the limits and one warning\n"
        "- Source: V-23 to V-25 of `verification-report-g-behavior-demand-5.md`, V-22 (T-62)"
        " and the exception of T-59. Text: `amendment-a80-limit-texts-and-warning-exception.md`;"
        " installed with `staging/a80/install.sh`.\n"
        "- Change: texts of REQ-DGN-017 and 030, REQ-TRN-009 to 012; more cases for"
        " TC-DGN-017, TC-DGN-030 and TC-TRN-020 to 022 in one new protected test file. The"
        " cases of V-23 are red until the fix task.\n"
        "- LLS change log: REQ-RQR-050 (open) gets the exception of REQ-DGN-017.\n"
        "- Decided by: maldun (signature in the amendment)\n"
    )


def record() -> None:
    """The approvals in review-log.md: maldun signed A-80 and runs this script."""
    subprocess.run(
        [sys.executable, str(REVIEW), "--spec-dir", str(SPEC), "mark"]
        + [*CHANGES, *CHECKS]
        + ["--by", "maldun", "--result", "approved", "--date", signed_on()]
        + ["--note", "amendment A-80, signed by maldun, recorded by install script"],
        check=True,
    )


def main() -> None:
    if not AMENDMENT.is_file():
        sys.exit("run from the repository root")
    if "changed by amendment A-80 " in (SPEC / TOP).read_text(encoding="utf-8"):
        print("already installed")
        return
    if "\nStatus: Approved\n" not in AMENDMENT.read_text(encoding="utf-8"):
        sys.exit("nothing installed: A-80 is not approved")
    if not REVIEW.is_file():
        sys.exit(f"nothing installed: {REVIEW} is missing")
    files = Files()
    requirements(files)
    checks(files)
    records(files)
    pending = {path: text.encode("utf-8") for path, text in files.texts.items()}
    for source in sorted((HERE / "files").rglob("*.py")):
        target = source.relative_to(HERE / "files")
        if target.exists():
            sys.exit(f"nothing installed: {target} is there already")
        pending[target] = source.read_bytes()
    for path, content in pending.items():
        path.write_bytes(content)
        print(f"changed: {path}")
    record()


main()
