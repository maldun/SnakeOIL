# SPDX-License-Identifier: MPL-2.0
"""The formulas of a part: asserted relations and declared formulas (N-2, A-88).

They are read when all parts are known, because a formula may name a member declared
later or inherited. N-2 wires this reader into the structure reader: it uses the body
reader of the requirement constraints, which the structure reader may not import.
"""

import ast

from snakeoil.model import (
    AssertConstraint,
    AttributeDef,
    BinOp,
    BoolOp,
    Compare,
    Cond,
    Const,
    Expr,
    Implies,
    Neg,
    Not,
    PartDef,
    PartUsage,
    Path,
)
from snakeoil.reader.connections import Formula, Report, ValueTypes
from snakeoil.reader.demand import BodyReader, demand_of, parts, too_large
from snakeoil.support.expressions import Expressions, Stop, operands
from snakeoil.support.inheritance import Hierarchy
from snakeoil.support.reader_constants import KIND_OF_SCALAR, TRUTH
from snakeoil.support.rendering import render


class FormulaReader:
    """Reads one formula into the member that holds it."""

    def __init__(
        self,
        hierarchy: Hierarchy,
        types: ValueTypes,
        report: Report,
        max_parts: int,
    ) -> None:
        self.hierarchy, self.types = hierarchy, types
        self.report, self.max_parts = report, max_parts

    def read(self, part: PartDef, formula: Formula) -> None:
        """Set the formula of the member, or report the one problem of it.

        Requirements: REQ-SRD-135, REQ-SRD-136, REQ-SRD-137.
        """
        member = formula.member
        label = member.name or "assert_constraint"
        try:
            if isinstance(formula.node, ast.FunctionDef):
                expression = self.method(part, formula.node)
            else:
                expression = self.lambda_(part, formula.node, label)
            self.check(part, member, expression, formula.node)
        except Stop as stop:
            self.report(stop.node, stop.name, stop.message)
            return
        member.formula = expression

    def lambda_(self, part: PartDef, call: ast.Call, label: str) -> Expr:
        """`(lambda g: formula)`: one argument, the lambda of one parameter."""
        match call:
            case ast.Call(args=[ast.Lambda() as lam], keywords=[]) if _one(lam.args):
                expressions = self.expressions(part, lam.args.args[0].arg)
                expression, _ = demand_of(lam.body, expressions)
                if parts(expression) > self.max_parts:
                    raise too_large(call, label, self.max_parts)
                return expression
        shown = call.func.id if isinstance(call.func, ast.Name) else label
        message = f"write {shown}(lambda g: ...) with one parameter"
        raise Stop(call, label, message)

    def method(self, part: PartDef, function: ast.FunctionDef) -> Expr:
        """The method under `@assert_constraint`, read like a constraint function.

        Requirements: REQ-SYN-077.
        """
        returns = function.returns
        plain = returns is None or (
            isinstance(returns, ast.Name) and returns.id == "bool"
        )
        arguments = function.args
        if not (plain and _one(arguments) and arguments.args[0].arg == "self"):
            message = f"write '{function.name}' with the parameter self alone -> bool"
            raise Stop(function, function.name, message)
        expressions = self.expressions(part, "self")
        reader = BodyReader(
            function, expressions, {"self"}, function.name, self.max_parts
        )
        body = reader.read()
        for name, statement in body.unused:
            message = f"the name '{name}' is not used"
            self.report(statement, name, message, "warning")
        if body.constraint is not None:
            return body.constraint
        demands = [condition.expr for condition in body.conditions]
        return demands[0] if len(demands) == 1 else BoolOp("and", demands)

    def expressions(self, part: PartDef, parameter: str) -> Expressions:
        return Expressions(parameter, part, self.hierarchy)

    def check(
        self,
        part: PartDef,
        member: AssertConstraint | AttributeDef,
        expression: Expr,
        node: ast.AST,
    ) -> None:
        """The kinds of the values fit, and no attribute is its own value.

        Requirements: REQ-DGN-047, REQ-DGN-048.
        """
        kind = self.kind(part, expression, node)
        if isinstance(member, AssertConstraint):
            return
        if _names(expression, member.name):
            message = f"'{member.name}' is given by a formula that names itself"
            raise Stop(node, member.name, message)
        declared = self.kind_of_type(member)
        if declared and kind and declared != kind:
            shown = render(expression, "")
            message = (
                f"'{member.name}' is {declared}, but its formula '{shown}' is {kind}"
            )
            raise Stop(node, member.name, message)

    def kind(self, part: PartDef, expression: Expr, node: ast.AST) -> str | None:
        """Number, text or truth value; None where it is not told."""
        match expression:
            case Const(value=value):
                return KIND_OF_SCALAR.get(type(value).__name__)
            case Path(names=names):
                return self.kind_of_path(part, names)
            case Compare(left=left, right=right):
                self.compared(part, left, right, node)
                return TRUTH
        kinds = [self.kind(part, child, node) for child in operands(expression)]
        match expression:
            case BoolOp() | Not() | Implies():
                return TRUTH
            case Neg():
                return kinds[0]
            case BinOp() | Cond():
                first, second = kinds[-2:]
                return first if first == second else None
        return None

    def compared(self, part: PartDef, left: Expr, right: Expr, node: ast.AST) -> None:
        first = self.kind(part, left, node)
        second = self.kind(part, right, node)
        if first and second and first != second:
            a, b = render(left, ""), render(right, "")
            message = f"'{a}' is {first} and '{b}' is {second}: they are not compared"
            raise Stop(node, a, message)

    def kind_of_path(self, part: PartDef, names: list[str]) -> str | None:
        """The kind of the attribute at the end of a path the expressions accepted."""
        for name in names[:-1]:
            usage = self.hierarchy.member(part, name)
            assert isinstance(usage, PartUsage)
            part = self.hierarchy.class_of(usage)
        attribute = self.hierarchy.member(part, names[-1])
        assert isinstance(attribute, AttributeDef)
        return self.kind_of_type(attribute)

    def kind_of_type(self, attribute: AttributeDef) -> str | None:
        """The kind of the type, through the types it specializes."""
        key = self.types.key(attribute)
        seen: set[str] = set()
        while key not in seen and self.types.bases.get(key, key) != key:
            seen.add(key)
            key = self.types.bases[key]
        return KIND_OF_SCALAR.get(key)


def _one(arguments: ast.arguments) -> bool:
    """One plain parameter without a default."""
    extra = arguments.posonlyargs or arguments.kwonlyargs or arguments.defaults
    return len(arguments.args) == 1 and not (
        extra or arguments.vararg or arguments.kwarg
    )


def _names(expression: Expr, name: str) -> bool:
    """Whether the expression reads the attribute of that name of the part itself."""
    if isinstance(expression, Path):
        return expression.names == [name]
    return any(_names(child, name) for child in operands(expression))
