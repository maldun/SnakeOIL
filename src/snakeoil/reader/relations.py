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
from snakeoil.reader.demand import Body, BodyReader, demand_of, parts, too_large
from snakeoil.support.expressions import Expressions, Stop, operands
from snakeoil.support.inheritance import Hierarchy
from snakeoil.support.reader_constants import KIND_OF_SCALAR, NUMBER, TRUTH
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
        try:
            if isinstance(formula.node, ast.FunctionDef):
                expression = self.method(part, formula.node)
            else:
                expression = self.lambda_(part, formula.node, member)
            self.check(part, member, expression, formula.node)
        except Stop as stop:
            self.report(stop.node, stop.name, stop.message)
            return
        member.formula = expression

    def lambda_(
        self,
        part: PartDef,
        call: ast.Call,
        member: AssertConstraint | AttributeDef,
    ) -> Expr:
        """`(lambda g: formula)`: one argument, the lambda of one parameter."""
        label = member.name or "assert_constraint"
        match call:
            case ast.Call(args=[ast.Lambda() as lam], keywords=[]) if _one(lam.args):
                expressions = self.expressions(part, lam.args.args[0].arg)
                expression, always = demand_of(lam.body, expressions)
                if parts(expression) > self.max_parts:
                    raise too_large(call, label, self.max_parts)
                if always and isinstance(member, AttributeDef):
                    message = f"'{label}' is a value: it holds at no special time"
                    raise Stop(call, label, f"{message}, write it without always")
                self.demands_something(call, label, expression)
                return expression
        shown = call.func.id if isinstance(call.func, ast.Name) else label
        message = f"write {shown}(lambda g: ...) with one parameter"
        raise Stop(call, label, message)

    def demands_something(self, call: ast.Call, label: str, expression: Expr) -> None:
        """Warn for a relation that can never hold (REQ-DGN-051).

        One that is constantly true is refused in `check`.
        """
        if _is_relation(call) and _never(expression):
            message = f"the relation '{label}' can never hold"
            self.report(call, label, message, "warning")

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
        expression = _whole(body)
        if _never(expression):
            self.report_never(function, body)
        return expression

    def report_never(self, function: ast.FunctionDef, body: Body) -> None:
        """Warn at the line that makes the whole relation false (REQ-DGN-051)."""
        lines = [c.line for c in body.conditions if _never(c.expr)]
        line = lines[0] if lines else function.body[-1].lineno
        place = ast.Pass(lineno=line, col_offset=function.col_offset)
        message = f"the relation '{function.name}' can never hold"
        self.report(place, function.name, message, "warning")

    def expressions(self, part: PartDef, parameter: str) -> Expressions:
        return Expressions(parameter, part, self.hierarchy)

    def check(
        self,
        part: PartDef,
        member: AssertConstraint | AttributeDef,
        expression: Expr,
        node: ast.AST,
    ) -> None:
        """The kinds of the values fit, and a formula says something.

        Requirements: REQ-DGN-047, REQ-DGN-048, REQ-DGN-051.
        """
        kind = self.kind(part, expression, node)
        if isinstance(member, AssertConstraint):
            self.check_relation(member, expression, kind, node)
        else:
            self.check_value(member, expression, kind, node)

    def check_relation(
        self,
        member: AssertConstraint,
        expression: Expr,
        kind: str | None,
        node: ast.AST,
    ) -> None:
        label = member.name or "assert_constraint"
        if kind not in (None, TRUTH):
            shown = render(expression, "")
            message = f"'{label}' must be a truth value, but '{shown}' is {kind}"
            raise Stop(node, label, message)
        if _is_true(expression):
            message = f"the relation '{label}' demands nothing"
            raise Stop(node, label, message)

    def check_value(
        self,
        member: AttributeDef,
        expression: Expr,
        kind: str | None,
        node: ast.AST,
    ) -> None:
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
            case BoolOp() | Not() | Implies():
                return self.of_operands(part, expression, TRUTH, node)
            case BinOp() | Neg():
                return self.of_operands(part, expression, NUMBER, node)
            case Cond(condition=condition, then=then, otherwise=otherwise):
                self.needs(part, condition, TRUTH, node)
                return self.common(part, then, otherwise, node)
        return None

    def of_operands(
        self, part: PartDef, expression: Expr, wanted: str, node: ast.AST
    ) -> str:
        """An operator that takes and gives one kind."""
        for child in operands(expression):
            self.needs(part, child, wanted, node)
        return wanted

    def needs(self, part: PartDef, child: Expr, wanted: str, node: ast.AST) -> None:
        """The operand is of the wanted kind, or its kind is not told."""
        kind = self.kind(part, child, node)
        if kind and kind != wanted:
            shown = render(child, "")
            message = f"'{shown}' is {kind}, where {wanted} is needed"
            raise Stop(node, shown, message)

    def common(
        self, part: PartDef, first: Expr, second: Expr, node: ast.AST
    ) -> str | None:
        """The one kind of the two branches of a condition."""
        one, other = self.kind(part, first, node), self.kind(part, second, node)
        if one and other and one != other:
            a, b = render(first, ""), render(second, "")
            message = f"'{a}' is {one} and '{b}' is {other}: a value has one kind"
            raise Stop(node, a, message)
        return one if one == other else None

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


def _is_relation(call: ast.Call) -> bool:
    return isinstance(call.func, ast.Name) and call.func.id == "assert_constraint"


def _whole(body: Body) -> Expr:
    """The one expression of a body: its demands joined with `and`."""
    if body.constraint is not None:
        return body.constraint
    demands = [condition.expr for condition in body.conditions]
    return demands[0] if len(demands) == 1 else BoolOp("and", demands)


def _never(expression: Expr) -> bool:
    """False in every case, as far as written `False` shows it.

    `is_false` of the requirements asks for a possible False, which is not this.
    """
    match expression:
        case Const(value=value):
            return value is False
        case BoolOp(op=op, operands=items):
            return (any if op == "and" else all)(map(_never, items))
        case Cond(then=then, otherwise=otherwise):
            return _never(then) and _never(otherwise)
    return False


def _is_true(expression: Expr) -> bool:
    """Constantly true: `True`, or only such demands joined with `and`."""
    if isinstance(expression, BoolOp) and expression.op == "and":
        return all(map(_is_true, expression.operands))
    return isinstance(expression, Const) and expression.value is True


def _names(expression: Expr, name: str) -> bool:
    """Whether the expression reads the attribute of that name of the part itself."""
    if isinstance(expression, Path):
        return expression.names == [name]
    return any(_names(child, name) for child in operands(expression))
