# SPDX-License-Identifier: MPL-2.0
"""Expressions and prose as SysML text (shared by the requirement and the state writer).

Expressions get parentheses only where the meaning needs them. Binding strength,
loosest first, follows the KerML grammar: implies, or, and, equality (== !=),
relational (< <= > >=), additive, multiplicative, unary. Python's `not` binds
looser than a comparison, SysML's tighter, so `not (a == b)` keeps its parentheses.
"""

from snakeoil.model import (
    BinOp,
    BoolOp,
    Compare,
    Cond,
    Const,
    Expr,
    Implies,
    Neg,
    Not,
    Path,
    ValueRef,
)
from snakeoil.support.constants import (
    AND,
    ATOM,
    COMMENT_JOINT,
    EQUALITY,
    IMPLIES,
    OR,
    ORDER,
    PRODUCT,
    SUM,
    UNARY,
)
from snakeoil.support.names import literal, quote


def level(expression: Expr) -> int:
    """How tightly the outermost operator of the expression binds."""
    match expression:
        case Cond():
            return IMPLIES - 1
        case Implies():
            return IMPLIES
        case BoolOp(op="or"):
            return OR
        case BoolOp():
            return AND
        case Compare(op=op):
            return EQUALITY if op in ("==", "!=") else ORDER
        case BinOp(op=op):
            return SUM if op in ("+", "-") else PRODUCT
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
        case ValueRef(name=name):
            return quote(name)
        case Cond(condition=condition, then=then, otherwise=otherwise):
            here = level(expression)
            texts = [
                wrap(item, here, right=False, strict=True, parameter=parameter)
                for item in (condition, then, otherwise)
            ]
            return f"if {texts[0]} ? {texts[1]} else {texts[2]}"
        case Path(names=names):
            return ".".join([quote(parameter), *[quote(n) for n in names]])
        case (
            Compare(op=op, left=left, right=right)
            | BinOp(op=op, left=left, right=right)
        ):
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
