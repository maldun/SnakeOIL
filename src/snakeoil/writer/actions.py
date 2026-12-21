# SPDX-License-Identifier: MPL-2.0
"""The action part of the structure writer (N-3.1, REQ-SWR-022 to REQ-SWR-028).

Action definitions with nested actions, parameters and succession flows; action usages;
performs in parts and in interfaces.
"""

from snakeoil.model import (
    ActionDef,
    ActionFlow,
    ActionMember,
    ActionParam,
    ActionUsage,
    NestedAction,
    Perform,
    StateMachineDef,
)
from snakeoil.support.names import derived, quote
from snakeoil.support.writer_constants import INDENT
from snakeoil.writer.packages import doc_block


def _type(name: str) -> str:
    scalars = {"int": "Integer", "float": "Real", "bool": "Boolean", "str": "String"}
    return scalars.get(name) or quote(name)


def _parameter(parameter: ActionParam, pad: str) -> str:
    text = f"{parameter.direction} {quote(parameter.name)}"
    if parameter.type is not None:
        text += f" : {_type(parameter.type)}"
    return f"{pad}{text};"


def _end(end: tuple[str, str]) -> str:
    return f"{quote(end[0])}.{quote(end[1])}"


def _flow(flow: ActionFlow, pad: str) -> str:
    name = quote(flow.name)
    return f"{pad}succession flow {name} from {_end(flow.ends[0])} to {_end(flow.ends[1])};"


def _member(member: ActionMember, depth: int) -> list[str]:
    pad = INDENT * depth
    if isinstance(member, ActionParam):
        return [_parameter(member, pad)]
    if isinstance(member, ActionFlow):
        return [_flow(member, pad)]
    return _nested(member, depth)


def _nested(action: NestedAction, depth: int) -> list[str]:
    pad = INDENT * depth
    inner = [
        *doc_block(action.doc, pad + INDENT),
        *(line for m in action.members for line in _member(m, depth + 1)),
    ]
    name = quote(action.name)
    return [f"{pad}action {name} {{", *inner, f"{pad}}}"]


def action_block(definition: ActionDef) -> list[str]:
    inner = [
        *doc_block(definition.doc, INDENT * 2),
        *(line for m in definition.members for line in _member(m, 2)),
    ]
    lines = [f"{INDENT}action def {quote(definition.name)} {{", *inner, f"{INDENT}}}"]
    return lines


def action_usage_line(usage: ActionUsage) -> str:
    name = quote(usage.name)
    return f"{INDENT}action {name} : {quote(usage.type)};"


def perform_lines(perform: Perform, pad: str) -> list[str]:
    usage = quote(perform.usage)
    target = f"{usage}.{quote(perform.action)}"
    if not perform.bindings:
        return [f"{pad}perform {target};"]
    lines = [f"{pad}perform {target} {{"]
    for b in perform.bindings:
        value = f"{quote(b.port)}.{quote(b.feature)}"
        lines.append(f"{pad}{INDENT}{b.direction} {quote(b.name)} = {value};")
    return [*lines, f"{pad}}}"]


def interface_perform_line(perform: tuple[str, str], pad: str) -> str:
    usage = quote(perform[0])
    return f"{pad}perform {usage}.{quote(perform[1])};"


def subject_name(machine: StateMachineDef) -> str:
    """The reference to the subject: the class name, with a leading underscore (A-16, A-58)."""
    return derived(machine.subject)
