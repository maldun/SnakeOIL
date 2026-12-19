# SPDX-License-Identifier: MPL-2.0
"""The requirement writer: requirements as SysML requirement definitions (N-3.2).

Expressions get parentheses only where the meaning needs them. Binding strength,
loosest first, follows the KerML grammar: implies, or, and, equality (== !=),
relational (< <= > >=), additive, multiplicative, unary. Python's `not` binds
looser than a comparison, SysML's tighter, so `not (a == b)` keeps its parentheses.
"""

import re

from snakeoil.diagnostics import Diagnostics, Problem
from snakeoil.model import (
    BinOp,
    BoolOp,
    Compare,
    Const,
    Expr,
    Implies,
    Neg,
    Not,
    Path,
    RequirementDef,
    RequirementModel,
)
from snakeoil.writer.library_features import PLACES
from snakeoil.writer.names import literal, lower_camel, quote

INDENT = "    "
UNARY, ATOM = 9, 10


def level(expression: Expr) -> int:
    """How tightly the outermost operator of the expression binds."""
    match expression:
        case Implies():
            return 1
        case BoolOp(op="or"):
            return 2
        case BoolOp():
            return 4
        case Compare(op="==" | "!="):
            return 5
        case Compare():
            return 6
        case BinOp(op="+" | "-"):
            return 7
        case BinOp():
            return 8
        case Not() | Neg():
            return UNARY
        case Const(value=value) if (
            isinstance(value, int | float) and not isinstance(value, bool) and value < 0
        ):
            return UNARY
        case _:
            return ATOM


def wrap(
    child: Expr, parent_level: int, *, right: bool, strict: bool, parameter: str
) -> str:
    """The child as text, in parentheses if the parent's operator needs them."""
    text = render(child, parameter)
    own = level(child)
    if own < parent_level or (own == parent_level and (right or strict)):
        return f"({text})"
    return text


def render(expression: Expr, parameter: str) -> str:
    """The expression as SysML text."""
    match expression:
        case Const(value=value):
            return literal(value)
        case Path(names=names):
            return ".".join(
                [quote(lower_camel(parameter)), *[quote(lower_camel(n)) for n in names]]
            )
        case Compare(op=op, left=left, right=right):
            here = level(expression)
            parts = [
                wrap(left, here, right=False, strict=False, parameter=parameter),
                wrap(right, here, right=True, strict=False, parameter=parameter),
            ]
            return f"{parts[0]} {op} {parts[1]}"
        case BinOp(op=op, left=left, right=right):
            here = level(expression)
            parts = [
                wrap(left, here, right=False, strict=False, parameter=parameter),
                wrap(right, here, right=True, strict=False, parameter=parameter),
            ]
            return f"{parts[0]} {op} {parts[1]}"
        case BoolOp(op=op, operands=operands):
            here = level(expression)
            texts = [
                wrap(item, here, right=index > 0, strict=False, parameter=parameter)
                for index, item in enumerate(operands)
            ]
            return f" {op} ".join(texts)
        case Implies(antecedent=antecedent, consequent=consequent):
            here = level(expression)
            first = wrap(
                antecedent, here, right=False, strict=True, parameter=parameter
            )
            second = wrap(
                consequent, here, right=True, strict=True, parameter=parameter
            )
            return f"{first} implies {second}"
        case Not(operand=operand):
            return f"not {wrap(operand, UNARY, right=True, strict=True, parameter=parameter)}"
        case Neg(operand=operand):
            return (
                f"-{wrap(operand, UNARY, right=True, strict=True, parameter=parameter)}"
            )
    raise TypeError(f"unknown expression: {expression!r}")  # pragma: no cover


COMMENT_JOINT = re.compile(r"(?<=/)(?=\*)|(?<=\*)(?=/)")


def break_marks(text: str) -> str:
    """A space wherever a slash meets an asterisk: no comment mark is left (REQ-RQW-015).

    Zero-width matches also cover overlapping marks such as `/*/`.
    """
    return COMMENT_JOINT.sub(" ", text)


def prose_lines(prose: str, indent: str) -> list[str]:
    """The doc comment of the prose: one line for one line, else a block (REQ-RQW-012, 014)."""
    lines = [line.rstrip() for line in prose.strip().splitlines()]
    if len(lines) == 1:
        return [f"{indent}doc /* {break_marks(lines[0])} */"]
    block = [f"{indent} * {break_marks(line)}".rstrip() for line in lines]
    return [f"{indent}doc /*", *block, f"{indent} */"]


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
            f"{INDENT * 3}{render(requirement.constraint, requirement.parameter)}"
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
