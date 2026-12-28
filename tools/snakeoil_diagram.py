# SPDX-License-Identifier: MPL-2.0
"""Draw a part of a model, and check a connection that a person draws (REQ-EMC-017 to 022).

    python3 tools/snakeoil_diagram.py draw FILE [--line N]          the source on standard input
    python3 tools/snakeoil_diagram.py check FILE A.p B.q [--line N]

`draw` gives the part at line N, else the first part with inner parts, as JSON: its inner parts
as boxes, their ports with the side they stand on, and its connections as lines with right angles,
placed by ELK (`tools/emacs/snakeoil-layout.js`, run with Node). `check` says whether the ports
A.p and B.q of two inner parts may be connected; if so it gives the line to add and the line of
the source after which it belongs. Both read the source as SnakeOIL does and change nothing.
"""

from __future__ import annotations

import ast
import json
import shutil
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import cast

from snakeoil.diagnostics import Diagnostics
from snakeoil.model import (
    Interface,
    NestedPart,
    PartDef,
    PartUsage,
    PortDecl,
    PortUsage,
    StructureModel,
)
from snakeoil.reader import read_source

LAYOUT = Path(__file__).resolve().parent / "emacs" / "snakeoil-layout.js"
CHARACTER = 7  # the width of a letter in the picture
ROW = 18  # the height of a row of ports
PORT = 8  # the size of the square of a port
TITLE = 26  # the height of the name of a box, above its ports
SENDING = ("out", "def")  # what goes out stands on the right
OPTIONS = {
    "elk.algorithm": "layered",
    "elk.direction": "RIGHT",
    "elk.edgeRouting": "ORTHOGONAL",
    "elk.layered.considerModelOrder.strategy": "NODES_AND_EDGES",
    "elk.spacing.nodeNode": "40",
    "elk.layered.spacing.nodeNodeBetweenLayers": "70",
    "elk.padding": "[top=20,left=20,bottom=20,right=20]",
}

Json = dict[str, object]


class DrawError(Exception):
    """The picture cannot be made; the message says why."""


@dataclass(frozen=True)
class End:
    """A port of an inner part: `in` or `out` for `Port[...]`, `def` or `conjugate` for a port definition."""

    part: str
    name: str
    kind: str
    type: str
    line: int

    @property
    def id(self) -> str:
        return f"{self.part}.{self.name}"

    @property
    def side(self) -> str:
        return "EAST" if self.kind in SENDING else "WEST"

    @property
    def label(self) -> str:
        return f"Conjugate[{self.type}]" if self.kind == "conjugate" else self.type


@dataclass
class Inner:
    """An inner part: a nested class, or a usage of a part of the model."""

    name: str
    label: str
    line: int
    ports: list[End] = field(default_factory=list)


# Reading


def read(text: str, file: str) -> tuple[StructureModel, list[str]]:
    """The model, and its problems as `line N: message`."""
    diagnostics = Diagnostics()
    model = read_source(text, file, diagnostics)
    for problem in diagnostics.problems:
        if problem.name == "syntax":
            raise DrawError(f"syntax error in line {problem.line}: {problem.message}")
    return model, [f"line {p.line}: {p.message}" for p in diagnostics.problems]


def ports_of(part: str, members: list[object]) -> list[End]:
    found = []
    for member in members:
        if isinstance(member, PortDecl):
            found.append(
                End(part, member.name, member.direction, member.type, member.line)
            )
        elif isinstance(member, PortUsage):
            kind = "conjugate" if member.conjugated else "def"
            found.append(End(part, member.name, kind, member.type, member.line))
    return found


def inner_parts(part: PartDef, model: StructureModel) -> list[Inner]:
    definitions = {p.name: p for p in model.parts}
    found = []
    for member in part.members:
        if isinstance(member, NestedPart):
            found.append(
                Inner(
                    member.name,
                    member.name,
                    member.line,
                    ports_of(member.name, list(member.members)),
                )
            )
        elif isinstance(member, PartUsage):
            typed = definitions.get(member.type)
            members: list[object] = list(typed.members) if typed else []
            found.append(
                Inner(
                    member.name,
                    f"{member.name}: {member.type}",
                    member.line,
                    ports_of(member.name, members),
                )
            )
    return found


def spans(text: str) -> dict[str, tuple[int, int]]:
    """The first and last line of each class at the top of the source."""
    tree = ast.parse(text)
    return {
        n.name: (n.lineno, n.end_lineno or n.lineno)
        for n in tree.body
        if isinstance(n, ast.ClassDef)
    }


def choose(model: StructureModel, text: str, line: int | None) -> PartDef:
    """The part at LINE, else the first part with inner parts."""
    candidates = [p for p in model.parts if inner_parts(p, model)]
    if not candidates:
        raise DrawError("there is no part with inner parts to draw")
    where = spans(text)
    for part in candidates:
        first, last = where.get(part.name, (0, 0))
        if line is not None and first <= line <= last:
            return part
    return candidates[0]


