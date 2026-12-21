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
)
from snakeoil.support.names import lower_camel, quote
from snakeoil.support.rendering import prose_lines, render
from snakeoil.support.writer_constants import CONSTRAINT_DEPTH, INDENT
from snakeoil.writer.library_constants import PLACES


def requirement_block(requirement: RequirementDef) -> list[str]:
    """The lines of one requirement definition."""
    short = requirement.id.replace("\\", "\\\\").replace("'", "\\'")
    lines = [f"{INDENT}requirement def <'{short}'> {quote(requirement.name)} {{"]
    if requirement.prose and requirement.prose.strip():
        lines.extend(prose_lines(requirement.prose, INDENT * 2))
    subject = quote(lower_camel(requirement.parameter))
    lines.append(f"{INDENT * 2}subject {subject} : {quote(requirement.subject)};")
    if requirement.constraint is not None:
        if requirement.always:
            lines.append(f"{INDENT * 2}// always")
        lines.append(f"{INDENT * 2}require constraint {{")
        lines.append(
            f"{INDENT * CONSTRAINT_DEPTH}{render(requirement.constraint, requirement.parameter)}"
        )
        lines.append(f"{INDENT * 2}}}")
    lines.append(f"{INDENT}}}")
    return lines


def requirement_blocks(
    model: RequirementModel, diagnostics: Diagnostics, file: str
) -> list[list[str]]:
    """All requirement definitions; every prose gets one warning (REQ-RQW-013)."""
    blocks = []
    for requirement in model.requirements:
        if requirement.prose and requirement.prose.strip():
            message = f"the prose of requirement '{requirement.id}' is not verified"
            diagnostics.report(
                Problem(file, requirement.line, 1, requirement.id, "warning", message)
            )
        report_captured(requirement, diagnostics, file)
        blocks.append(requirement_block(requirement))
    return blocks


def report_captured(
    requirement: RequirementDef, diagnostics: Diagnostics, file: str
) -> None:
    """The subject and its type may not be named like a feature a requirement inherits."""
    found = [
        ("subject_name", lower_camel(requirement.parameter), requirement.parameter),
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
