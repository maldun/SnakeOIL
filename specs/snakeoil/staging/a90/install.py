"""Install A-90 and the red tests of G-IMPORT.PAIR. Run by maldun.

python3 specs/snakeoil/staging/a90/install.py [--check]

Run from the repository root of the worktree. `--check` reads only. It can be run a
second time without harm.
"""

import pathlib
import sys

ROOT = pathlib.Path.cwd()
SPEC = ROOT / "specs" / "snakeoil"
TREE = pathlib.Path(__file__).resolve().parent / "tree"
READER = SPEC / "nodes" / "N-2-reader" / "nodes" / "N-2.1-structure-reader" / "requirements.md"
TESTREQ = SPEC / ("test-" + "requirements.md")
TESTSPEC = SPEC / "test-spec.md"
# the one installed test that A-90 replaces
REPLACED = {"tests/acceptance/reader/test_read_structure_a20.py"}


def ids(*numbers):
    return ", ".join(f"TC-IMP-{n:03}" for n in numbers)


GROUP = "Import checks"
# (title, checks, requirement, kind, text, rationale, credibility aspect, verified by)
TRS = [
    ("Isolation of the import checks", ids(*range(1, 28)), "REQ-IMP-001", "setup",
     "Each check shall write its files and results in a temporary folder of its own, use no network, and pass in any order and alone.",
     "An imported file left by another check could be found in place of a missing one.",
     "measurement conditions", "inspection"),
    ("One fault for each set", ids(8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 27), "REQ-IMP-008", "unit",
     "Each set shall hold one fault; the check shall require exactly one error at the line counted in the source, exit code 1 and no new result file.",
     "With two faults or an uncounted second message a wrong rule can still give the expected line. For TC-IMP-009, 012, 013, 015, 017 and 027 the same set without the fault is translated too.",
     "reference accuracy", "known answer"),
    ("Expected results are written by hand", ids(1, 2, 3, 4, 5, 6, 19, 20, 21, 22, 26), "REQ-IMP-003", "unit",
     "The expected lines and golden files shall be written from the requirement texts and the SysML v2 forms, not copied from a run of the translator.",
     "A copied output passes whatever it says. TC-IMP-022 compares two results with each other and first requires that both exist.",
     "reference accuracy", "known answer"),
    ("A file that must not be read shows itself", ids(7), "REQ-IMP-007", "setup",
     "The file in the other folder shall be no valid Python, and the check shall require that no syntax error is reported.",
     "A valid file could be read without a trace.",
     "measurement conditions", "known answer"),
    ("The stand-in for the pilot", ids(23, 24), "REQ-IMP-023", "setup",
     "The stand-in shall record every session with its files in order and answer in the form of the recorded transcripts of the real pilot; every order of the arguments shall be tried.",
     "The real pilot does not say in which order it was given the files. TC-IMP-026 runs the same command with the real pilot.",
     "stand-in fidelity", "known answer"),
    ("The real pilot and the real container", ids(25, 26), "REQ-IMP-022", "setup",
     "The checks shall use the pinned pilot and the development image; an unavailable pilot or container shall fail the check and not skip it; the pilot shall reject the importing file alone.",
     "Only the pilot is an independent judge (HR-002); if it accepted the file alone, it would not look at the imports.",
     "stand-in fidelity", "known answer"),
]


def tr_blocks():
    blocks = ""
    for n, (title, checks, req, kind, text, why, aspect, verified) in enumerate(TRS, 1):
        blocks += (
            f"\n### TR-IMP-{n:03} – {title}\n- Applies to: {checks}\n- Requirement: {req}\n"
            f"- Group: {GROUP}\n- Kind: {kind}\n- Text: {text}\n- Rationale: {why}\n"
            f"- Credibility aspect: {aspect}\n- Verified by: {verified}\n- Status: Draft\n"
        )
    return blocks


OLD21 = "`car` imports `gearbox` and `engine`, `gearbox` imports `engine`; the car binds its engine's speed to that of the gearbox's engine"
NEW21 = "`car` imports `gearbox` and `engine`, `gearbox` imports `engine`; the speeds of the engine and of the gearbox have the unit type `Rpm` of `engine`, and the car binds them"
MVP = "| A-90 | REQ-SRD-093 (relative imports leave it; G-IMPORT.PAIR) | maldun | 2026-12-27 |\n"

