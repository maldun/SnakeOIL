"""Apply amendment A-81. Every place is checked first; only then the files are written."""

import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent
SPEC = Path("specs/snakeoil")
REVIEW = Path.home() / ".claude/skills/plan-phase/scripts/req_review.py"
TOP = "requirements.md"
RQR = "nodes/N-2-reader/nodes/N-2.2-requirement-reader/requirements.md"
AMENDMENT = SPEC / "amendment-a81-top-level-limits-and-version-warning.md"
OLD_TESTS = Path("tests/acceptance/translate/test_translate_limits_a78.py")

# item -> (file, new text, sentences added to the rationale)
CHANGES = {
    "REQ-SYN-064": (
        TOP,
        "The SnakeOILSystem shall accept one top-level call of `snakeoil.limits` with"
        " `max_parts`, `recursion` or both in a file, above its first definition, and write"
        " nothing for it.",
        " A top-level call is a statement at the top level of the file that is nothing but"
        " the call. Only it is a setting. A call anywhere else sets nothing and gets no"
        " error of `limits`; the message of its place says what happens to it.",
    ),
    "REQ-DGN-030": (
        TOP,
        "If a top-level call of `snakeoil.limits` is a second one, follows a"
        " definition, repeats a setting or has anything but allowed whole numbers, then"
        " the SnakeOILSystem shall report an error naming `limits` and the line.",
        " Calls elsewhere are not searched for: the search through every expression was"
        " itself stopped by the recursion limit that the file raises (V-27).",
    ),
    "REQ-DGN-026": (
        TOP,
        "If an error-free version gives a value that no requirement it derives from has,"
        " then the SnakeOILSystem shall warn that no constraint uses the value, naming the"
        " value and its line.",
        " A warning waits until the error is repaired, as for REQ-DGN-017. Error-free: no"
        " error is reported between the first decorator and the last line of the version"
        " while the file is read.",
    ),
    "REQ-RQR-061": (
        RQR,
        "If an error-free version gives a value that no requirement it derives from has,"
        " then the RequirementReader shall report a warning that no constraint uses the"
        " value, naming the value and its line.",
        "",
    ),
}
RELAXED = {"REQ-DGN-030", "REQ-DGN-026"}

# check -> (text in "Given" to replace, its new form, added to "Given", added "And" line)
CHECKS = {
    "TC-DGN-030": (
        "a second time, below a definition, inside an `if` and inside a class;",
        "a second time and below a definition;",
        "; counter cases: a call that sets 1 part inside an `if`, in an assignment, in a"
        " function, in a part and in a constraint",
        "a counter case gives the one message of its place, none of `limits`, and no limit",
    ),
    "TC-TRN-020": (
        "",
        "",
        "; a sum of 1000 terms with the recursion limit 20000 in the same file",
        "the sum is written without a message",
    ),
    "TC-DGN-026": (
        "",
        "",
        "; a new value beside an error in the same version, and beside an error of"
        " another requirement",
        "the error alone in the first case, the warning and the error in the second",
    ),
}
# the two cases of the protected test that the new rule turns into counter cases
REMOVED = (
    """        (
            with_limits("if True:", "    so.limits(max_parts=5)"),
            _FINE,
            "so.limits(",
            _PLACE,
        ),
        (
            with_limits(),
            "class Bell(Part):\\n    so.limits(max_parts=5)\\n",
            "so.limits(",
            _PLACE,
        ),
""",
    """        "inside an if",
        "inside a class",
""",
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
        sys.exit("nothing installed: A-81 has no date of the decision")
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
            f"{history}; {signed_on()} changed by amendment A-81 (signed by maldun)",
        )
        files.replace(path, block, new)


def checks(files: Files) -> None:
    path = SPEC / "test-spec.md"
    for item, (old_part, new_part, given, more) in CHECKS.items():
        rows = re.findall(rf"^\| {item} \|.*$", files.text(path), re.M)
        if len(rows) != 1:
            sys.exit(f"nothing installed: {path}: {len(rows)} rows {item}")
        cells = rows[0].split(" | ")
        block = files.block(path, item)
        old = line(block, "Given")
        if old_part:
            if old_part not in cells[3] or old_part not in old:
                sys.exit(f"nothing installed: {path}: {item} has another Given")
            cells[3] = cells[3].replace(old_part, new_part)
        cells[3] += given
        cells[4] += f"; {more}"
        files.replace(path, rows[0], " | ".join(cells))
        changed = old.replace(old_part, new_part) if old_part else old
        new = block.replace(old, changed + given).rstrip("\n") + f"\n- And: {more}\n\n"
        files.replace(path, block, new)


def old_tests(files: Files) -> None:
    for part in REMOVED:
        files.replace(OLD_TESTS, part, "")


def records(files: Files) -> None:
    """binding-map.md and the log."""
    path = SPEC / "binding-map.md"
    head = (
        "| Iteration | Date | Requirement | From → to | Evidence | Amendment | Decided by |\n"
        "|---|---|---|---|---|---|---|\n"
    )
    rows = "".join(
        f"| 0 | {signed_on()} | {item} | {'relax' if item in RELAXED else 'tighten'} |"
        " verification report 6 | A-81 | maldun |\n"
        for item in CHANGES
        if item not in ("REQ-RQR-061", "REQ-SYN-064")  # open, and reworded only
    )
    files.replace(path, head, head + rows)
    path = SPEC / "implementation-log.md"
    files.texts[path] = files.text(path).rstrip("\n") + (
        "\n\n## Amendment A-81 (drafted 2026-12-25): top-level limits and one warning\n"
        "- Source: V-27, V-28 and V-30 of `verification-report-g-behavior-demand-6.md`."
        " Text: `amendment-a81-top-level-limits-and-version-warning.md`; installed with"
        " `staging/a81/install.sh`.\n"
        "- Change: texts of REQ-SYN-064, REQ-DGN-026 and 030; more cases for TC-DGN-026,"
        " TC-DGN-030 and TC-TRN-020 in one new protected test file; two cases of"
        " `test_translate_limits_a78.py` removed. Six new cases are red until T-72.\n"
        "- LLS change log: REQ-RQR-061 (open) gets the exception of REQ-DGN-017.\n"
        "- Decided by: maldun (signature in the amendment)\n"
    )


def record() -> None:
    """The approvals in review-log.md: maldun signed A-81 and runs this script."""
    subprocess.run(
        [sys.executable, str(REVIEW), "--spec-dir", str(SPEC), "mark"]
        + [*CHANGES, *CHECKS]
        + ["--by", "maldun", "--result", "approved", "--date", signed_on()]
        + ["--note", "amendment A-81, signed by maldun, recorded by install script"],
        check=True,
    )


def main() -> None:
    if not AMENDMENT.is_file():
        sys.exit("run from the repository root")
    if "changed by amendment A-81 " in (SPEC / TOP).read_text(encoding="utf-8"):
        print("already installed")
        return
    if "\nStatus: Approved\n" not in AMENDMENT.read_text(encoding="utf-8"):
        sys.exit("nothing installed: A-81 is not approved")
    if not REVIEW.is_file():
        sys.exit(f"nothing installed: {REVIEW} is missing")
    files = Files()
    requirements(files)
    checks(files)
    old_tests(files)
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
