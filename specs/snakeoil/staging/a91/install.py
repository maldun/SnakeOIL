"""Install A-91 and its red test. Run by maldun.

python3 specs/snakeoil/staging/a91/install.py [--check]

Run from the repository root of the worktree. `--check` reads only. It can be run a
second time without harm.
"""

import pathlib
import sys

ROOT = pathlib.Path.cwd()
SPEC = ROOT / "specs" / "snakeoil"
TEST = "tests/acceptance/translate/test_import_python_modules.py"
SOURCE = pathlib.Path(__file__).resolve().parent / "tree" / TEST
REQS = SPEC / "requirements.md"
SRD = SPEC / "nodes/N-2-reader/nodes/N-2.1-structure-reader/requirements.md"
TESTSPEC = SPEC / "test-spec.md"
TESTREQ = SPEC / ("test-" + "requirements.md")
SUBGOALS = "G-IMPORT.PAIR, G-IMPORT.HIDING, G-IMPORT.PACKAGES, G-IMPORT.CONCEPT, G-IMPORT.OMG, G-IMPORT.PROMISE"

REQUIREMENT = """### REQ-IMP-026 – Dotted module of Python
- Level: top   Subject: SnakeOILSystem
- Group: Import faults
- Text: If a model file imports from a dotted module of Python itself, then the SnakeOILSystem shall report an error saying that this import needs the overlay.
- Rationale: The core runs nothing, so it cannot use such a module (FR-27). Example: `from collections.abc import Sequence`.
- Parent: HR-016
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-IMPORT
- Verified by: TC-IMP-028
- Binding: fixed
- Status: Draft
- History: 2026-12-27 added by A-91
"""
ROW = "| TC-IMP-028 | REQ-IMP-026 | end-to-end | 1 | one model each with `import os.path` and `from collections.abc import Sequence` in line 3; each is translated | exit code 1, one error at line 3 naming the module and the overlay, no result file | exact (stage 1) |"
SCENARIO = """### TC-IMP-028 – Dotted module of Python
- Verifies: REQ-IMP-026
- Given: one model each with `import os.path` and `from collections.abc import Sequence`, in line 3
- When: each is translated
- Then: exit code 1, one error at line 3 that names the module and the overlay, and no result file
"""

# (file, old text, new text)
REPLACE = [
    (REQS, "from a dotted module or relatively, then",
     "from a dotted module that is not Python's own or relatively, then"),
    (SRD, "imports a module of Python itself other than typing and `__future__`, then",
     "imports a module of Python itself without a dot in its name, other than typing and `__future__`, then"),
    (SRD, "REQ-IMP-014 and REQ-IMP-008 (A-90).",
     "REQ-IMP-014 and REQ-IMP-008 (A-90). Dotted modules: REQ-IMP-026 (A-91)."),
    (REQS, "REQ-IMP-015, REQ-IMP-016 |", "REQ-IMP-015, REQ-IMP-016, REQ-IMP-026 |"),
    (TESTREQ, "TC-IMP-025, TC-IMP-026, TC-IMP-027\n",
     "TC-IMP-025, TC-IMP-026, TC-IMP-027, TC-IMP-028\n"),
    (TESTREQ, "TC-IMP-017, TC-IMP-018, TC-IMP-027\n",
     "TC-IMP-017, TC-IMP-018, TC-IMP-027, TC-IMP-028\n"),
]
# (file, start of the line after which it goes, text)
AFTER_LINE = [
    (TESTSPEC, "| TC-IMP-027 |", ROW),
    (SPEC / "goals/G-MVP/goal.md", "| A-90 |",
     "| A-91 | REQ-SRD-093 (dotted modules leave it; G-IMPORT.PAIR) | maldun | 2026-12-27 |"),
    (SPEC / "goals/G-IMPORT/goal.md", "| REQ-IMP-025 |",
     f"| REQ-IMP-026 | {SUBGOALS} | Rule of the pair, every later example builds on it |"),
    (SPEC / "binding-map.md", "| REQ-IMP-025 |",
     "| REQ-IMP-026 |  | SnakeOILSystem | HR-016 | set by A-91 | scenario is the witness | TC-IMP-028 | fixed |  |  |"),
    (SPEC / "architecture.sysml", "    satisfy reqImp025 by",
     "    requirement reqImp026 : Spec_snakeoil::requirements::ReqImp026;\n    satisfy reqImp026 by system;"),
]
# (file, heading of the block after which it goes, block)
AFTER_BLOCK = [
    (REQS, "### REQ-IMP-025 ", REQUIREMENT),
    (TESTSPEC, "### TC-IMP-027 ", SCENARIO),
]


def after_block(text, heading, block):
    """The text with the block behind the one that has this heading."""
    start = text.index(heading)
    end = text.find("\n### ", start)
    head = text if end < 0 else text[: end + 1]
    rest = "" if end < 0 else text[end + 1 :]
    # another heading of a higher level also ends the block
    other = head.find("\n## ", start)
    if other >= 0:
        head, rest = head[: other + 1], head[other + 1 :] + rest
    return head.rstrip("\n") + "\n\n" + block + ("\n" + rest if rest else "")


def main():
    check = "--check" in sys.argv[1:]
    if not REQS.is_file():
        sys.exit("run from the repository root")
    texts, problems = {}, []

    def text(path):
        return texts.setdefault(path, path.read_text("utf-8"))

    for path, old, new in REPLACE:
        if new in text(path):
            continue
        if text(path).count(old) == 1:
            texts[path] = text(path).replace(old, new)
        else:
            problems.append(f"{path.relative_to(ROOT)}: {old}")
    for path, start, new in AFTER_LINE:
        if new in text(path):
            continue
        lines = [x for x in text(path).splitlines() if x.startswith(start)]
        if len(lines) == 1:
            texts[path] = text(path).replace(lines[0], f"{lines[0]}\n{new}")
        else:
            problems.append(f"{path.relative_to(ROOT)}: line {start}")
    for path, heading, block in AFTER_BLOCK:
        if block.splitlines()[0] in text(path):
            continue
        if text(path).count(heading) == 1:
            texts[path] = after_block(text(path), heading, block)
        else:
            problems.append(f"{path.relative_to(ROOT)}: {heading}")
    target = ROOT / TEST
    if target.exists() and target.read_bytes() != SOURCE.read_bytes():
        problems.append(f"{TEST} exists and differs")
    for problem in problems:
        print("PROBLEM:", problem)
    if problems:
        sys.exit(1)
    for path, new in texts.items():
        changed = new != path.read_text("utf-8")
        print("change" if changed else "same  ", path.relative_to(ROOT))
        if changed and not check:
            path.write_text(new, "utf-8")
    print("would write" if check else "write ", TEST)
    if not check:
        target.write_bytes(SOURCE.read_bytes())


main()