# Drawing


def box_size(inner: Inner) -> tuple[int, int]:
    west = [e.name for e in inner.ports if e.side == "WEST"]
    east = [e.name for e in inner.ports if e.side == "EAST"]
    longest = max(map(len, west), default=0) + max(map(len, east), default=0)
    width = max(len(inner.label) * CHARACTER + 24, longest * CHARACTER + 40, 80)
    return width, TITLE + max(len(west), len(east), 1) * ROW + 6


def port_places(inner: Inner, width: int) -> list[Json]:
    """The ports of INNER in rows below the name of its box, inputs left, outputs right."""
    found: list[Json] = []
    for side, x in (("WEST", -PORT), ("EAST", width)):
        ends = [e for e in inner.ports if e.side == side]
        found += [
            {
                "id": end.id,
                "width": PORT,
                "height": PORT,
                "x": x,
                "y": TITLE + row * ROW + (ROW - PORT) // 2,
                "layoutOptions": {"elk.port.side": side},
            }
            for row, end in enumerate(ends)
        ]
    return found


def sender_first(first: End, second: End) -> tuple[End, End]:
    return (
        (first, second)
        if first.side == "EAST" or second.side != "EAST"
        else (second, first)
    )


def elk_graph(inners: list[Inner], interfaces: list[Interface]) -> Json:
    ports = {e.id: e for inner in inners for e in inner.ports}
    children = []
    for inner in inners:
        width, height = box_size(inner)
        children.append(
            {
                "id": inner.name,
                "width": width,
                "height": height,
                "layoutOptions": {"elk.portConstraints": "FIXED_POS"},
                "ports": port_places(inner, width),
            }
        )
    edges = []
    for interface in interfaces:
        ends = [ports.get(".".join(end)) for end in interface.ends]
        if ends[0] and ends[1]:
            source, target = sender_first(ends[0], ends[1])
            edges.append(
                {"id": interface.name, "sources": [source.id], "targets": [target.id]}
            )
    return {
        "id": "root",
        "layoutOptions": OPTIONS,
        "children": children,
        "edges": edges,
    }


def layout(graph: Json) -> Json:
    node = shutil.which("node")
    if node is None:
        raise DrawError(
            "Node is needed to lay out the picture (ELK runs in it); it is not on the path"
        )
    done = subprocess.run(  # noqa: S603  # Node with the layout script of this repository
        [node, str(LAYOUT)],
        input=json.dumps(graph),
        capture_output=True,
        text=True,
        timeout=60,
        check=False,
    )
    if done.returncode:
        raise DrawError(f"the layout failed: {done.stderr.strip()}")
    return cast("Json", json.loads(done.stdout))


def numbers(value: object, *keys: str) -> list[float]:
    found = cast("dict[str, float]", value)
    return [float(found.get(key, 0)) for key in keys]


def placed(laid: Json, inners: list[Inner], interfaces: list[Interface]) -> Json:
    """Boxes, ports and lines with the positions that ELK gave them, all from the top left corner."""
    by_name = {i.name: i for i in inners}
    ends = {e.id: e for i in inners for e in i.ports}
    boxes: list[Json] = []
    ports: list[Json] = []
    for child in cast("list[Json]", laid["children"]):
        x, y, width, height = numbers(child, "x", "y", "width", "height")
        inner = by_name[str(child["id"])]
        boxes.append(
            {
                "name": inner.name,
                "label": inner.label,
                "line": inner.line,
                "x": x,
                "y": y,
                "width": width,
                "height": height,
            }
        )
        for port in cast("list[Json]", child.get("ports", [])):
            end = ends[str(port["id"])]
            px, py, pw, ph = numbers(port, "x", "y", "width", "height")
            ports.append(
                {
                    "id": end.id,
                    "part": end.part,
                    "name": end.name,
                    "side": end.side,
                    "type": end.label,
                    "line": end.line,
                    "x": x + px,
                    "y": y + py,
                    "width": pw,
                    "height": ph,
                }
            )
    return {"boxes": boxes, "ports": ports, "lines": lines_of(laid, interfaces)}


def lines_of(laid: Json, interfaces: list[Interface]) -> list[Json]:
    written = {i.name: i for i in interfaces}
    found: list[Json] = []
    for edge in cast("list[Json]", laid.get("edges", [])):
        section = cast("list[Json]", edge.get("sections", [{}]))[0]
        points = [
            section.get("startPoint", {}),
            *cast("list[Json]", section.get("bendPoints", [])),
            section.get("endPoint", {}),
        ]
        interface = written[str(edge["id"])]
        found.append(
            {
                "name": interface.name,
                "line": interface.line,
                "ends": [
                    *cast("list[str]", edge["sources"]),
                    *cast("list[str]", edge["targets"]),
                ],
                "points": [numbers(p, "x", "y") for p in points],
            }
        )
    return found


