# SPDX-License-Identifier: LGPL-3.0-or-later
"""The structure writer: a structure model as SysML v2 text (N-3, N-3.1).

Layout (REQ-SWR-011): four-space indent, LF line ends, one blank line between
definitions, the text ends with one LF. Unit types come first, then each part
preceded by its port definitions, all in source order.
Names that the SysML text cannot hold unquoted are quoted (REQ-SWR-013);
names that become equal are an error (REQ-SWR-015).
"""

from snakeoil.diagnostics import Diagnostics, Problem
from snakeoil.model import (
    AttributeDef,
    Member,
    PartDef,
    PartUsage,
    PortDecl,
    RequirementModel,
    SignaturePort,
    StructureModel,
    UnitType,
)
from snakeoil.writer.names import literal, lower_camel, quote, upper_camel
from snakeoil.writer.requirements import requirement_blocks

SCALAR_TYPES = {"int": "Integer", "float": "Real", "bool": "Boolean", "str": "String"}
INDENT = "    "


def sysml_type(name: str) -> str:
    """int, float, bool and str become Integer, Real, Boolean and String."""
    return SCALAR_TYPES.get(name) or quote(name)


def port_definition_name(part: PartDef, port: PortDecl | SignaturePort) -> str:
    return f"{part.name}{upper_camel(port.name)}Port"


def unit_type(unit: UnitType) -> list[str]:
    return [f"{INDENT}attribute def {quote(unit.name)} :> {sysml_type(unit.base)};"]


def port_definition(part: PartDef, port: PortDecl | SignaturePort) -> list[str]:
    lines = [f"{INDENT}port def {quote(port_definition_name(part, port))} {{"]
    if isinstance(port, PortDecl):
        feature = f"{port.direction} {quote(lower_camel(port.name))} : {sysml_type(port.type)};"
        lines.append(f"{INDENT * 2}{feature}")
    else:
        for argument, argument_type in port.inputs:
            feature = (
                f"in {quote(lower_camel(argument))} : {sysml_type(argument_type)};"
            )
            lines.append(f"{INDENT * 2}{feature}")
        if port.output is not None:
            lines.append(f"{INDENT * 2}out result : {sysml_type(port.output)};")
    lines.append(f"{INDENT}}}")
    return lines


def member_line(part: PartDef, member: Member) -> str:
    name = quote(lower_camel(member.name))
    if isinstance(member, AttributeDef):
        text = f"attribute {name} : {sysml_type(member.type)}"
        if member.default is not None:
            text += f" = {literal(member.default)}"
        return f"{INDENT * 2}{text};"
    if isinstance(member, PartUsage):
        return f"{INDENT * 2}part {name} : {sysml_type(member.type)};"
    if isinstance(member, PortDecl | SignaturePort):
        return f"{INDENT * 2}port {name} : {quote(port_definition_name(part, member))};"
    raise NotImplementedError(f"slice 4: {type(member).__name__} is not written yet")


def part_definition(part: PartDef) -> list[str]:
    lines = [f"{INDENT}part def {quote(part.name)} {{"]
    lines += [member_line(part, member) for member in part.members]
    lines.append(f"{INDENT}}}")
    return lines


class _Collisions:
    """Finds names that become equal in the SysML text (REQ-SWR-015)."""

    def __init__(
        self, model: StructureModel, diagnostics: Diagnostics, file: str
    ) -> None:
        self.model = model
        self.file = file
        self.diagnostics = diagnostics
        self.reported: set[frozenset[str]] = set()

    def error(
        self, line: int, names: tuple[str, str], where: str, sysml_name: str
    ) -> None:
        key = frozenset(names)  # the same pair seen as members and as definitions
        if key in self.reported:
            return
        self.reported.add(key)
        message = f"'{names[0]}' and '{names[1]}' in {where} both become '{sysml_name}'"
        problem = Problem(self.file, line, 1, names[1], "error", message)
        self.diagnostics.report(problem)

    def find(self) -> None:
        """Check package definitions, members of each part and features of ports."""
        self.within(
            [(u.name, u.name, u.line) for u in self.model.unit_types]
            + [(p.name, p.name, p.line) for p in self.model.parts]
            + [
                (port_definition_name(p, m), f"{p.name}.{m.name}", m.line)
                for p in self.model.parts
                for m in p.members
                if isinstance(m, PortDecl | SignaturePort)
            ],
            "the package",
        )
        for part in self.model.parts:
            self.within(
                [
                    (lower_camel(m.name), f"{part.name}.{m.name}", m.line)
                    for m in part.members
                ],
                f"part '{part.name}'",
            )
            for member in part.members:
                if isinstance(member, SignaturePort):
                    features = [
                        (lower_camel(n), n, member.line) for n, _ in member.inputs
                    ]
                    if member.output is not None:
                        features.append(
                            ("result", f"{part.name}.{member.name}.result", member.line)
                        )
                    self.within(features, f"port '{member.name}' of '{part.name}'")

    def within(self, items: list[tuple[str, str, int]], where: str) -> None:
        first: dict[str, tuple[str, int]] = {}
        for sysml_name, source_name, line in items:
            if sysml_name in first:
                self.error(line, (first[sysml_name][0], source_name), where, sysml_name)
            else:
                first[sysml_name] = (source_name, line)


def write_structure(
    model: StructureModel,
    diagnostics: Diagnostics,
    requirements: RequirementModel | None = None,
    file: str | None = None,
) -> str:
    """Write the model as SysML v2 text (requirements are written after the parts).

    Reserved member names give warnings; names that collide give errors. `file` is the
    name problems are reported with; without it the module name plus `.pyio`.
    """
    file = file or f"{model.module}.pyio"
    _Collisions(model, diagnostics, file).find()
    blocks: list[list[str]] = [unit_type(unit) for unit in model.unit_types]
    for part in model.parts:
        for member in part.members:
            diagnostics.check_name(member.name, file, member.line, 1)
            if isinstance(member, PortDecl | SignaturePort):
                blocks.append(port_definition(part, member))
        blocks.append(part_definition(part))
    if requirements is not None:
        blocks += requirement_blocks(requirements, diagnostics, file)
    package = quote(upper_camel(model.module))
    lines = [f"package {package} {{", f"{INDENT}private import ScalarValues::*;"]
    for block in blocks:
        lines += ["", *block]
    lines.append("}")
    return "\n".join(lines) + "\n"
