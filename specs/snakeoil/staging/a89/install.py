"""Install A-89: the red tests and the document changes. Run by maldun.

python3 specs/snakeoil/staging/a89/install.py [--check]

Run from the repository root of the worktree. `--check` reads only. It can be run a
second time without harm.
"""

import pathlib
import re
import sys

ROOT = pathlib.Path.cwd()
SPEC = ROOT / "specs" / "snakeoil"
TREE = pathlib.Path(__file__).resolve().parent / "tree"
READER = SPEC / "nodes" / "N-2-reader" / "nodes" / "N-2.1-structure-reader" / "requirements.md"
HISTORY = "new by A-89, 2026-12-27"
CHANGED = "; text changed by A-89"
# the one installed test that this amendment replaces (IF-002 v13)
REPLACED = {"tests/acceptance/contract/test_if_002_v12.py"}
CHECKS = ["TC-CON-039", "TC-CON-040", "TC-DGN-051"]

NEW = (
    "REQ-DGN-051", "Relations that say nothing", "SnakeOILSystem", "HR-008", "TC-DGN-051",
    "If an asserted relation is constantly true, then the SnakeOILSystem shall report an error, and if it is constantly false, a warning, naming the relation.",
    "Such a relation is a mistake; a requirement gets the same warning today.",
)

# (file, id, old text of a line, new text of it)
REQUIRED = SPEC / "requirements.md"
EDITS = [
    (REQUIRED, "REQ-DGN-047",
     "- Text: If a formula compares a text with a number, or gives a value whose type does not fit the attribute it is declared for, then the SnakeOILSystem shall report an error naming both.",
     "- Text: If a formula compares or combines values of kinds that do not fit, or gives a value of a kind that does not fit its place, then the SnakeOILSystem shall report an error naming them."),
    (REQUIRED, "REQ-DGN-047",
     "- Rationale: OC-4. Only number, text and truth value are told apart.",
     "- Rationale: OC-4. The kinds are number, text and truth value. A relation and a condition need a truth value, arithmetic needs numbers, and a declared value needs the kind of its attribute."),
    (REQUIRED, "REQ-DGN-047", "- Verified by: TC-CON-034", "- Verified by: TC-CON-034, TC-CON-039"),
    (REQUIRED, "REQ-DGN-049",
     "- Rationale: Else the statement would be left out.",
     "- Rationale: Else the statement would be left out. A nested part class and a `@usage` class are such other places."),
    (READER, "REQ-SRD-080", "state machine, state) as its documentation", "state machine, state) and of each relation as its documentation"),
    (READER, "REQ-SRD-080", "- Verified by: TC-SRD-080, TC-SRD-099", "- Verified by: TC-SRD-080, TC-SRD-099, TC-CON-040"),
]

SCENARIOS = [
    ("TC-CON-039", "Kinds that do not fit", "REQ-DGN-047",
     "one model each with a number as relation, a text as relation, a text plus a number, a number as condition, branches of two kinds, and `always` in an `Expression`, each beside the model without the fault",
     "each is translated", "one error at the line of the relation or the attribute and no output; the model without the fault translates without a message", 1),
    ("TC-CON-040", "The docstring of a relation", "REQ-SRD-080, REQ-SWR-049",
     "a method under `@assert_constraint` with a docstring", "it is translated and the pilot checks the result",
     "the `doc` inside the constraint before the formula, no message; the pilot reports no error and no warning", 4),
    ("TC-DGN-051", "Relations that say nothing", "REQ-DGN-051",
     "a relation that is `True`, one that is `False`, and an `assert False` in the longer form", "each is translated",
     "the first: one error naming the relation and no output; the others: exit code 0 and one warning naming it", 1),
]

