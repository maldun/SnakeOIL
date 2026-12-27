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
    ATOM,
    COMMENT_JOINT,
    IMPLIES,
    OPERATOR_LEVELS,
    UNARY,
)
from snakeoil.support.names import literal, quote


def level(expression: Expr) -> int:
    """How tightly the outermost operator of the expression binds."""
    match expression:
        case BoolOp(op=op) | Compare(op=op) | BinOp(op=op):
            return OPERATOR_LEVELS[op]
        case Cond():
            return IMPLIES - 1
        case Implies():
            return IMPLIES
        case Not() | Neg():
            return UNARY
        case Const(value=value) if _is_negative(value):
            return UNARY
        case _:
            return ATOM


def _is_negative(value: float | str | bool) -> bool:
    """Whether the literal is a number written with a minus sign."""
    return isinstance(value, int | float) and not isinstance(value, bool) and value < 0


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
        case Path(names=names):
            # a formula of a part has no parameter in the text
            start = (parameter,) if parameter else ()
            return ".".join(quote(n) for n in (*start, *names))
        case Cond() | Not() | Neg():
            return _render_prefixed(expression, parameter)
        case Compare() | BinOp() | BoolOp() | Implies():
            return _render_infix(expression, parameter)
    raise TypeError(f"unknown expression: {expression!r}")  # pragma: no cover


def _render_prefixed(expression: Cond | Not | Neg, parameter: str) -> str:
    """An operator that starts the text; an operand of its own level keeps parentheses."""

    def operand(child: Expr, parent_level: int) -> str:
        return wrap(child, parent_level, right=True, strict=True, parameter=parameter)

    match expression:
        case Cond(condition=condition, then=then, otherwise=otherwise):
            here = level(expression)
            first, second, third = (
                operand(item, here) for item in (condition, then, otherwise)
            )
            return f"if {first} ? {second} else {third}"
        case Not():
            return f"not {operand(expression.operand, UNARY)}"
        case Neg():
            return f"-{operand(expression.operand, UNARY)}"


def _render_infix(
    expression: Compare | BinOp | BoolOp | Implies, parameter: str
) -> str:
    """Operands joined by their operator, which associates to the left."""
    match expression:
        case Implies(antecedent=antecedent, consequent=consequent):
            word, operands = "implies", [antecedent, consequent]
        case BoolOp(op=word, operands=operands):
            pass
        case (
            Compare(op=word, left=left, right=right)
            | BinOp(op=word, left=left, right=right)
        ):
            operands = [left, right]
    here = level(expression)
    strict = isinstance(expression, Implies)  # no side may be an implication unwrapped
    texts = [
        wrap(item, here, right=index > 0, strict=strict, parameter=parameter)
        for index, item in enumerate(operands)
    ]
    return f" {word} ".join(texts)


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
