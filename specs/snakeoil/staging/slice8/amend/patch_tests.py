"""Adds the documentation of REQ-SYN-035 to the hand-made models of the protected tests.

For every builder function listed below, each PartDef, AttributeType and PortDefinition call whose
first argument is a class with a docstring in the example gets `doc=[lines]`, and the StructureModel
call of the builder gets the lines of the module docstring. The lines are what the reader gives
(`ast.get_docstring`, split into lines). Run from the repository root; `ruff format` is applied
to every changed file afterwards.
"""

import ast
import subprocess
import sys
from pathlib import Path

KINDS = {"Part", "Attribute", "PortDef"}
WRITER = "tests/acceptance/writer/"
BUILDERS = {
    "tests/helpers/mocks/if_002_structure_model.py": [("example_model", "thermostat_structure")],
    "tests/helpers/mocks/thermostat_model.py": [("thermostat_structure", "thermostat")],
    WRITER + "test_write_structure_slice4.py": [("lamp_model", "lamp_structure")],
    WRITER + "test_write_structure_slice5.py": [("lamp_actions_model", "lamp_actions")],
    WRITER + "test_write_structure_slice6.py": [("snake_model", "snake")],
    WRITER + "test_write_structure_slice7.py": [
        ("corpus_parts", "corpus_parts"),
        ("corpus_generalization", "corpus_generalization"),
        ("corpus_subsetting", "corpus_subsetting"),
        ("corpus_redefinition", "corpus_redefinition"),
    ],
}


def example_docs(example: str) -> tuple[list[str], dict[str, list[str]]]:
    tree = ast.parse(Path("examples", example + ".pyoil").read_text())
    module = (ast.get_docstring(tree) or "").splitlines()
    classes: dict[str, list[str]] = {}
    part_like: set[str] = set()
    for node in tree.body:
        if isinstance(node, ast.ClassDef):
            bases = {b.id for b in node.bases if isinstance(b, ast.Name)}
            if bases & KINDS or bases & part_like:
                part_like.add(node.name)
                doc = ast.get_docstring(node)
                if doc and doc.strip():
                    classes[node.name] = doc.splitlines()
    return module, classes


def inserts_for(tree: ast.Module, function: str, module: list[str], classes: dict[str, list[str]]):
    found = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == function]
    if len(found) != 1:
        sys.exit(f"builder {function} not found exactly once")
    result = []
    for call in ast.walk(found[0]):
        if not (isinstance(call, ast.Call) and isinstance(call.func, ast.Name)):
            continue
        name = call.func.id
        doc: list[str] | None = None
        if name in {"PartDef", "AttributeType", "PortDefinition"} and call.args:
            first = call.args[0]
            if isinstance(first, ast.Constant) and first.value in classes:
                doc = classes[first.value]
        elif name == "StructureModel" and module:
            doc = module
        if doc is None or any(k.arg == "doc" for k in call.keywords):
            continue
        last = call.keywords[-1].value if call.keywords else call.args[-1]
        result.append((last.end_lineno, last.end_col_offset, f", doc={doc!r}"))
    return result


def patch(path: str, builders: list[tuple[str, str]]) -> None:
    raw = Path(path).read_bytes().decode()
    tree = ast.parse(raw)
    edits = []
    for function, example in builders:
        module, classes = example_docs(example)
        edits += inserts_for(tree, function, module, classes)
    lines = [line.encode() for line in raw.split("\n")]
    for line, col, text in sorted(edits, reverse=True):
        row = lines[line - 1]
        lines[line - 1] = row[:col] + text.encode() + row[col:]
    Path(path).write_text("\n".join(b.decode() for b in lines))
    try:
        subprocess.run([".venv/bin/ruff", "format", "-q", path], check=False)
    except FileNotFoundError:
        print("ruff not found; format the file by hand")
    print(path, len(edits), "docs added")


def patch_snake() -> None:
    """snake_game() and with_machine() are shared with other checks: add the docs in snake_model only."""
    path = WRITER + "test_write_structure_slice6.py"
    text = Path(path).read_text()
    old = '    return with_machine(machine, "snake")\n'
    if text.count(old) != 1:
        sys.exit("snake_model return line not found exactly once")
    module, classes = example_docs("snake")
    new = (
        '    model = with_machine(machine, "snake")\n'
        f"    model.doc = {module!r}\n"
        f"    model.parts[0].doc = {classes['SnakeGame']!r}\n"
        "    return model\n"
    )
    Path(path).write_text(text.replace(old, new))
    try:
        subprocess.run([".venv/bin/ruff", "format", "-q", path], check=False)
    except FileNotFoundError:
        print("ruff not found; format the file by hand")
    print(path, "2 docs added")


for target, builders in BUILDERS.items():
    if builders[0][0] == "snake_model":
        patch_snake()
    else:
        patch(target, builders)
