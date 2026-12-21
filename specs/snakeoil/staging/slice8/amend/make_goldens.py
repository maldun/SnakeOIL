"""Builds the golden texts of earlier slices with the documentation of REQ-SYN-035.

Reads each shipped example, takes the docstring of the module and of every module-level class
that derives from Part, Attribute or PortDef (cleaned like inspect.cleandoc), and inserts one
doc block into the old golden text: after the package line, and after the opening line of the
matching definition. Run from the repository root; writes into the folder given as argument.
"""

import ast
import inspect
import re
import sys
from pathlib import Path

PAIRS = {
    "thermostat_structure": "thermostat_structure.pyoil",
    "thermostat": "thermostat.pyoil",
    "lamp_structure": "lamp_structure.pyoil",
    "lamp_actions": "lamp_actions.pyoil",
    "snake": "snake.pyoil",
    "corpus_parts": "corpus_parts.pyoil",
    "corpus_generalization": "corpus_generalization.pyoil",
    "corpus_subsetting": "corpus_subsetting.pyoil",
    "corpus_redefinition": "corpus_redefinition.pyoil",
}
KINDS = {"Part", "Attribute", "PortDef"}


def block(text: str, indent: str) -> list[str]:
    lines = [line.rstrip() for line in text.strip().splitlines()]
    if len(lines) == 1:
        return [f"{indent}doc /* {lines[0]} */"]
    body = [f"{indent} * {line}".rstrip() for line in lines]
    return [f"{indent}doc /*", *body, f"{indent} */"]


def docs_of(source: str) -> tuple[str | None, dict[str, str]]:
    tree = ast.parse(source)
    module = ast.get_docstring(tree)
    classes: dict[str, str] = {}
    part_like = set()
    for node in tree.body:
        if isinstance(node, ast.ClassDef):
            bases = {b.id for b in node.bases if isinstance(b, ast.Name)}
            if bases & KINDS or bases & part_like:
                part_like.add(node.name)
                doc = ast.get_docstring(node)
                if doc and doc.strip():
                    classes[node.name] = doc
    return module, classes


def amend(golden: str, module: str | None, classes: dict[str, str]) -> str:
    out: list[str] = []
    opener = re.compile(r"^    (?:private |public )?(?:abstract )?(?:part|attribute|port) def (\w+)\b.*\{$")
    short = re.compile(r"^    (?:private |public )?attribute def (\w+);$")
    for line in golden.split("\n"):
        m = short.match(line)
        if m and m.group(1) in classes:  # `attribute def X;` becomes a block with the doc
            out.append(line[:-1] + " {")
            out += block(classes[m.group(1)], "        ")
            out.append("    }")
            continue
        out.append(line)
        if line.startswith("package ") and line.endswith("{") and module:
            out += block(module, "    ")
        m = opener.match(line)
        if m and m.group(1) in classes:
            out += block(classes[m.group(1)], "        ")
    return "\n".join(out)


def main(dest: str) -> None:
    target = Path(dest)
    target.mkdir(parents=True, exist_ok=True)
    for name, example in PAIRS.items():
        module, classes = docs_of(Path("examples", example).read_text())
        old = Path("tests/helpers/golden", f"{name}.sysml").read_text()
        (target / f"{name}.sysml").write_text(amend(old, module, classes))
        print(name, "module doc" if module else "-", len(classes), "class docs")


main(sys.argv[1])
