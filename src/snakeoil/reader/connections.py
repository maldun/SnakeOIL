# SPDX-License-Identifier: MPL-2.0
"""The connecting forms of the structure reader (N-2.1, G-CONNECT.VALUE).

The value a member has so that its name exists in Python, the `bind` statement with
its ends, and the value an attribute is declared from.
"""

import ast
from collections.abc import Iterator, Mapping, Sequence
from typing import Protocol

from snakeoil.model import (
    AttributeDef,
    Binding,
    Member,
    NestedPart,
    PartDef,
    PartUsage,
    PortDecl,
    PortUsage,
    SignaturePort,
)

End = tuple[str | None, str]
"""An end of a binding (IF-002 v11): (member name or None, feature name)."""


class Report(Protocol):
    """How a problem is reported: the problem method of the structure reader."""

    def __call__(
        self, node: ast.AST, name: str, message: str, kind: str = "error"
    ) -> None: ...


def is_bind(statement: ast.stmt) -> ast.Call | None:
    """The call of a statement `bind(first, second)`; None for any other statement."""
    if not (isinstance(statement, ast.Expr) and isinstance(statement.value, ast.Call)):
        return None
    call = statement.value
    named = isinstance(call.func, ast.Name) and call.func.id == "bind"
    return call if named and len(call.args) == 2 and not call.keywords else None


def bound_value(statement: ast.stmt) -> tuple[ast.AnnAssign, ast.Attribute] | None:
    """`x: attribute[T] = a.b`: the statement without its value, and the value."""
    if not isinstance(statement, ast.AnnAssign):
        return None
    value, annotation = statement.value, statement.annotation
    if not (
        isinstance(value, ast.Attribute)
        and isinstance(value.value, ast.Name)
        and isinstance(annotation, ast.Subscript)
        and isinstance(annotation.value, ast.Name)
        and annotation.value.id == "attribute"
    ):
        return None
    plain = ast.AnnAssign(statement.target, annotation, None, statement.simple)
    return ast.copy_location(plain, statement), value


class EndResolver:
    """Resolves the ends of connections against the members declared before them."""

    def __init__(
        self, parts: Mapping[str, PartDef], many: set[int], report: Report
    ) -> None:
        """Keep the parts that can type a member.

        Args:
            parts: the parts of the file read so far and the imported ones, by name.
            many: the ids of the usages written with `Many`; they are no ends.
            report: the problem method of the reader.
        """
        self.parts = parts
        self.many = many
        self.report = report

    def binding(self, call: ast.Call, before: Sequence[Member]) -> Binding | None:
        """`bind(a, b)` as a binding, or None after the errors of its ends.

        Requirements: REQ-SRD-131, REQ-SRD-133, REQ-SRD-134.
        """
        first, second = (self.end(arg, before) for arg in call.args)
        if first is None or second is None:
            return None
        if first == second:
            shown = ast.unparse(call.args[0])
            message = f"both ends of bind are the same: '{shown}'"
            self.report(call, shown, message, "warning")
        return Binding((first, second), call.lineno)

    def bind_value(
        self, attribute: Member | None, value: ast.Attribute, before: Sequence[Member]
    ) -> Member | None:
        """Give an attribute the value of a part member it is declared from.

        Requirements: REQ-SRD-132, REQ-SRD-133.
        """
        if isinstance(attribute, AttributeDef):
            end = self.end(value, before, values_only=True)
            if end is not None and end[0] is not None:
                attribute.bound = (end[0], end[1])
        return attribute

    def end(
        self, arg: ast.expr, before: Sequence[Member], values_only: bool = False
    ) -> End | None:
        """`member.name` with a single part member declared before and its feature.

        With `values_only` the feature is a value: a port is none.
        """
        if isinstance(arg, ast.Attribute) and isinstance(arg.value, ast.Name):
            member = arg.value.id
            if any(
                feature.name == arg.attr
                and (not values_only or isinstance(feature, AttributeDef))
                for feature in self.features_of(member, before)
            ):
                return member, arg.attr
        shown = ast.unparse(arg)
        kind = "value" if values_only else "value or port"
        message = f"'{shown}' is no {kind} of a part member declared before"
        self.report(arg, shown, message)
        return None

    def features_of(
        self, name: str, before: Sequence[Member]
    ) -> Iterator[AttributeDef | PortUsage | PortDecl | SignaturePort]:
        """The values and ports of the single part member of that name, if any."""
        for member in before:
            if isinstance(member, NestedPart) and member.name == name:
                yield from _features(member.members)
            elif isinstance(member, PartUsage) and self.is_single(member, name):
                yield from self.inherited_features(member.type, set())

    def is_single(self, usage: PartUsage, name: str) -> bool:
        """The part member of that name, not a `Ref` or `Many` one (REQ-SYN-067)."""
        return usage.name == name and not usage.reference and id(usage) not in self.many

    def inherited_features(
        self, name: str, seen: set[str]
    ) -> Iterator[AttributeDef | PortUsage | PortDecl | SignaturePort]:
        """The values and ports of a part and of its general types.

        A name the part declares itself hides that name of a general type.
        """
        part = self.parts.get(name)
        if part is None or name in seen:
            return
        seen.add(name)
        yield from _features(part.members)
        own = {getattr(member, "name", None) for member in part.members}
        for general in part.general_types:
            inherited = self.inherited_features(general, seen)
            yield from (feature for feature in inherited if feature.name not in own)


def _features(
    members: Sequence[Member],
) -> Iterator[AttributeDef | PortUsage | PortDecl | SignaturePort]:
    for member in members:
        if isinstance(member, AttributeDef | PortUsage | PortDecl | SignaturePort):
            yield member


def is_own_value(value: ast.expr | None, type_name: str) -> bool:
    """`T()` on a member of type T: a call of its own class without arguments.

    Such a value says nothing about the model (REQ-SYN-070, 071); any other value is
    left to the caller, which reports it (REQ-DGN-040).
    """
    return (
        isinstance(value, ast.Call)
        and isinstance(value.func, ast.Name)
        and value.func.id == type_name
        and not value.args
        and not value.keywords
    )
