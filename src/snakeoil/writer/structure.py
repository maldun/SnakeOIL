# SPDX-License-Identifier: LGPL-3.0-or-later
"""The structure writer: a structure model as SysML v2 text (N-3, N-3.1).

Layout (REQ-SWR-011): four-space indent, LF line ends, one blank line between
definitions, the text ends with one LF. Unit types come first, then attribute and port definitions
(REQ-SWR-021), then each part preceded by its generated port definitions.
Names that the SysML text cannot hold unquoted are quoted (REQ-SWR-013);
names that become equal are an error (REQ-SWR-015).
"""

from snakeoil.diagnostics import Diagnostics, Problem
from snakeoil.model import (
    AttributeDef,
    Interface,
    Member,
    NestedPart,
    PartDef,
    PartUsage,
    PortDecl,
    PortDefinition,
    PortUsage,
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


def usage_name(name: str) -> str:
    """A nested part class name as a usage name: `ReflectingSource` gives `reflectingSource`."""
    result = lower_camel(name)
    return result[:1].lower() + result[1:]


def member_name(member: Member) -> str:
    return (
        usage_name(member.name)
        if isinstance(member, NestedPart)
        else lower_camel(member.name)
    )


def attribute_definition(name: str) -> list[str]:
    return [f"{INDENT}attribute def {quote(name)};"]


def declared_port_definition(definition: PortDefinition) -> list[str]:
    lines = [f"{INDENT}port def {quote(definition.name)} {{"]
    for feature in definition.features:
        text = f"{feature.direction} {quote(lower_camel(feature.name))} : {sysml_type(feature.type)};"
        lines.append(f"{INDENT * 2}{text}")
    lines.append(f"{INDENT}}}")
    return lines


def member_lines(part: PartDef, member: Member, depth: int = 2) -> list[str]:
    """The lines of one member; nested parts recurse one step deeper."""
    pad = INDENT * depth
    name = quote(lower_camel(member.name))
    if isinstance(member, NestedPart):
        name = quote(usage_name(member.name))
        inner = [
            line for m in member.members for line in member_lines(part, m, depth + 1)
        ]
        return [f"{pad}part {name} {{", *inner, f"{pad}}}"]
    if isinstance(member, Interface):
        (a_part, a_port), (b_part, b_port) = member.ends
        a_end = f"{quote(usage_name(a_part))}.{quote(lower_camel(a_port))}"
        b_end = f"{quote(usage_name(b_part))}.{quote(lower_camel(b_port))}"
        return [f"{pad}interface {name} connect {a_end} to {b_end};"]
    if isinstance(member, PortUsage):
        tilde = "~" if member.conjugated else ""
        return [f"{pad}port {name} : {tilde}{quote(member.type)};"]
    if isinstance(member, AttributeDef):
        text = f"attribute {name} : {sysml_type(member.type)}"
        if member.default is not None:
            text += f" = {literal(member.default)}"
        return [f"{pad}{text};"]
    if isinstance(member, PartUsage):
        return [f"{pad}part {name} : {sysml_type(member.type)};"]
    return [f"{pad}port {name} : {quote(port_definition_name(part, member))};"]


def part_definition(part: PartDef) -> list[str]:
    lines = [f"{INDENT}part def {quote(part.name)} {{"]
    for member in part.members:
        lines += member_lines(part, member)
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
            + [(a.name, a.name, a.line) for a in self.model.attribute_types]
            + [(d.name, d.name, d.line) for d in self.model.port_defs]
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
                    (member_name(m), f"{part.name}.{m.name}", m.line)
                    for m in part.members
                ],
                f"part '{part.name}'",
            )
            self.nested(part.members)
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

    def nested(self, members: list[Member]) -> None:
        """Check the members of every nested part, at any depth."""
        for member in members:
            if isinstance(member, NestedPart):
                self.within(
                    [
                        (member_name(m), f"{member.name}.{m.name}", m.line)
                        for m in member.members
                    ],
                    f"nested part '{member.name}'",
                )
                self.nested(member.members)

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
    blocks += [attribute_definition(a.name) for a in model.attribute_types]
    blocks += [declared_port_definition(d) for d in model.port_defs]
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
