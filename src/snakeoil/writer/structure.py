# SPDX-License-Identifier: LGPL-3.0-or-later
"""The structure writer: a structure model as SysML v2 text (N-3, N-3.1).

Layout (REQ-SWR-011): four-space indent, LF line ends, one blank line between
definitions, the text ends with one LF. Unit types come first, then each part
preceded by its port definitions, all in source order.
"""

from snakeoil.diagnostics import Diagnostics
from snakeoil.model import (
    AttributeDef,
    Member,
    PartDef,
    PartUsage,
    PortDecl,
    SignaturePort,
    StructureModel,
    UnitType,
)

SCALAR_TYPES = {"int": "Integer", "float": "Real", "bool": "Boolean", "str": "String"}
INDENT = "    "


def upper_camel(name: str) -> str:
    """`thermostat_structure` gives `ThermostatStructure`."""
    return "".join(word[:1].upper() + word[1:] for word in name.split("_"))


def lower_camel(name: str) -> str:
    """`max_safe` gives `maxSafe`; a name without underscores is unchanged."""
    camel = upper_camel(name)
    return name if "_" not in name else camel[:1].lower() + camel[1:]


def sysml_type(name: str) -> str:
    """int, float, bool and str become Integer, Real, Boolean and String."""
    return SCALAR_TYPES.get(name, name)


def literal(value: float | str | bool) -> str:
    """A default value as a SysML literal."""
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, str):
        escaped = value.replace("\\", "\\\\").replace('"', '\\"')
        return f'"{escaped}"'
    return repr(value)


def unit_type(unit: UnitType) -> list[str]:
    return [f"{INDENT}attribute def {unit.name} :> {sysml_type(unit.base)};"]


def port_definition(part: PartDef, port: PortDecl | SignaturePort) -> list[str]:
    name = f"{part.name}{upper_camel(port.name)}Port"
    lines = [f"{INDENT}port def {name} {{"]
    if isinstance(port, PortDecl):
        feature = (
            f"{port.direction} {lower_camel(port.name)} : {sysml_type(port.type)};"
        )
        lines.append(f"{INDENT * 2}{feature}")
    else:
        for argument, argument_type in port.inputs:
            feature = f"in {lower_camel(argument)} : {sysml_type(argument_type)};"
            lines.append(f"{INDENT * 2}{feature}")
        if port.output is not None:
            lines.append(f"{INDENT * 2}out result : {sysml_type(port.output)};")
    lines.append(f"{INDENT}}}")
    return lines


def member_line(part: PartDef, member: Member) -> str:
    if isinstance(member, AttributeDef):
        text = f"attribute {lower_camel(member.name)} : {sysml_type(member.type)}"
        if member.default is not None:
            text += f" = {literal(member.default)}"
        return f"{INDENT * 2}{text};"
    if isinstance(member, PartUsage):
        return (
            f"{INDENT * 2}part {lower_camel(member.name)} : {sysml_type(member.type)};"
        )
    definition = f"{part.name}{upper_camel(member.name)}Port"
    return f"{INDENT * 2}port {lower_camel(member.name)} : {definition};"


def part_definition(part: PartDef) -> list[str]:
    lines = [f"{INDENT}part def {part.name} {{"]
    lines += [member_line(part, member) for member in part.members]
    lines.append(f"{INDENT}}}")
    return lines


def write_structure(model: StructureModel, diagnostics: Diagnostics) -> str:
    """Write the model as SysML v2 text; reserved member names give warnings."""
    blocks: list[list[str]] = [unit_type(unit) for unit in model.unit_types]
    for part in model.parts:
        for member in part.members:
            diagnostics.check_name(member.name, f"{model.module}.pyio", member.line, 1)
            if isinstance(member, PortDecl | SignaturePort):
                blocks.append(port_definition(part, member))
        blocks.append(part_definition(part))
    lines = [
        f"package {upper_camel(model.module)} {{",
        f"{INDENT}private import ScalarValues::*;",
    ]
    for block in blocks:
        lines += ["", *block]
    lines.append("}")
    return "\n".join(lines) + "\n"
