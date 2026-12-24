# SPDX-License-Identifier: MPL-2.0
"""Writing demands: the SysML text stays as it was before the cleanup of T-54."""

import pytest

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
    RequirementValue,
    ValueRef,
)
from snakeoil.support.rendering import level, render
from snakeoil.writer.requirements import value_line

_A = Path(["a"])
_B = Path(["b"])
_C = Path(["c"])


@pytest.mark.req("REQ-RQW-010")
@pytest.mark.parametrize(
    ("expression", "text"),
    [
        (Const(-1), "-1"),
        (Const(True), "true"),
        (ValueRef("limit"), "limit"),
        (Path(["sensor", "state"]), "t.sensor.'state'"),
        (BinOp("-", _A, BinOp("-", _B, _C)), "t.a - (t.b - t.c)"),
        (BinOp("*", BinOp("+", _A, _B), _C), "(t.a + t.b) * t.c"),
        (Compare("<", BinOp("+", _A, _B), Const(2)), "t.a + t.b < 2"),
        (BoolOp("or", [BoolOp("and", [_A, _B]), _C]), "t.a and t.b or t.c"),
        (BoolOp("and", [_A, BoolOp("and", [_B, _C])]), "t.a and (t.b and t.c)"),
        (Not(Compare("==", _A, _B)), "not (t.a == t.b)"),
        (Neg(Neg(_A)), "-(-t.a)"),
        (BinOp("*", Const(-2), _A), "-2 * t.a"),
        (Neg(Const(-2)), "-(-2)"),
        (Implies(Implies(_A, _B), _C), "(t.a implies t.b) implies t.c"),
        (Implies(_A, Implies(_B, _C)), "t.a implies (t.b implies t.c)"),
        (Cond(_A, _B, _C), "if t.a ? t.b else t.c"),
        (Cond(_A, Cond(_A, _B, _C), _C), "if t.a ? (if t.a ? t.b else t.c) else t.c"),
    ],
)
def test_an_expression_is_written_with_the_parentheses_it_needs(
    expression: Expr, text: str
) -> None:
    """Example: `a - (b - c)` keeps the parentheses on the right."""
    # Given an expression of the requirement model
    # When it is written for the parameter `t`
    written = render(expression, "t")
    # Then only the parentheses that the meaning needs are there
    assert written == text


@pytest.mark.req("REQ-RQW-010")
def test_the_binding_strength_grows_from_the_condition_to_the_name() -> None:
    """Example: `implies` binds looser than `or`, a name binds tightest."""
    # Given one expression of each strength, loosest first
    ladder: list[Expr] = [
        Cond(_A, _B, _C),
        Implies(_A, _B),
        BoolOp("or", [_A, _B]),
        BoolOp("and", [_A, _B]),
        Compare("==", _A, _B),
        Compare("<", _A, _B),
        BinOp("+", _A, _B),
        BinOp("*", _A, _B),
        Not(_A),
        _A,
    ]
    # When their strengths are asked
    strengths = [level(expression) for expression in ladder]
    # Then each binds tighter than the one before
    assert strengths == sorted(set(strengths))


@pytest.mark.req("REQ-RQW-020")
@pytest.mark.parametrize(
    ("value", "kind"),
    [(True, "Boolean"), (3, "Integer"), (0.5, "Real"), ("x", "String")],
)
def test_a_value_of_a_requirement_gets_the_scalar_type_of_its_constant(
    value: bool | float | str, kind: str
) -> None:
    """Example: `count = 3` is an `Integer` attribute."""
    # Given a value of a requirement
    given = RequirementValue("v", Const(value), 1)
    # When its line is written
    line = value_line(given, False)
    # Then it names the scalar type of the constant
    assert line.strip().startswith(f"attribute v : {kind} default = ")
