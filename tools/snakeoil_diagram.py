# SPDX-License-Identifier: MPL-2.0
"""Draw a part of a model, and check a connection that a person draws (REQ-EMC-017 to 022).

    python3 tools/snakeoil_diagram.py draw FILE [--line N] [--from A --to B] [--only X,Y]
    python3 tools/snakeoil_diagram.py check FILE A.p B.q [--line N]
    python3 tools/snakeoil_diagram.py remove FILE NAME [--line N]
    (the source on standard input)

`draw` gives the innermost part at line N that has inner parts, else the first part with inner
parts, as JSON: its inner parts as boxes, their ports with the side they stand on, and its
connections as lines with right angles and arrowheads, placed by ELK
(`tools/emacs/snakeoil-layout.js`, run with Node). With `--from A --to B` it draws only the inner
parts whose lines lie in that region, inside the innermost part that holds it; `--only` names
them again for a redraw. `check` says whether the ports A.p and B.q of two inner parts may be
connected; if so it gives the line to add and the line of the source after which it belongs.
`remove` gives the first and last line of the connection NAME. All read the source as SnakeOIL
does and change nothing (REQ-EMC-017 to 028).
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
    PortDefinition,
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
Holder = PartDef | NestedPart  # a part that may hold inner parts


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
    opens: int | None = None  # the line of its part, if that has inner parts of its own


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


def holders(members: list[object]) -> list[Holder]:
    """The parts among MEMBERS and all parts nested in them."""
    found: list[Holder] = []
    for member in members:
        if isinstance(member, PartDef | NestedPart):
            found += [member, *holders(list(member.members))]
    return found


def has_inner(holder: Holder) -> bool:
    return any(isinstance(m, NestedPart | PartUsage) for m in holder.members)


def opened(member: object, definitions: dict[str, PartDef]) -> int | None:
    """The line of the part that a box of MEMBER opens, if that part has inner parts."""
    target = definitions.get(member.type) if isinstance(member, PartUsage) else member
    return target.line if isinstance(target, Holder) and has_inner(target) else None


def inner_parts(part: Holder, model: StructureModel) -> list[Inner]:
    definitions = {p.name: p for p in model.parts}
    found = []
    for member in part.members:
        if isinstance(member, NestedPart):
            ports = ports_of(member.name, list(member.members))
            found.append(Inner(member.name, member.name, member.line, ports))
        elif isinstance(member, PartUsage):
            typed = definitions.get(member.type)
            members: list[object] = list(typed.members) if typed else []
            label = f"{member.name}: {member.type}"
            found.append(
                Inner(member.name, label, member.line, ports_of(member.name, members))
            )
        else:
            continue
        found[-1].opens = opened(member, definitions)
    return found


def spans(text: str) -> dict[int, int]:
    """The last line of each class of the source, by its first line."""
    return {
        n.lineno: n.end_lineno or n.lineno
        for n in ast.walk(ast.parse(text))
        if isinstance(n, ast.ClassDef)
    }


def candidates(model: StructureModel) -> list[Holder]:
    found = [h for h in holders(list(model.parts)) if has_inner(h)]
    if not found:
        raise DrawError("there is no part with inner parts to draw")
    return found


def innermost(found: list[Holder], text: str, first: int, last: int) -> Holder | None:
    """The innermost of FOUND whose class begins at or before FIRST and ends at or after LAST."""
    where = spans(text)
    holding = [h for h in found if h.line <= first and where.get(h.line, 0) >= last]
    return max(holding, key=lambda h: h.line, default=None)


def choose(model: StructureModel, text: str, line: int | None) -> Holder:
    """The innermost part at LINE that has inner parts, else the first part with inner parts."""
    found = candidates(model)
    chosen = innermost(found, text, line, line) if line is not None else None
    return chosen or found[0]


def parent(model: StructureModel, text: str, part: Holder) -> int | None:
    """The line of the part with inner parts around PART, if there is one."""
    around = [h for h in candidates(model) if h is not part]
    found = innermost(around, text, part.line, part.line)
    return found.line if found else None


def marked(
    model: StructureModel, text: str, region: tuple[int, int]
) -> tuple[Holder, list[str]]:
    """The innermost part around REGION (not beginning in it) and its inner parts in it."""
    first, last = region
    part = innermost(candidates(model), text, first - 1, last)
    if part is None:
        raise DrawError("the region lies in no part with inner parts")
    names = [i.name for i in inner_parts(part, model) if first <= i.line <= last]
    if not names:
        raise DrawError(f"no inner part of {part.name} is in the region")
    return part, names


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


def heads(
    sender: End, receiver: End, definitions: dict[str, PortDefinition]
) -> list[str]:
    """Where a connection from SENDER to RECEIVER gets arrowheads: `start`, `end` or both."""
    if sender.kind in ("in", "out"):
        return ["end"]
    definition = definitions.get(sender.type)
    directions = {f.direction for f in definition.features} if definition else set()
    from_definition = "out" in directions or not directions
    toward_definition = "in" in directions
    if sender.kind == "conjugate":
        from_definition, toward_definition = toward_definition, from_definition
    return ["start"] * toward_definition + ["end"] * from_definition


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


def placed(
    laid: Json,
    inners: list[Inner],
    interfaces: list[Interface],
    arrows: dict[str, list[str]],
) -> Json:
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
                "opens": inner.opens,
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
    return {"boxes": boxes, "ports": ports, "lines": lines_of(laid, interfaces, arrows)}


def lines_of(
    laid: Json, interfaces: list[Interface], arrows: dict[str, list[str]]
) -> list[Json]:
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
                "heads": arrows.get(interface.name, ["end"]),
            }
        )
    return found


def arrowheads(
    inners: list[Inner], interfaces: list[Interface], model: StructureModel
) -> dict[str, list[str]]:
    """The arrowheads of each connection between two of INNERS, by its name."""
    definitions = {d.name: d for d in model.port_defs}
    found = {}
    for interface in interfaces:
        ends = [find(inners, ".".join(end)) for end in interface.ends]
        if ends[0] and ends[1]:
            found[interface.name] = heads(*sender_first(ends[0], ends[1]), definitions)
    return found


def draw(
    text: str,
    file: str,
    line: int | None = None,
    region: tuple[int, int] | None = None,
    only: list[str] | None = None,
) -> Json:
    model, problems = read(text, file)
    part, only = (
        marked(model, text, region) if region else (choose(model, text, line), only)
    )
    inners = [i for i in inner_parts(part, model) if only is None or i.name in only]
    interfaces = [m for m in part.members if isinstance(m, Interface)]
    arrows = arrowheads(inners, interfaces, model)
    interfaces = [i for i in interfaces if i.name in arrows]
    laid = layout(elk_graph(inners, interfaces))
    width, height = numbers(laid, "width", "height")
    return {
        "part": part.name,
        "line": part.line,
        "parent": parent(model, text, part),
        "only": only,
        "width": width,
        "height": height,
        "problems": problems,
    } | placed(laid, inners, interfaces, arrows)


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


def class_of(text: str, part: Holder) -> ast.ClassDef:
    return next(
        n
        for n in ast.walk(ast.parse(text))
        if isinstance(n, ast.ClassDef) and n.lineno == part.line
    )


def insertion(text: str, part: Holder, ends: tuple[End, End]) -> tuple[int, str]:
    """The line after which a new connection belongs, and its indentation.

    Below the last connection, and below the statements that declare both ends:
    SnakeOIL refuses an end that is declared after the connection (REQ-SRD-020).
    """
    node = class_of(text, part)
    lines = {m.line for m in part.members if isinstance(m, Interface)}
    wanted = {end.line for end in ends}
    last = [
        s.end_lineno or s.lineno
        for s in node.body
        if s.lineno in lines
        or any(s.lineno <= line <= (s.end_lineno or s.lineno) for line in wanted)
    ]
    return (max(last) if lines else node.end_lineno or node.lineno), " " * (
        node.col_offset + 4
    )


def refused(reason: str) -> Json:
    return {"ok": False, "reason": reason, "text": "", "after": 0, "name": ""}


def find(inners: list[Inner], wanted: str) -> End | None:
    return next((e for i in inners for e in i.ports if e.id == wanted), None)


def proposal(text: str, file: str, part: Holder, sender: End, receiver: End) -> Json:
    name = free_name(f"{sender.name}_to_{receiver.name}", text)
    after, indent = insertion(text, part, (sender, receiver))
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


def remove(text: str, file: str, name: str, line: int | None = None) -> Json:
    """The first and last line of the connection NAME of the part at LINE, and its text."""
    try:
        model, _ = read(text, file)
        part = choose(model, text, line)
    except DrawError as error:
        return refused(str(error))
    lines = {
        m.line for m in part.members if isinstance(m, Interface) and m.name == name
    }
    statement = next((s for s in class_of(text, part).body if s.lineno in lines), None)
    if statement is None:
        return refused(f"there is no connection named {name} in {part.name}")
    return {
        "ok": True,
        "reason": "",
        "text": ast.unparse(statement),
        "first": statement.lineno,
        "last": statement.end_lineno or statement.lineno,
    }


OPTIONS_WITH_VALUES = ("--line", "--from", "--to", "--only")


def options(arguments: list[str]) -> tuple[list[str], dict[str, str]]:
    """The arguments without the options, and the options with their values."""
    rest: list[str] = []
    found: dict[str, str] = {}
    words = iter(arguments)
    for word in words:
        if word in OPTIONS_WITH_VALUES:
            found[word] = next(words, "")
        else:
            rest.append(word)
    return rest, found


def drawn(file: str, given: dict[str, str]) -> int:
    line = int(given["--line"]) if "--line" in given else None
    region = (int(given["--from"]), int(given["--to"])) if "--from" in given else None
    only = given["--only"].split(",") if "--only" in given else None
    try:
        print(
            json.dumps(
                draw(sys.stdin.read(), file, line=line, region=region, only=only)
            )
        )
    except DrawError as error:
        print(error, file=sys.stderr)
        return 1
    return 0


def main(arguments: list[str]) -> int:
    arguments, given = options(arguments)
    line = int(given["--line"]) if "--line" in given else None
    match arguments:
        case ["draw", file]:
            return drawn(file, given)
        case ["check", file, first, second]:
            print(json.dumps(check(sys.stdin.read(), file, first, second, line)))
        case ["remove", file, name]:
            print(json.dumps(remove(sys.stdin.read(), file, name, line)))
        case _:
            print(__doc__, file=sys.stderr)
            return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
