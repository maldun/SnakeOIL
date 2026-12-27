# SPDX-License-Identifier: MPL-2.0
"""The demand forms: constraint bodies with `assert`, and constant values (prototype)."""

import ast
import math
from dataclasses import dataclass, field, fields
from typing import Any

from snakeoil.model import BoolOp, Cond, Condition, Const, Expr, Implies, Not
from snakeoil.support.expressions import Expressions, Stop, unsupported
from snakeoil.support.numbers import outside_pilot_range
from snakeoil.support.reader_constants import (
    CONSTANT_ARITHMETIC,
    CONSTANT_COMPARISONS,
)
from snakeoil.support.source import source_name


class _NotConstant(Exception):
    pass


def _number(value: object) -> Any:
    if isinstance(value, bool) or not isinstance(value, int | float):
        raise _NotConstant
    return value


def _boolean(value: object) -> bool:
    if not isinstance(value, bool):
        raise _NotConstant
    return value


def _fold(node: ast.expr) -> Any:
    """The result of an expression of literals; no name and no call."""
    match node:
        case ast.Constant(value=value) if isinstance(value, int | float):
            return value
        case ast.UnaryOp(op=ast.USub()):
            return -_number(_fold(node.operand))
        case ast.UnaryOp(op=ast.Not()):
            return not _boolean(_fold(node.operand))
        case ast.BinOp() if type(node.op) in CONSTANT_ARITHMETIC:
            left, right = _number(_fold(node.left)), _number(_fold(node.right))
            return CONSTANT_ARITHMETIC[type(node.op)](left, right)
        case ast.BoolOp():
            return _fold_logic(node)
        case ast.Compare():
            return _fold_comparison(node)
    raise _NotConstant


def _fold_logic(node: ast.BoolOp) -> bool:
    """`and` and `or` of `True` and `False`."""
    results = [_boolean(_fold(v)) for v in node.values]
    return all(results) if isinstance(node.op, ast.And) else any(results)


def _fold_comparison(node: ast.Compare) -> bool:
    values = [_fold(node.left), *[_fold(c) for c in node.comparators]]
    if not all(type(o) in CONSTANT_COMPARISONS for o in node.ops):
        raise _NotConstant
    pairs = zip(node.ops, values, values[1:], strict=False)
    return all(CONSTANT_COMPARISONS[type(o)](a, b) for o, a, b in pairs)


def constant_value(node: ast.expr, name: str) -> Const:
    """A literal or a constant expression as a value; a Stop for anything else."""
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return Const(node.value)
    try:
        result = _fold(node)
    except (_NotConstant, ArithmeticError):
        result = None
    finite = not isinstance(result, float) or math.isfinite(result)
    if result is None or not finite or outside_pilot_range(result):
        message = f"the value '{name}' is not a constant: {ast.unparse(node)}"
        raise Stop(node, name, message)
    return Const(result)


def operands(expression: Expr) -> list[Expr]:
    """The expressions right inside this one."""
    members = [getattr(expression, f.name) for f in fields(expression)]
    flat = [e for m in members for e in (m if isinstance(m, list) else [m])]
    return [e for e in flat if isinstance(e, Expr)]


def parts(expression: Expr) -> int:
    """The number of parts of the written-out expression (REQ-RQR-064).

    Local names share their expression, which counts again for each use. Each object is
    looked at once and without recursion, so the count is fast for any size and depth.
    """
    counted: dict[int, int] = {}
    waiting = [expression]
    while waiting:
        inner = operands(waiting[-1])
        missing = [e for e in inner if id(e) not in counted]
        if missing:
            waiting += missing
        else:
            counted[id(waiting.pop())] = 1 + sum(counted[id(e)] for e in inner)
    return counted[id(expression)]


def too_large(constraint: ast.AST, owner: str, limit: int) -> Stop:
    """The error for a constraint above the part limit (REQ-DGN-029)."""
    message = (
        f"the constraint of '{owner}' is too large: written out it has more than "
        f"{limit} parts, and each use of a local name counts again; change the limit "
        "with --max-parts N or limits(max_parts=N)"
    )
    return Stop(constraint, owner, message)


def is_false(expression: Expr) -> bool:
    """A written False among the possible results (REQ-DGN-017)."""
    match expression:
        case Const(value=value):
            return value is False
        case Cond(then=then, otherwise=otherwise):
            return is_false(then) or is_false(otherwise)
        case Implies(consequent=consequent):
            return is_false(consequent)
    return False


@dataclass
class Body:
    """What a constraint function demands: one expression or conditions."""

    constraint: Expr | None = None
    always: bool = False
    conditions: list[Condition] = field(default_factory=list)
    false_lines: list[int] = field(default_factory=list)
    unused: list[tuple[str, ast.stmt]] = field(default_factory=list)  # local names


def _is_true(statement: ast.stmt) -> bool:
    return (
        isinstance(statement, ast.Return)
        and isinstance(statement.value, ast.Constant)
        and statement.value.value is True
    )


def _is_docstring(statement: ast.stmt) -> bool:
    return (
        isinstance(statement, ast.Expr)
        and isinstance(statement.value, ast.Constant)
        and isinstance(statement.value.value, str)
    )


def _local(statement: ast.stmt) -> tuple[str, ast.expr] | None:
    match statement:
        case ast.Assign(targets=[ast.Name(id=name)], value=value):
            return name, value
        case ast.AnnAssign(target=ast.Name(id=name), value=ast.expr() as value):
            return name, value
    return None


