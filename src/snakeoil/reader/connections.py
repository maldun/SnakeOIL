# SPDX-License-Identifier: MPL-2.0
"""The connecting forms of the structure reader (N-2.1, G-CONNECT.VALUE).

The value a member has so that its name exists in Python, the `bind` statement with
its ends, and the value an attribute is declared from.
"""

import ast
from collections.abc import Iterable, Iterator, Mapping, Sequence
from dataclasses import dataclass
from types import UnionType
from typing import NamedTuple, Protocol

from snakeoil.model import (
    AssertConstraint,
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
from snakeoil.support.inheritance import Hierarchy, Inherited, kind_of
from snakeoil.support.source import source_name
from snakeoil.support.value_types import fits

End = tuple[str | None, str]
"""An end of a binding (IF-002 v11): (member name or None, feature name)."""

Feature = AttributeDef | PortUsage | PortDecl | SignaturePort
"""What can stand behind the dot of an end."""

OwnPort = PortUsage | PortDecl | SignaturePort
"""What an own port of a part class can be."""


class Resolved(NamedTuple):
    """An end and what stands behind it."""

    end: tuple[str, str]
    feature: Feature


@dataclass
class ValueTypes:
    """Which definition the type of a feature is, and what each specializes (A-84)."""

    bases: dict[str, str]
    """Each value type of the model and the type it specializes, by key."""
    names: dict[str, str]
    """The type names this file writes, each with its key."""
    imported: Mapping[int, str]
    """The key of the type of each feature of an imported part, by its id."""

    def declare(
        self,
        names: Mapping[str, str],
        attribute_types: Iterable[str],
        units: Mapping[str, str],
    ) -> None:
        """Take over the keys of this file, and what its value types specialize."""
        self.names.update(names)
        keys = [self.names[name] for name in attribute_types]
        self.bases.update(zip(keys, keys, strict=True))
        self.bases.update({self.names[name]: base for name, base in units.items()})

    def key(self, feature: AttributeDef | PortUsage) -> str:
        """The key of the type of a feature, as the file that declares it reads it."""
        return self.imported.get(id(feature)) or self.names.get(
            feature.type, feature.type
        )


class Report(Protocol):
    """How a problem is reported: the problem method of the structure reader."""

    def __call__(
        self, node: ast.AST, name: str, message: str, kind: str = "error"
    ) -> None: ...


def bind_call(statement: ast.stmt) -> ast.Call | None:
    """The call of `bind(...)` that is a statement or is assigned; else None."""
    if not isinstance(statement, ast.Expr | ast.Assign | ast.AnnAssign):
        return None
    call = statement.value
    if not (isinstance(call, ast.Call) and isinstance(call.func, ast.Name)):
        return None
    return call if call.func.id == "bind" else None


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


@dataclass
class Formula:
    """A formula that is read when all parts are known (A-88)."""

    owner: str  # the part class
    node: ast.Call | ast.FunctionDef  # the call, or the method under the decorator
    member: AssertConstraint | AttributeDef


def called(value: ast.expr | None, name: str) -> ast.Call | None:
    """The value, if it is a call of that name."""
    if isinstance(value, ast.Call) and isinstance(value.func, ast.Name):
        return value if value.func.id == name else None
    return None


def relation(statement: ast.stmt) -> tuple[str | None, ast.Call] | None:
    """`assert_constraint(...)`, alone or assigned to one name; else None."""
    match statement:
        case ast.Expr(value=value) if call := called(value, "assert_constraint"):
            return None, call
        case ast.Assign(targets=[ast.Name(id=name)], value=value):
            call = called(value, "assert_constraint")
            return None if call is None else (name, call)
    return None


def formula_value(statement: ast.stmt) -> tuple[ast.AnnAssign, ast.Call] | None:
    """`x: attribute[T] = Expression(...)`: the statement without it, and the call."""
    if not isinstance(statement, ast.AnnAssign):
        return None
    call = called(statement.value, "Expression")
    if call is None or not _attribute_annotation(statement.annotation):
        return None
    plain = ast.AnnAssign(
        statement.target, statement.annotation, None, statement.simple
    )
    return ast.copy_location(plain, statement), call


def is_relation_decorator(decorator: ast.expr) -> bool:
    return isinstance(decorator, ast.Name) and decorator.id == "assert_constraint"


def formula_call(statement: ast.AST) -> ast.Call | None:
    """A call of `assert_constraint` or `Expression` anywhere inside the node."""
    for node in ast.walk(statement):
        for name in ("assert_constraint", "Expression"):
            if isinstance(node, ast.expr) and (call := called(node, name)):
                return call
    return None


def _attribute_annotation(annotation: ast.expr) -> bool:
    return (
        isinstance(annotation, ast.Subscript)
        and isinstance(annotation.value, ast.Name)
        and annotation.value.id == "attribute"
    )


class EndResolver:
    """Resolves the ends of connections against the members declared before them."""

    def __init__(
        self,
        hierarchy: Hierarchy,
        many: set[int],
        valueless: set[int],
        types: ValueTypes,
        report: Report,
    ) -> None:
        """Keep the parts that can type a member.

        Args:
            hierarchy: the parts of the file read so far and the imported ones.
            many: the ids of the usages written with `Many`; they are no ends.
            valueless: the ids of the part and port members written without a value.
            types: the value types and which definition a type name stands for.
            report: the problem method of the reader.
        """
        self.hierarchy = hierarchy
        self.many = many
        self.valueless = valueless
        self.types = types
        self.report = report

    def statement(
        self, statement: ast.stmt, call: ast.Call, before: Sequence[Member]
    ) -> Binding | None:
        """The binding of a `bind` statement in a part class; None after an error.

        Requirements: REQ-DGN-039.
        """
        if not isinstance(statement, ast.Expr) or len(call.args) != 2 or call.keywords:
            self.malformed(statement)
            return None
        if formula_call(call) is not None:
            message = "a formula is no end of bind"
            self.report(statement, "bind", message)
            return None
        return self.binding(call, before)

    def malformed(self, statement: ast.stmt) -> None:
        """Report a `bind` of another shape or at another place."""
        message = (
            "bind must be a statement of its own in a part class, with two ends: "
            f"'{ast.unparse(statement)}'"
        )
        self.report(statement, "bind", message)

    def binding(self, call: ast.Call, before: Sequence[Member]) -> Binding | None:
        """`bind(a, b)` as a binding, or None after the errors of its ends.

        Requirements: REQ-SRD-131, REQ-SRD-133, REQ-SRD-134, REQ-DGN-038.
        """
        if self.lacks_for_both(call, before):
            return None
        first, second = (self.binding_end(arg, before) for arg in call.args)
        if first is None or second is None:
            return None
        shown = [ast.unparse(arg) for arg in call.args]
        fault = self.mismatch(shown, first[1], second[1])
        if fault is not None:
            self.report(call, shown[0], fault)
            return None
        if first[0] == second[0]:
            message = f"both ends of bind are the same: '{shown[0]}'"
            self.report(call, shown[0], message, "warning")
        return Binding((first[0], second[0]), call.lineno)

    def mismatch(
        self, shown: Sequence[str], first: Feature, second: Feature
    ) -> str | None:
        """Why the two ends do not fit, or None.

        Requirements: REQ-DGN-035, REQ-DGN-036, REQ-DGN-037, REQ-DGN-038.
        """
        a, b = shown
        if isinstance(first, AttributeDef) and isinstance(second, AttributeDef):
            return self.unrelated_values(shown, first, second)
        if isinstance(first, AttributeDef) or isinstance(second, AttributeDef):
            value, port = (a, b) if isinstance(first, AttributeDef) else (b, a)
            return f"bind joins the value '{value}' and the port '{port}'"
        return self.port_fault(shown, first, second)

    def unrelated_values(
        self, shown: Sequence[str], first: AttributeDef, second: AttributeDef
    ) -> str | None:
        """The fault of two values of which neither type fits the other."""
        a, b = self.types.key(first), self.types.key(second)
        bases = self.types.bases
        if fits(a, b, bases) or fits(b, a, bases):
            return None
        return (
            f"bind joins '{shown[0]}' of type {_named(first.type, a, b)} and "
            f"'{shown[1]}' of the unrelated type {_named(second.type, b, a)}"
        )

    def port_fault(
        self, shown: Sequence[str], first: Feature, second: Feature
    ) -> str | None:
        """Why two ports cannot be bound: the definitions before the direction.

        A port written `Port[...]` or `@port` has a definition of its own, so it fits
        only the same declaration.

        Requirements: REQ-DGN-036, REQ-DGN-037.
        """
        a, b = shown
        if not (isinstance(first, PortUsage) and isinstance(second, PortUsage)):
            if first is second:
                return None
            return (
                f"bind joins '{a}' {_definition_of(first)} and '{b}' "
                f"{_definition_of(second)}: they have no port definition in common"
            )
        one, other = self.types.key(first), self.types.key(second)
        if one != other:
            return (
                f"bind joins '{a}' of the port definition "
                f"{_named(first.type, one, other)} and '{b}' of the unrelated "
                f"definition {_named(second.type, other, one)}"
            )
        if first.conjugated != second.conjugated:
            return f"only one of the ports '{a}' and '{b}' is conjugated"
        return None

    def lacks_for_both(self, call: ast.Call, before: Sequence[Member]) -> bool:
        """Report once if both ends go through one part member no name can go through.

        Requirements: REQ-DGN-033, REQ-SYN-073.
        """
        names = {_through(arg) for arg in call.args}
        name = names.pop() if len(names) == 1 else None
        usage = None if name is None else self.blocked(name, before)
        if usage is None:
            return False
        known = {feature.name for feature in self.features_of(usage.name, before)}
        ends = [arg for arg in call.args if isinstance(arg, ast.Attribute)]
        if not all(end.attr in known for end in ends):
            return False
        self.report_blocked(call, ends, usage, before)
        return True

    def binding_end(
        self, arg: ast.expr, before: Sequence[Member]
    ) -> tuple[End, Feature] | None:
        """An end of `bind` and its feature; None after an error.

        An own port by its name, else (member, feature) of a part member.

        Requirements: REQ-SYN-069.
        """
        if isinstance(arg, ast.Name):
            port = _own_port(arg.id, before)
            if port is not None:
                return self.own_end(arg, port)
        what = "value or port of a part member declared before"
        return self.end(arg, before, Feature, what)

    def own_end(self, arg: ast.Name, port: OwnPort) -> tuple[End, Feature] | None:
        """An own port as an end, if it is typed and has the value it can have.

        Requirements: REQ-DGN-034, REQ-DGN-042.
        """
        if not isinstance(port, PortUsage):
            message = (
                f"'{port.name}' is written with Port or @port: type the port by a "
                "port definition (a PortDef class) to bind it"
            )
            self.report(arg, port.name, message)
            return None
        if id(port) in self.valueless:
            kind = f"Conjugate[{port.type}]" if port.conjugated else port.type
            value = f"{port.name}: {kind} = {port.type}()"
            self.missing(arg, [port.name], port.name, value)
            return None
        return (None, port.name), port

    def missing(
        self, node: ast.AST, ends: Sequence[str], name: str, wanted: str
    ) -> None:
        """Report a member the ends name that has no value."""
        shown = _listed(ends)
        verb = "needs" if len(ends) == 1 else "need"
        message = f"{shown} {verb} a value of '{name}': write {wanted}"
        self.report(node, ends[0], message)

    def blocked(self, name: str, before: Sequence[Member]) -> PartUsage | None:
        """The part member of that name, if `name.feature` raises in Python.

        It was written without a value, or with `subsets` or `redefines`, which are
        None when the model runs.
        """
        for usage in before:
            if (
                isinstance(usage, PartUsage)
                and usage.name == name
                and (id(usage) in self.valueless or _mark_of(usage) is not None)
            ):
                return usage
        return None

    def report_blocked(
        self,
        node: ast.AST,
        ends: Sequence[ast.Attribute],
        usage: PartUsage,
        before: Sequence[Member],
    ) -> None:
        """Report the ends that name such a member: what to write instead.

        A marked member keeps its mark: the class form is offered where it names it.

        Requirements: REQ-DGN-033, REQ-SYN-073.
        """
        shown = list(dict.fromkeys(ast.unparse(end) for end in ends))
        mark = _mark_of(usage)
        if mark is None:
            self.missing(node, shown, usage.name, _part_value(usage))
            return
        message = (
            f"{_listed(shown)} cannot be used: the value {mark}(...) of "
            f"'{usage.name}' is None when the model runs in Python"
        )
        if self.named_by_class(usage, before):
            forms = list(dict.fromkeys(f"{usage.type}.{end.attr}" for end in ends))
            message += f"; name the member by its class: {_listed(forms)}"
        self.report(node, shown[0], message)

    def named_by_class(self, usage: PartUsage, before: Sequence[Member]) -> bool:
        """Whether `Class.name` names this member and no other."""
        taken = any(getattr(m, "name", None) == usage.type for m in before)
        return not taken and self.singles_of(usage.type, before) == [usage.name]

    def singles_of(self, type_name: str, before: Sequence[Member]) -> list[str]:
        """The names of the single part members of that class."""
        return [
            member.name
            for member in before
            if isinstance(member, PartUsage)
            and member.type == type_name
            and self.is_single(member)
        ]

    def bind_value(
        self, attribute: Member | None, value: ast.Attribute, before: Sequence[Member]
    ) -> Member | None:
        """Give an attribute the value of a part member it is declared from.

        Requirements: REQ-SRD-132, REQ-SRD-133, REQ-DGN-035.
        """
        if isinstance(attribute, AttributeDef):
            what = "value of a part member declared before"
            found = self.end(value, before, AttributeDef, what)
            if found is not None:
                attribute.bound = self.fitting(value, found, attribute)
        return attribute

    def fitting(
        self, value: ast.Attribute, found: Resolved, target: AttributeDef
    ) -> tuple[str, str] | None:
        """The end of a declared value, if its type fits the attribute."""
        source = found.feature
        if not isinstance(source, AttributeDef):
            return found.end
        a, b = self.types.key(source), self.types.key(target)
        if fits(a, b, self.types.bases):
            return found.end
        shown = ast.unparse(value)
        message = (
            f"'{shown}' of type {_named(source.type, a, b)} does not fit "
            f"'{target.name}' of type {_named(target.type, b, a)}"
        )
        self.report(value, shown, message)
        return None

    def connected(
        self,
        statement: ast.stmt,
        name: str,
        call: ast.Call,
        before: Sequence[Member],
    ) -> tuple[tuple[str, str], tuple[str, str]] | None:
        """The two ends of the `connect` named `name`; None after an error.

        A port connected to itself gets that one warning and no other check.

        Requirements: REQ-SRD-025, REQ-DGN-043, REQ-DGN-044.
        """
        first, second = (self.connect_end(arg, before) for arg in call.args)
        if first is None or second is None:
            return None
        ends = (first.end, second.end)
        if first.end == second.end:
            message = f"both ends of '{name}' are the same port"
            self.report(statement, name, message, "warning")
            return ends
        fault = self.connect_fault(call.args, first.feature, second.feature)
        if fault is None:
            return ends
        message, kind = fault
        self.report(statement, name, message, kind)
        return None if kind == "error" else ends

    def connect_fault(
        self, args: Sequence[ast.expr], first: Feature, second: Feature
    ) -> tuple[str, str] | None:
        """What does not fit two different ports of a `connect`: message and kind.

        Ports of different definitions are valid SysML, so they are only a warning.

        Requirements: REQ-DGN-043, REQ-DGN-044.
        """
        assert isinstance(first, PortUsage) and isinstance(second, PortUsage)
        a, b = (ast.unparse(arg) for arg in args)
        one, other = self.types.key(first), self.types.key(second)
        if one != other:
            message = (
                f"connect joins '{a}' of the port definition "
                f"{_named(first.type, one, other)} and '{b}' of the different "
                f"definition {_named(second.type, other, one)}"
            )
            return message, "warning"
        if first.conjugated != second.conjugated:
            return None
        how = "both" if first.conjugated else "neither"
        message = (
            f"connect joins '{a}' and '{b}' of the port definition '{first.type}' "
            f"with {how} conjugated: exactly one of the two needs "
            f"Conjugate[{first.type}]"
        )
        return message, "error"

    def connect_end(self, arg: ast.expr, before: Sequence[Member]) -> Resolved | None:
        """An end of `connect` and its port, or None after reporting an error.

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
    ) -> Resolved | None:
        """The end whose feature is of the wanted kind; None after an error.

        One rule for `bind`, declared values and `connect`; `what` names it in the
        error.
        """
        shown = ast.unparse(arg)
        if isinstance(arg, ast.Attribute) and isinstance(arg.value, ast.Name):
            member = self.holder(arg, arg.value.id, before)
            if member is None:
                return None
            feature = self.feature_of(member, arg.attr, wanted, before)
            if feature is not None:
                return self.with_value(arg, arg.value.id, member, feature, before)
        self.report(arg, shown, f"'{shown}' is no {what}")
        return None

    def feature_of(
        self,
        member: str,
        name: str,
        wanted: type | UnionType,
        before: Sequence[Member],
    ) -> Feature | None:
        """The feature of that name and of the wanted kind of the member."""
        for feature in self.features_of(member, before):
            if feature.name == name and isinstance(feature, wanted):
                return feature
        return None

    def with_value(
        self,
        arg: ast.Attribute,
        written: str,
        member: str,
        feature: Feature,
        before: Sequence[Member],
    ) -> Resolved | None:
        """The end, unless it names by its name a part member Python cannot go through.

        Requirements: REQ-DGN-033, REQ-SYN-073.
        """
        usage = self.blocked(written, before)
        if usage is not None:
            self.report_blocked(arg, [arg], usage, before)
            return None
        return Resolved((member, arg.attr), feature)

    def holder(
        self, arg: ast.Attribute, name: str, before: Sequence[Member]
    ) -> str | None:
        """The member an end names: by its name, else by the only member of a class.

        None after the error of a class that several part members have.

        Requirements: REQ-SYN-068, REQ-STR-046, REQ-DGN-032.
        """
        if any(getattr(member, "name", None) == name for member in before):
            return name
        typed = self.singles_of(name, before)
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
            yield from self.inherited_features(self.hierarchy.parts.get(usage.type))

    def is_single(self, usage: PartUsage) -> bool:
        """Not a `Ref` or `Many` part member (REQ-SYN-067)."""
        return not usage.reference and id(usage) not in self.many

    def inherited_features(self, part: PartDef | None) -> Iterator[Feature]:
        """The values and ports of a part and of its general types.

        The first class that declares a name decides, whatever the kind.

        Requirements: REQ-SRD-020, REQ-SRD-133.
        """
        if part is None:
            return
        seen: set[str | None] = set()
        for owner in self.hierarchy.order(part):
            yield from (f for f in _features(owner.members) if f.name not in seen)
            seen |= {getattr(member, "name", None) for member in owner.members}


class ReplacementCheck:
    """Says why a member cannot replace the inherited one of its name (A-92)."""

    def __init__(self, hierarchy: Hierarchy, types: ValueTypes) -> None:
        self.hierarchy = hierarchy
        self.types = types

    def fault(self, name: str, member: Member, inherited: Inherited) -> str | None:
        """Why the member cannot replace that one, or None.

        The message follows the name of the class that declares the member.

        Requirements: REQ-DGN-052, REQ-DGN-053, REQ-DGN-054.
        """
        general, old = inherited
        kind, old_kind = kind_of(member), kind_of(old)
        if kind != old_kind:
            return (
                f"declares '{name}' as {kind}, but inherits it from "
                f"'{general.name}' as {old_kind}: use another name"
            )
        if isinstance(old, AttributeDef) and (old.bound or old.formula):
            what = "a formula" if old.formula else f"the value of '{_dotted(old)}'"
            return (
                f"declares '{name}' again, but in '{general.name}' it has {what}, "
                "which holds always and cannot be replaced"
            )
        misfit = self.misfit(member, old)
        if misfit is None:
            return None
        return (
            f"declares '{name}' again {misfit[0]}, which does not fit the one of "
            f"'{general.name}' {misfit[1]}"
        )

    def misfit(self, member: Member, old: Member) -> tuple[str, str] | None:
        """Both types as a message names them, or None if the first fits.

        A port declared in place has a definition of its own, so it never fits. Nested
        parts, interfaces and relations have no type to compare.
        """
        match member, old:
            case AttributeDef(), AttributeDef():
                a, b = self.types.key(member), self.types.key(old)
                if fits(a, b, self.types.bases):
                    return None
                return (
                    f"with the type {_named(member.type, a, b)}",
                    f"with the type {_named(old.type, b, a)}",
                )
            case PartUsage(), PartUsage():
                return self.part_misfit(member, old)
            case PortUsage(), PortUsage():
                a, b = self.types.key(member), self.types.key(old)
                if a == b:
                    return None
                return (
                    f"with the port definition {_named(member.type, a, b)}",
                    f"with the port definition {_named(old.type, b, a)}",
                )
            case (
                (PortUsage() | PortDecl() | SignaturePort()),
                (PortUsage() | PortDecl() | SignaturePort()),
            ):
                return _definition_of(member), _definition_of(old)
        return None

    def part_misfit(self, member: PartUsage, old: PartUsage) -> tuple[str, str] | None:
        """The same for two part members."""
        if self.hierarchy.part_fits(member, old):
            return None
        note = " of another file" if member.type == old.type else ""
        return f"with the class '{member.type}'", f"with the class '{old.type}'{note}"


def _dotted(attribute: AttributeDef) -> str:
    """The end an attribute is bound to, as it is written."""
    return ".".join(attribute.bound or ())


def _named(written: str, key: str, other: str) -> str:
    """The type as a message names it: with its module if the other type has the
    same name."""
    module, _, name = key.rpartition("/")
    if not module or name != other.rpartition("/")[2]:
        return f"'{written}'"
    return f"'{written}' of the module '{module}'"


def _definition_of(port: Feature) -> str:
    """What a message says about the port definition of one end."""
    if isinstance(port, PortUsage):
        return f"of the port definition '{port.type}'"
    return "with a definition of its own (written with Port or @port)"


def _through(arg: ast.expr) -> str | None:
    """The name before the dot of an end written `name.feature`."""
    if isinstance(arg, ast.Attribute) and isinstance(arg.value, ast.Name):
        return arg.value.id
    return None


def _mark_of(usage: PartUsage) -> str | None:
    """`subsets` or `redefines`, if the member has such a value; else None."""
    if usage.subsets is not None:
        return "subsets"
    return None if usage.redefines is None else "redefines"


def _listed(names: Sequence[str]) -> str:
    """`'a' and 'b'`, as a message names ends."""
    return " and ".join(f"'{name}'" for name in names)


def _part_value(usage: PartUsage) -> str:
    """The declaration of a part member with the value to add."""
    return f"{usage.name}: {usage.type} = {usage.type}()"


def _features(members: Sequence[Member]) -> Iterator[Feature]:
    for member in members:
        if isinstance(member, Feature):
            yield member


def _own_port(name: str, members: Sequence[Member]) -> OwnPort | None:
    """A port member of the part class itself, the last declaration of the name."""
    named = [m for m in members if getattr(m, "name", None) == name]
    last = named[-1] if named else None
    return last if isinstance(last, OwnPort) else None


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
