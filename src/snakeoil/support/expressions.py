# SPDX-License-Identifier: MPL-2.0
"""The translation of one constraint expression (shared by the requirement and the state reader)."""

import ast
import math
from dataclasses import fields
from types import MappingProxyType
from typing import Final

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
    Interface,
    Member,
    Neg,
    NestedPart,
    Not,
    PartDef,
    PartUsage,
    Path,
    ValueRef,
)
from snakeoil.support.constants import ARITHMETIC_OPS, COMPARE_OPS, PILOT_INTEGERS
from snakeoil.support.inheritance import Hierarchy
from snakeoil.support.numbers import outside_pilot_range
from snakeoil.support.source import source_name


class Stop(Exception):
    """A problem in one requirement: reported once, the requirement is dropped."""

    def __init__(self, node: ast.AST, name: str, message: str) -> None:
        super().__init__(message)
        self.node, self.name, self.message = node, name, message


def unsupported(node: ast.AST, what: str) -> Stop:
    return Stop(node, source_name(node), f"unsupported {what}")


# what a message calls a member that is neither an attribute nor a port
_KINDS: Final[MappingProxyType[type, str]] = MappingProxyType(
    {
        AssertConstraint: "relation",
        Interface: "interface",
        NestedPart: "nested part",
        PartUsage: "part",
    }
)


def _path_member(node: ast.Attribute, name: str, member: Member) -> Stop:
    """The error for a member in a path that is no attribute (or a part not at the end)."""
    kind = _KINDS.get(type(member), "port")
    return Stop(
        node,
        name,
        f"unsupported member '{name}' ({kind}) in a path: only attributes of parts",
    )


class Expressions:
    """Translation of one constraint expression."""

    def __init__(self, parameter: str, subject: PartDef, hierarchy: Hierarchy) -> None:
        self.parameter, self.subject = parameter, subject
        self.hierarchy = hierarchy
        self.self_name: str | None = None  # `self` of a constraint method
        self.values: set[str] = set()
        self.names: dict[str, Expr] = {}  # local names of a constraint function

    def tree(self, node: ast.expr) -> Expr:
        match node:
            case ast.Compare():
                return self.compare(node)
            case ast.BoolOp():
                op = "and" if isinstance(node.op, ast.And) else "or"
                return BoolOp(op, [self.tree(v) for v in node.values])
            case ast.UnaryOp():
                return self.unary(node)
            case ast.BinOp():
                return self.binary(node)
            case ast.IfExp():
                return Cond(
                    self.tree(node.test), self.tree(node.body), self.tree(node.orelse)
                )
            case ast.Call():
                return self.call(node)
        return self.operand(node)

    def operand(self, node: ast.expr) -> Expr:
        """A literal, a value or path of the subject, or a local name."""
        match node:
            case ast.Constant():
                return self.constant(node)
            case ast.Attribute() if (
                isinstance(node.value, ast.Name) and node.value.id == self.self_name
            ):
                return self.value_of(node)
            case ast.Attribute():
                return self.path(node)
            case ast.Name() if node.id in self.names:
                return self.names[node.id]
        raise unsupported(node, f"construct {type(node).__name__} in a constraint")

    def value_of(self, node: ast.Attribute) -> ValueRef:
        if node.attr not in self.values:
            message = f"unknown value 'self.{node.attr}' of the requirement"
            raise Stop(node, node.attr, message)
        return ValueRef(node.attr)

    def binary(self, node: ast.BinOp) -> Expr:
        symbol = ARITHMETIC_OPS.get(type(node.op))
        if symbol is None:
            raise unsupported(node, f"operator {type(node.op).__name__}")
        return BinOp(symbol, self.tree(node.left), self.tree(node.right))

    def compare(self, node: ast.Compare) -> Expr:
        operands = [self.tree(node.left), *[self.tree(c) for c in node.comparators]]
        comparisons: list[Expr] = []
        for index, operator in enumerate(node.ops):
            symbol = COMPARE_OPS.get(type(operator))
            if symbol is None:
                raise unsupported(node, f"comparison {type(operator).__name__}")
            comparisons.append(Compare(symbol, operands[index], operands[index + 1]))
        return comparisons[0] if len(comparisons) == 1 else BoolOp("and", comparisons)

    def unary(self, node: ast.UnaryOp) -> Expr:
        if isinstance(node.op, ast.Not):
            return Not(self.tree(node.operand))
        if isinstance(node.op, ast.USub):
            return self.negation(node)
        raise unsupported(node, f"operator {type(node.op).__name__}")

    def negation(self, node: ast.UnaryOp) -> Expr:
        """`-x`: a negative number is one constant, `-True` is an error."""
        operand = node.operand
        number = operand.value if isinstance(operand, ast.Constant) else None
        if isinstance(number, bool):
            raise unsupported(node, "negation of a bool: use not")
        if isinstance(number, int | float):
            negated = ast.Constant(value=-number)
            return self.constant(ast.copy_location(negated, node))
        return Neg(self.tree(operand))

    def constant(self, node: ast.Constant) -> Const:
        value = node.value
        if outside_pilot_range(value):
            raise unsupported(node, f"number outside {PILOT_INTEGERS}")
        if isinstance(value, bool | int | str) or (
            isinstance(value, float) and math.isfinite(value)
        ):
            return Const(value)
        raise unsupported(node, "literal")

    def call(self, node: ast.Call) -> Expr:
        if (
            isinstance(node.func, ast.Name)
            and node.func.id == "implies"
            and len(node.args) == 2
            and not node.keywords
        ):
            return Implies(self.tree(node.args[0]), self.tree(node.args[1]))
        if isinstance(node.func, ast.Name) and node.func.id == "always":
            raise unsupported(node, "use of always: only around the whole constraint")
        raise unsupported(node, "call in a constraint: only implies and always")

    def member_of(self, node: ast.Attribute, part: PartDef, name: str) -> Member:
        """The member `name` a part has or inherits; a Stop if there is none.

        Requirements: REQ-SYN-075, REQ-RQR-014.
        """
        member = self.hierarchy.member(part, name)
        if member is not None:
            return member
        raise Stop(node, name, f"unknown member '{name}' of part '{part.name}'")

    def path(self, node: ast.Attribute) -> Path:
        names = self.path_names(node)
        part = self.subject
        for index, name in enumerate(names):
            member = self.member_of(node, part, name)
            last = index == len(names) - 1
            if isinstance(member, PartUsage) and not last:
                part = self.hierarchy.class_of(member)
            elif not (isinstance(member, AttributeDef) and last):
                raise _path_member(node, name, member)
        return Path(names)

    def path_names(self, node: ast.Attribute) -> list[str]:
        """The names of `parameter.a.b`, in order; an error if it does not start there."""
        names: list[str] = []
        current: ast.expr = node
        while isinstance(current, ast.Attribute):
            names.append(current.attr)
            current = current.value
        if not (isinstance(current, ast.Name) and current.id == self.parameter):
            raise unsupported(node, "path: it must start at the parameter")
        names.reverse()
        return names


def operands(expression: Expr) -> list[Expr]:
    """The expressions right inside this one."""
    members = [getattr(expression, f.name) for f in fields(expression)]
    flat = [e for m in members for e in (m if isinstance(m, list) else [m])]
    return [e for e in flat if isinstance(e, Expr)]
