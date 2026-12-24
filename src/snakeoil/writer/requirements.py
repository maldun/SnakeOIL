# SPDX-License-Identifier: MPL-2.0
"""The requirement writer: requirements as SysML requirement definitions (N-3.2).

Expressions get parentheses only where the meaning needs them. Binding strength,
loosest first, follows the KerML grammar: implies, or, and, equality (== !=),
relational (< <= > >=), additive, multiplicative, unary. Python's `not` binds
looser than a comparison, SysML's tighter, so `not (a == b)` keeps its parentheses.
"""

from snakeoil.diagnostics import Diagnostics, Problem
from snakeoil.model import (
    RequirementDef,
    RequirementModel,
    RequirementValue,
)
from snakeoil.support.names import literal, quote
from snakeoil.support.rendering import prose_lines, render
from snakeoil.support.writer_constants import (
    CONSTRAINT_DEPTH,
    INDENT,
    SCALAR_TYPES,
)
from snakeoil.writer.library_constants import PLACES


def requirement_block(
    requirement: RequirementDef, inherited: frozenset[str] = frozenset()
) -> list[str]:
    """The lines of one requirement definition."""
    short = requirement.id.replace("\\", "\\\\").replace("'", "\\'")
    base = f" :> {quote(requirement.base)}" if requirement.base else ""
    name = quote(requirement.name)
    lines = [f"{INDENT}requirement def <'{short}'> {name}{base} {{"]
    if requirement.prose and requirement.prose.strip():
        lines.extend(prose_lines(requirement.prose, INDENT * 2))
    if requirement.base is None:
        subject = quote(requirement.parameter)
        lines.append(f"{INDENT * 2}subject {subject} : {quote(requirement.subject)};")
    lines.extend(value_line(v, v.name in inherited) for v in requirement.values)
    demands = [(c.expr, c.always) for c in requirement.conditions]
    if requirement.constraint is not None:
        demands = [(requirement.constraint, requirement.always)]
    for expression, always in demands:
        if always:
            lines.append(f"{INDENT * 2}// always")
        lines.append(f"{INDENT * 2}require constraint {{")
        lines.append(
            f"{INDENT * CONSTRAINT_DEPTH}{render(expression, requirement.parameter)}"
        )
        lines.append(f"{INDENT * 2}}}")
    lines.append(f"{INDENT}}}")
    return lines


def value_line(value: RequirementValue, redefined: bool) -> str:
    """A value: a redefinition if a base has it, else a typed attribute."""
    text = literal(value.value.value)
    name = quote(value.name)
    if redefined:
        return f"{INDENT * 2}attribute :>> {name} default = {text};"
    kind = SCALAR_TYPES[type(value.value.value).__name__]
    return f"{INDENT * 2}attribute {name} : {kind} default = {text};"


def inherited_values(
    requirement: RequirementDef, by_name: dict[str, RequirementDef]
) -> frozenset[str]:
    """The names of the values of all bases."""
    found: set[str] = set()
    base = requirement.base
    while base is not None:
        found |= {v.name for v in by_name[base].values}
        base = by_name[base].base
    return frozenset(found)


def requirement_blocks(
    model: RequirementModel, diagnostics: Diagnostics, file: str
) -> list[list[str]]:
    """All requirement definitions; every prose gets one warning (REQ-RQW-013)."""
    blocks = []
    # the first of a name wins, as in the reader: a chain of bases then ends
    by_name = {r.name: r for r in reversed(model.requirements)}
    for requirement in model.requirements:
        if requirement.prose and requirement.prose.strip():
            message = f"the prose of requirement '{requirement.id}' is not verified"
            diagnostics.report(
                Problem(file, requirement.line, 1, requirement.id, "warning", message)
            )
        report_captured(requirement, diagnostics, file)
        inherited = inherited_values(requirement, by_name)
        blocks.append(requirement_block(requirement, inherited))
    return blocks


def report_captured(
    requirement: RequirementDef, diagnostics: Diagnostics, file: str
) -> None:
    """The subject and its type may not be named like a feature a requirement inherits."""
    found = [("subject_name", v.name, v.name) for v in requirement.values]
    if requirement.base is None:
        found += [
            ("subject_name", requirement.parameter, requirement.parameter),
            ("subject_type", requirement.subject, requirement.subject),
        ]
    for place, name, written in found:
        if name in PLACES[place]:
            message = (
                f"'{written}' is used in requirement '{requirement.id}', where it means "
                f"the feature '{name}' of the library, not your element: rename it"
            )
            problem = Problem(file, requirement.line, 1, written, "error", message)
            diagnostics.report(problem)