# (file, old text, new text); done already if the new text is there
EDITS = [
    (READER,
     "- Text: If a model imports a module other than snakeoil, snakeoil.lib modules, typing and __future__, or imports relatively, then the StructureReader shall report a warning with the module and the line.",
     "- Text: If a model imports a module of Python itself other than typing and `__future__`, then the StructureReader shall report a warning with the module and the line."),
    (READER,
     "so another module cannot add to the model. Example: `import os`.\n",
     "so another module cannot add to the model. Relative imports and modules that are no part of Python: REQ-IMP-014 and REQ-IMP-008 (A-90). Example: `import os`.\n"),
    (TESTSPEC,
     "| TC-SRD-097 | REQ-SRD-093 | unit | 1 | imports of `__future__`, typing, os and a relative import | two warnings (os, relative) |",
     "| TC-SRD-097 | REQ-SRD-093 | unit | 1 | imports of `__future__`, typing and os | one warning (os) |"),
    (TESTSPEC,
     "- Note: amendment A-20 (findings of the slice 8 verification)\n- Given: `from __future__ import annotations`, `from typing import Literal`, `import os` and `from . import helper`\n- When: it is read\n- Then: two warnings, at `import os` naming os and at the relative import, and no error\n",
     "- Note: amendment A-20 (findings of the slice 8 verification); A-90: without the relative import\n- Given: `from __future__ import annotations`, `from typing import Literal` and `import os`\n- When: it is read\n- Then: one warning, at `import os` naming os, and no error\n"),
    (TESTSPEC, OLD21, NEW21),
]


def edited(missing):
    """Every changed document as {path: new text}."""
    texts = {}

    def text(path):
        return texts.setdefault(path, path.read_text("utf-8"))

    for path, old, new in EDITS:
        if old in text(path):
            texts[path] = text(path).replace(old, new)
        elif new not in text(path):
            missing.append(f"{path.relative_to(ROOT)}: {old[:60]}")

    if "### TR-IMP-001 " not in text(TESTREQ):
        row = next((x for x in text(TESTREQ).splitlines() if x.startswith("| 15 | Relation checks |")), None)
        if row is None:
            missing.append("test requirements: row of the group Relation checks")
        else:
            members = ", ".join(f"TR-IMP-{n:03}" for n in range(1, len(TRS) + 1))
            new = f"{row}\n| 16 | {GROUP} | The checks of G-IMPORT.PAIR | {members} |"
            texts[TESTREQ] = text(TESTREQ).replace(row, new).rstrip("\n") + "\n" + tr_blocks()

    goal = SPEC / "goals" / "G-MVP" / "goal.md"
    if MVP not in text(goal):
        head, mark, rest = text(goal).partition("## Joint amendments\n")
        lines = rest.splitlines(keepends=True)
        end = next((i for i, x in enumerate(lines) if not x.startswith("|")), len(lines))
        if not mark or end < 2:
            missing.append("goals/G-MVP/goal.md: table of the joint amendments")
        else:
            if not lines[end - 1].endswith("\n"):
                lines[end - 1] += "\n"
            texts[goal] = head + mark + "".join([*lines[:end], MVP, *lines[end:]])
    return texts


def main():
    check = "--check" in sys.argv[1:]
    if not (SPEC / "requirements.md").is_file():
        sys.exit("run from the repository root")
    problems = []
    texts = edited(problems)
    files = sorted(p for p in TREE.rglob("*") if p.suffix in {".py", ".sysml"})
    for source in files:
        name = str(source.relative_to(TREE))
        target = ROOT / name
        if name not in REPLACED and target.exists() and target.read_bytes() != source.read_bytes():
            problems.append(f"{name} exists and differs")
    for problem in problems:
        print("PROBLEM:", problem)
    if problems:
        sys.exit(1)
    for path, new in texts.items():
        changed = new != path.read_text("utf-8")
        print("change" if changed else "same  ", path.relative_to(ROOT))
        if changed and not check:
            path.write_text(new, "utf-8")
    for source in files:
        target = ROOT / source.relative_to(TREE)
        print("would write" if check else "write ", target.relative_to(ROOT))
        if not check:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(source.read_bytes())


main()