PLAN = """
## Tasks of A-89 (G-CONNECT.VALUE)

| Task | What | Green when | Depends on |
|---|---|---|---|
| T-82 | kinds of formulas, relations that are constantly true or false | TC-CON-039, TC-DGN-051 | A-89 |
| T-83 | the docstring of a relation (IF-002 v13) | TC-CON-040, IF-002 v13, all stages | T-82 |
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
    docs = {path: Doc(path, missing) for path in (REQUIRED, READER)}
    for path, rid, old, new in EDITS:
        doc = docs[path]
        start = doc.text.find(f"### {rid} ")
        end = doc.text.find("\n### ", start + 1)
        entry = doc.text[start:end]
        if start < 0 or (old not in entry and new not in entry):
            missing.append(f"{rid}: {old[:40]}")
            continue
        if new not in entry:
            entry = entry.replace(old, new, 1)
        if CHANGED not in entry:
            entry = re.sub(r"^(- History: [^\n]*)", rf"\1{CHANGED}", entry, flags=re.M)
        doc.text = doc.text[:start] + entry + doc.text[end:]
    doc = docs[REQUIRED]
    rid, title, subject, parent, tc, text, why = NEW
    doc.group("Relation faults", "The faults of formulas that stop the run", [rid])
    entry = block(rid, title, "top", subject, "Relation faults", parent, tc, text, why)
    doc.insert(f"### {rid} ", r"^### ASM-001 ", entry, before=True)
    yield from docs.values()


def test_spec(missing):
    doc = Doc(SPEC / "test-spec.md", missing)
    rows = "".join(
        f"| {tc} | {verifies} | end-to-end | {stage} | {given}; {when} | {then} | exact (stage {stage}) |\n"
        for tc, _, verifies, given, when, then, stage in SCENARIOS
    )
    doc.insert("| TC-CON-039 |", r"^\| TC-CON-038 \|.*\n", rows)
    scenarios = "".join(
        f"\n### {tc} – {title}\n- Verifies: {verifies}\n- Given: {given}\n- When: {when}\n- Then: {then}\n"
        for tc, title, verifies, given, when, then, _ in SCENARIOS
    )
    doc.insert("### TC-CON-039 ", r"^### TC-CON-038 [^\n]*\n(?:- [^\n]*\n)+", scenarios)
    yield doc


def other(missing):
    doc = Doc(SPEC / ("test-" + "requirements.md"), missing)
    for tr in ("TR-CON-012", "TR-CON-013", "TR-CON-010"):
        found = re.search(rf"^### {tr} [^\n]*\n- Applies to: ([^\n]*)", doc.text, re.M)
        if not found:
            missing.append(f"{tr}: Applies to")
        elif CHECKS[0] not in found[1]:
            doc.text = doc.text[: found.end()] + ", " + ", ".join(CHECKS) + doc.text[found.end() :]
    yield doc
    doc = Doc(SPEC / "binding-map.md", missing)
    row = "| REQ-DGN-051 |  | SnakeOILSystem | HR-008 | set by A-89 | scenario is the witness | TC-DGN-051 | fixed |  |  |\n"
    doc.insert("| REQ-DGN-051 |", r"^\| REQ-DGN-050 \|.*\n", row)
    yield doc
    doc = Doc(SPEC / "architecture.sysml", missing)
    link = (
        "    requirement reqDgn051 : Spec_snakeoil::requirements::ReqDgn051;\n"
        "    satisfy reqDgn051 by system.reader.structureReader;\n"
    )
    doc.insert("reqDgn051 ", r"^    satisfy reqDgn050 by [^\n]*\n", link)
    yield doc
    doc = Doc(SPEC / "plan.md", missing)
    if "## Tasks of A-89" not in doc.text:
        doc.text = doc.text.rstrip("\n") + "\n" + PLAN
    yield doc


def main():
    check = "--check" in sys.argv[1:]
    if not (SPEC / "requirements.md").is_file():
        sys.exit("run from the repository root")
    missing, clashes = [], []
    docs = [d for step in (requirements, test_spec, other) for d in step(missing)]
    tests = sorted(TREE.rglob("*.py"))
    for source in tests:
        name = str(source.relative_to(TREE))
        target = ROOT / name
        differs = target.exists() and target.read_bytes() != source.read_bytes()
        if differs and name not in REPLACED:
            clashes.append(f"{name} exists and differs")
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
        print("write " if not check else "would write", target.relative_to(ROOT))
        if not check:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(source.read_bytes())


main()