def _names_read(statements: list[ast.stmt]) -> set[str]:
    """The names that the statements read; an annotation reads none (REQ-RQR-063)."""
    nodes = [node for statement in statements for node in ast.walk(statement)]
    annotations = {
        id(inner)
        for node in nodes
        if isinstance(node, ast.AnnAssign)
        for inner in ast.walk(node.annotation)
    }
    return {
        node.id
        for node in nodes
        if isinstance(node, ast.Name)
        and isinstance(node.ctx, ast.Load)
        and id(node) not in annotations
    }


def demand_of(node: ast.expr, expressions: Expressions) -> tuple[Expr, bool]:
    """An expression, unwrapped from `always(...)`."""
    match node:
        case ast.Call(func=ast.Name(id="always"), args=[inner], keywords=[]):
            return expressions.tree(inner), True
    return expressions.tree(node), False


def _unsupported_statement(statement: ast.stmt) -> Stop:
    message = f"unsupported statement in a constraint: '{source_name(statement)}'"
    return Stop(statement, source_name(statement), message)


def _offender(statement: ast.stmt, *, nested: bool) -> ast.stmt | None:
    """The statement, or one inside this `if`, that is outside the forms.

    Inside an `if` a `return` is outside them, except `return True`: there the
    missing final one is reported (REQ-DGN-008).
    """
    if isinstance(statement, ast.If):
        return _outside_forms(statement.body + statement.orelse, nested=True)
    allowed = (ast.Assert, ast.Pass) if nested else (ast.Assert, ast.Pass, ast.Return)
    fine = isinstance(statement, allowed) or _is_true(statement)
    return None if fine else statement


def _outside_forms(
    statements: list[ast.stmt], *, nested: bool = False
) -> ast.stmt | None:
    """The first statement outside the forms (REQ-DGN-009), else None."""
    found = (_offender(statement, nested=nested) for statement in statements)
    return next((statement for statement in found if statement is not None), None)


class BodyReader:
    def __init__(
        self,
        function: ast.FunctionDef,
        expressions: Expressions,
        taken: set[str],
        owner: str,
        max_parts: int,
    ) -> None:
        self.function, self.expressions, self.taken = function, expressions, taken
        self.owner = owner  # the name of the requirement
        self.body = Body()
        self.size, self.max_parts = 0, max_parts

    def read(self) -> Body:
        statements = list(self.function.body)
        if statements and _is_docstring(statements[0]):
            statements = statements[1:]
        statements = self.locals(statements)
        last = statements[-1] if statements else None
        if len(statements) == 1 and isinstance(last, ast.Return) and last.value:
            return self.single(last.value)
        if last is None or not _is_true(last):
            raise self.no_final_true(statements)
        return self.demands(statements[:-1])

    def demands(self, statements: list[ast.stmt]) -> Body:
        """The conditions of the statements before the final `return True`."""
        for statement in statements:
            self.statement(statement, [])
        if not self.body.conditions:
            message = "the constraint demands nothing"
            raise Stop(self.function, self.function.name, message)
        return self.body

    def no_final_true(self, statements: list[ast.stmt]) -> Stop:
        """A statement outside the forms (REQ-DGN-009), else the missing return."""
        offender = _outside_forms(statements)
        if offender is not None:
            return _unsupported_statement(offender)
        message = f"the constraint of '{self.owner}' must end with 'return True'"
        return Stop(self.function, self.owner, message)

    def locals(self, statements: list[ast.stmt]) -> list[ast.stmt]:
        """Read the local names at the start; return the rest.

        A name that nothing in the function reads is noted (REQ-RQR-063).
        """
        read = _names_read(statements)
        while statements and (found := _local(statements[0])) is not None:
            name, value = found
            if name in self.taken or name in self.expressions.names:
                message = f"the name '{name}' is assigned twice or is a parameter"
                raise Stop(statements[0], name, message)
            self.expressions.names[name] = self.expressions.tree(value)
            if name not in read:
                self.body.unused.append((name, statements[0]))
            statements = statements[1:]
        return statements

    def grow(self, expression: Expr) -> None:
        """Count a demanded expression; a Stop above the limit.

        Called before anything walks the expression as if it were written out.
        """
        self.size += parts(expression)
        if self.size > self.max_parts:
            raise too_large(self.function, self.owner, self.max_parts)

    def single(self, value: ast.expr) -> Body:
        if _is_true(ast.Return(value=value)):
            message = "the constraint demands nothing"
            raise Stop(self.function, self.function.name, message)
        self.body.constraint, self.body.always = demand_of(value, self.expressions)
        self.grow(self.body.constraint)
        if is_false(self.body.constraint):
            self.body.false_lines.append(value.lineno)
        return self.body

    def statement(self, statement: ast.stmt, guards: list[Expr]) -> None:
        match statement:
            case ast.Assert():
                self.assertion(statement, guards)
            case ast.If():
                test = self.expressions.tree(statement.test)
                for child in statement.body:
                    self.statement(child, [*guards, test])
                for child in statement.orelse:
                    self.statement(child, [*guards, Not(test)])
            case ast.Pass():
                pass
            case _:
                raise _unsupported_statement(statement)

    def assertion(self, statement: ast.Assert, guards: list[Expr]) -> None:
        if statement.msg is not None:
            raise unsupported(statement, "assert with a message")
        if isinstance(statement.test, ast.Tuple):
            raise unsupported(statement, "assert of a tuple: it is always true")
        expression, always = demand_of(statement.test, self.expressions)
        demanded = expression
        if guards:
            guard = guards[0] if len(guards) == 1 else BoolOp("and", guards)
            expression = Implies(guard, demanded)
        self.grow(expression)
        if is_false(demanded):
            self.body.false_lines.append(statement.lineno)
        self.body.conditions.append(Condition(expression, always, statement.lineno))