def draw(text: str, file: str, line: int | None = None) -> Json:
    model, problems = read(text, file)
    part = choose(model, text, line)
    inners = inner_parts(part, model)
    interfaces = [m for m in part.members if isinstance(m, Interface)]
    laid = layout(elk_graph(inners, interfaces))
    width, height = numbers(laid, "width", "height")
    return {
        "part": part.name,
        "line": part.line,
        "width": width,
        "height": height,
        "problems": problems,
    } | placed(laid, inners, interfaces)


# Checking a connection


def plain_misfit(first: End, second: End) -> str:
    """Why two ports `Port[In, T]` or `Port[Out, T]` do not fit, or nothing."""
    if first.kind == second.kind:
        return "two inputs" if first.kind == "in" else "two outputs"
    sender, receiver = sender_first(first, second)
    return (
        ""
        if sender.type == receiver.type
        else f"{sender.type} does not fit {receiver.type}"
    )


def defined_misfit(first: End, second: End) -> str:
    """Why two ports of port definitions do not fit, or nothing."""
    if first.type != second.type:
        return f"{first.label} does not fit {second.label}"
    if first.kind == second.kind:
        return f"both are {first.label}; one end must be Conjugate[{first.type}]"
    return ""


def misfit(first: End, second: End) -> str:
    """Why the two ports cannot be connected, or nothing."""
    if first.part == second.part:
        return f"both ends are on {first.part}"
    kinds = {first.kind, second.kind}
    if kinds <= {"in", "out"}:
        return plain_misfit(first, second)
    if kinds <= {"def", "conjugate"}:
        return defined_misfit(first, second)
    return f"{first.label} does not fit {second.label}"


def free_name(wanted: str, text: str) -> str:
    taken = {n.id for n in ast.walk(ast.parse(text)) if isinstance(n, ast.Name)}
    name, number = wanted, 2
    while name in taken:
        name, number = f"{wanted}_{number}", number + 1
    return name


def insertion(text: str, part: PartDef) -> tuple[int, str]:
    """The line after which a new connection belongs, and its indentation."""
    tree = ast.parse(text)
    node = next(
        n for n in tree.body if isinstance(n, ast.ClassDef) and n.name == part.name
    )
    lines = {m.line for m in part.members if isinstance(m, Interface)}
    last = [s.end_lineno or s.lineno for s in node.body if s.lineno in lines]
    return (last[-1] if last else node.end_lineno or node.lineno), " " * (
        node.col_offset + 4
    )


def refused(reason: str) -> Json:
    return {"ok": False, "reason": reason, "text": "", "after": 0, "name": ""}


def find(inners: list[Inner], wanted: str) -> End | None:
    return next((e for i in inners for e in i.ports if e.id == wanted), None)


def proposal(text: str, file: str, part: PartDef, sender: End, receiver: End) -> Json:
    name = free_name(f"{sender.name}_to_{receiver.name}", text)
    after, indent = insertion(text, part)
    added = f"{indent}{name} = connect({sender.id}, {receiver.id})"
    lines = text.splitlines()
    _, before = read(text, file)
    _, now = read("\n".join([*lines[:after], added, *lines[after:]]) + "\n", file)
    new = [
        p
        for p in now
        if p.split(": ", 1)[1] not in {b.split(": ", 1)[1] for b in before}
    ]
    if new:
        return refused(f"SnakeOIL does not accept it: {new[0]}")
    return {"ok": True, "reason": "", "text": added, "after": after, "name": name}


def check(
    text: str, file: str, first: str, second: str, line: int | None = None
) -> Json:
    try:
        model, _ = read(text, file)
        part = choose(model, text, line)
    except DrawError as error:
        return refused(str(error))
    inners = inner_parts(part, model)
    ends = [find(inners, wanted) for wanted in (first, second)]
    for wanted, end in zip((first, second), ends, strict=True):
        if end is None:
            return refused(f"{wanted} is no port of an inner part of {part.name}")
    one, other = cast("list[End]", ends)
    reason = misfit(one, other)
    for interface in (m for m in part.members if isinstance(m, Interface)):
        if {".".join(end) for end in interface.ends} == {one.id, other.id}:
            reason = f"they are already connected by {interface.name}"
    return (
        refused(reason)
        if reason
        else proposal(text, file, part, *sender_first(one, other))
    )


def main(arguments: list[str]) -> int:
    line = None
    if len(arguments) > 1 and arguments[-2] == "--line":
        line, arguments = int(arguments[-1]), arguments[:-2]
    match arguments:
        case ["draw", file]:
            try:
                print(json.dumps(draw(sys.stdin.read(), file, line)))
            except DrawError as error:
                print(error, file=sys.stderr)
                return 1
        case ["check", file, first, second]:
            print(json.dumps(check(sys.stdin.read(), file, first, second, line)))
        case _:
            print(__doc__, file=sys.stderr)
            return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
