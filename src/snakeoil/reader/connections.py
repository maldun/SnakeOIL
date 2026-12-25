# SPDX-License-Identifier: MPL-2.0
"""The connecting forms of the structure reader (N-2.1, G-CONNECT.VALUE).

The value a member has so that its name exists in Python, the `bind` statement with
its ends, and the value an attribute is declared from.
"""

import ast
from collections.abc import Iterator, Mapping, Sequence
from types import UnionType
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
from snakeoil.support.source import source_name

End = tuple[str | None, str]
"""An end of a binding (IF-002 v11): (member name or None, feature name)."""

Feature = AttributeDef | PortUsage | PortDecl | SignaturePort
"""What can stand behind the dot of an end."""

OwnPort = PortUsage | PortDecl | SignaturePort
"""What an own port of a part class can be."""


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
        first, second = (self.binding_end(arg, before) for arg in call.args)
        if first is None or second is None:
            return None
        if first == second:
            shown = ast.unparse(call.args[0])
            message = f"both ends of bind are the same: '{shown}'"
            self.report(call, shown, message, "warning")
        return Binding((first, second), call.lineno)

    def binding_end(self, arg: ast.expr, before: Sequence[Member]) -> End | None:
        """An own port by its name, else (member, feature) of a part member.

        Requirements: REQ-SYN-069.
        """
        if isinstance(arg, ast.Name) and _is_own_port(arg.id, before):
            return None, arg.id
        what = "value or port of a part member declared before"
        return self.end(arg, before, Feature, what)

    def bind_value(
        self, attribute: Member | None, value: ast.Attribute, before: Sequence[Member]
    ) -> Member | None:
        """Give an attribute the value of a part member it is declared from.

        Requirements: REQ-SRD-132, REQ-SRD-133.
        """
        if isinstance(attribute, AttributeDef):
            what = "value of a part member declared before"
            attribute.bound = self.end(value, before, AttributeDef, what)
        return attribute

    def connect_end(
        self, arg: ast.expr, before: Sequence[Member]
    ) -> tuple[str, str] | None:
        """(part, port) of an end of `connect`, or None after reporting an error.

        Requirements: REQ-SRD-020.
        """
        if not (isinstance(arg, ast.Attribute) and isinstance(arg.value, ast.Name)):
            self.report(arg, source_name(arg), "an end of connect must be Part.port")
            return None
        what = "port of a nested part or of a part member declared before"
        return self.end(arg, before, PortUsage, what)

    def end(
        self,
        arg: ast.expr,
        before: Sequence[Member],
        wanted: type | UnionType,
        what: str,
    ) -> tuple[str, str] | None:
        """(member, feature) of an end whose feature is of the wanted kind.

        One rule for `bind`, declared values and `connect`; `what` names it in the
        error.
        """
        shown = ast.unparse(arg)
        if isinstance(arg, ast.Attribute) and isinstance(arg.value, ast.Name):
            member = self.holder(arg, arg.value.id, before)
            if member is None:
                return None
            if any(
                feature.name == arg.attr and isinstance(feature, wanted)
                for feature in self.features_of(member, before)
            ):
                return member, arg.attr
        self.report(arg, shown, f"'{shown}' is no {what}")
        return None

    def holder(
        self, arg: ast.Attribute, name: str, before: Sequence[Member]
    ) -> str | None:
        """The member an end names: by its name, else by the only member of a class.

        None after the error of a class that several part members have.

        Requirements: REQ-SYN-068, REQ-STR-046, REQ-DGN-032.
        """
        if any(getattr(member, "name", None) == name for member in before):
            return name
        typed = [
            member.name
            for member in before
            if isinstance(member, PartUsage)
            and member.type == name
            and self.is_single(member)
        ]
        if len(typed) > 1:
            shown = ast.unparse(arg)
            names = " and ".join(f"'{member}'" for member in typed)
            message = f"'{shown}' is ambiguous: {names} have the type {name}"
            self.report(arg, shown, message)
            return None
        return typed[0] if typed else name

    def features_of(self, name: str, before: Sequence[Member]) -> Iterator[Feature]:
        """The values and ports of the nested or single part member of that name."""
        for member in before:
            if isinstance(member, NestedPart) and member.name == name:
                yield from _features(member.members)
            elif isinstance(member, PartUsage):
                yield from self.usage_features(member, name)

    def usage_features(self, usage: PartUsage, name: str) -> Iterator[Feature]:
        """The features of the part member, if it has that name and is single."""
        if usage.name == name and self.is_single(usage):
            yield from self.inherited_features(usage.type, set())

    def is_single(self, usage: PartUsage) -> bool:
        """Not a `Ref` or `Many` part member (REQ-SYN-067)."""
        return not usage.reference and id(usage) not in self.many

    def inherited_features(self, name: str, seen: set[str]) -> Iterator[Feature]:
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


def _features(members: Sequence[Member]) -> Iterator[Feature]:
    for member in members:
        if isinstance(member, Feature):
            yield member


def _is_own_port(name: str, members: Sequence[Member]) -> bool:
    """A port member of the part class itself, the last declaration of the name."""
    named = [m for m in members if getattr(m, "name", None) == name]
    return bool(named) and isinstance(named[-1], OwnPort)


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
