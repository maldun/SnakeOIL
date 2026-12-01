# SPDX-License-Identifier: LGPL-3.0-or-later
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
)
from snakeoil.writer.names import lower_camel, quote
from snakeoil.writer.packages import doc_block

INDENT = "    "


def action_usage_name(name: str) -> str:
    """A nested action class name as a usage name: `SendOnOffCmd` gives `sendOnOffCmd`."""
    result = lower_camel(name)
    return result[:1].lower() + result[1:]


def _type(name: str) -> str:
    scalars = {"int": "Integer", "float": "Real", "bool": "Boolean", "str": "String"}
    return scalars.get(name) or quote(name)


def _parameter(parameter: ActionParam, pad: str) -> str:
    text = f"{parameter.direction} {quote(lower_camel(parameter.name))}"
    if parameter.type is not None:
        text += f" : {_type(parameter.type)}"
    return f"{pad}{text};"


def _end(end: tuple[str, str]) -> str:
    return f"{quote(action_usage_name(end[0]))}.{quote(lower_camel(end[1]))}"


def _flow(flow: ActionFlow, pad: str) -> str:
    name = quote(lower_camel(flow.name))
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
    name = quote(action_usage_name(action.name))
    return [f"{pad}action {name} {{", *inner, f"{pad}}}"]


def action_block(definition: ActionDef, usages: list[ActionUsage]) -> list[str]:
    """The definition, directly followed by the lines of its usages."""
    inner = [
        *doc_block(definition.doc, INDENT * 2),
        *(line for m in definition.members for line in _member(m, 2)),
    ]
    lines = [f"{INDENT}action def {quote(definition.name)} {{", *inner, f"{INDENT}}}"]
    for usage in usages:
        name = quote(action_usage_name(usage.name))
        lines.append(f"{INDENT}action {name} : {quote(usage.type)};")
    return lines


def perform_lines(perform: Perform, pad: str) -> list[str]:
    usage = quote(action_usage_name(perform.usage))
    target = f"{usage}.{quote(action_usage_name(perform.action))}"
    if not perform.bindings:
        return [f"{pad}perform {target};"]
    lines = [f"{pad}perform {target} {{"]
    for b in perform.bindings:
        value = f"{quote(lower_camel(b.port))}.{quote(lower_camel(b.feature))}"
        lines.append(
            f"{pad}{INDENT}{b.direction} {quote(lower_camel(b.name))} = {value};"
        )
    return [*lines, f"{pad}}}"]


def interface_perform_line(perform: tuple[str, str], pad: str) -> str:
    usage = quote(action_usage_name(perform[0]))
    return f"{pad}perform {usage}.{quote(lower_camel(perform[1]))};"
