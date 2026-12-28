# SPDX-License-Identifier: MPL-2.0
"""Names that hide: a member that takes a name its body refers to (REQ-SWR-066).

SysML looks a name up in the body first, also among inherited members, so a statement
that names a package element would mean the member instead. Each body is described as a
`Scope`: what its members are called in the SysML text, and the names it looks up.
"""

from collections.abc import Callable, Iterator, Sequence
from dataclasses import dataclass, field

from snakeoil.diagnostics import Diagnostics, Problem
from snakeoil.model import (
    ActionMember,
    ActionParam,
    AssertConstraint,
    AttributeDef,
    Binding,
    ContextMember,
    ContextRef,
    DerivationDef,
    DerivationUse,
    Expr,
    Interface,
    Member,
    NestedAction,
    NestedPart,
    PartDef,
    PartUsage,
    Path,
    Perform,
    PortDecl,
    PortUsage,
    Replacing,
    SatisfyDecl,
    SignaturePort,
    StateMachineDef,
    StructureModel,
    UsageDecl,
)
from snakeoil.support.expressions import operands
from snakeoil.support.names import spelled_with_class
from snakeoil.support.writer_constants import SYSML_SCALARS
from snakeoil.writer.derivations import needs_import
from snakeoil.writer.library_constants import PLACES

Spell = Callable[[str], str]


@dataclass
class Entry:
    """A member as a name of its body; `own_type` is the case reported elsewhere."""

    name: str
    written: str
    line: int
    own_type: str | None = None
    origin: str | None = None  # the general part an inherited member comes from


@dataclass
class Scope:
    label: str
    entries: list[Entry] = field(default_factory=list)
    used: set[str] = field(default_factory=set)
    inner: list["Scope"] = field(default_factory=list)
    inherited: list[Entry] = field(default_factory=list)
    captured: list[Entry] = field(default_factory=list)  # names a library feature takes
    local: bool = (
        False  # what it looks up is its own concern, not that of the outer body
    )


@dataclass(frozen=True)
class Spelling:
    """How the writer spells names; passed in, so that the rule follows the writer."""

    type_name: Spell
    member: Spell  # the name as written
    usage: Spell  # a usage named after a class
    action: Spell
    port_definition: Callable[[str, PortDecl | SignaturePort], str]
    library: Callable[[str], str | None]  # the library name a type is written with


class Scopes:
    def __init__(self, model: StructureModel, spell: Spelling) -> None:
        self.model = model
        self.spell = spell
        self.parts = {p.name: p for p in model.parts}
        self.library_used: set[str] = set()  # library names the model writes

    def all(self) -> list[Scope]:
        model = self.model
        scopes = [
            *(self.part(p) for p in model.parts),
            *(
                self.body(c.name, c.name, c.members, f"context '{c.name}'")
                for c in model.contexts
            ),
            *(
                self.values(a.name, a.members, "attribute definition")
                for a in model.attribute_types
            ),
            *(
                self.values(d.name, d.features, "port definition")
                for d in model.port_defs
            ),
            *(self.action(d.name, d.members) for d in model.action_defs),
            *(self.usage(u) for u in model.usages),
            *(self.machine(m) for m in model.state_machines),
            *(self.derivation(d) for d in model.derivation_defs),
        ]
        for unit in model.unit_types:
            self.library(unit.base)
        return [*scopes, self.package()]

    def library(self, type_name: str) -> str:
        """The first name of a type in the text; a library name is noted."""
        root = self.spell.library(type_name)
        if root is not None:
            self.library_used.add(root)
        return self.spell.type_name(type_name).split("::")[0]

    def typed(self, scope: Scope, place: str, type_name: str, line: int) -> str:
        """Like `library`; a type named like a feature of the body is a capture."""
        first = self.library(type_name)
        self.captured(scope, place, first, type_name, line)
        return first

    def package(self) -> Scope:
        """The package: a definition may not take the name of a library type in use."""
        model = self.model
        used = self.library_used
        for alias in model.aliases:
            self.library(alias.target)
        used |= {i.package.split("::")[0] for i in model.imports}
        if used & set(SYSML_SCALARS):
            used.add("ScalarValues")
        used |= self.derivation_names()
        scope = Scope("the package", used=used)
        named: list[tuple[str, int]] = [
            *((x.name, x.line) for x in model.aliases),
            *((x.name, x.line) for x in model.unit_types),
            *((x.name, x.line) for x in model.parts),
            *((x.name, x.line) for x in model.attribute_types),
            *((x.name, x.line) for x in model.port_defs),
            *((x.name, x.line) for x in model.action_defs),
            *((x.name, x.line) for x in model.state_machines),
            *((x.name, x.line) for x in model.requirement_defs),
            *((x.name, x.line) for x in model.derivation_defs),
        ]
        for name, line in named:
            scope.entries.append(Entry(self.spell.type_name(name), name, line))
        return scope

    def derivation_names(self) -> set[str]:
        """The names of the derivation library that the writer uses."""
        if not needs_import(self.model):
            return set()
        names = {"RequirementDerivation", "derivation"}
        for definition in self.model.derivation_defs:
            for end in definition.ends:
                names.add("original" if end.kind == "original" else "derive")
        return names

    def machine(self, machine: StateMachineDef) -> Scope:
        """States, entry and exit actions and transitions beside the subject type."""
        scope = Scope(f"state machine '{machine.name}'", used={machine.subject})
        for state in machine.states:
            name = self.spell.action(state.name)
            scope.entries.append(Entry(name, state.name, state.line))
            for action in state.actions:
                scope.entries.append(
                    Entry(self.spell.action(action.name), action.name, state.line)
                )
        for transition in machine.transitions:
            scope.entries.append(
                Entry(transition.name, transition.name, transition.line)
            )
        return scope

    def derivation(self, definition: DerivationDef) -> Scope:
        """The ends of a derivation definition beside the requirements they name."""
        scope = Scope(f"derivation definition '{definition.name}'")
        for end in definition.ends:
            scope.used.add(end.type)
            name = self.spell.member(end.name)
            scope.entries.append(Entry(name, end.name, end.line))
        return scope

    def part(self, part: PartDef) -> Scope:
        scope = self.body(part.name, part.name, part.members, f"part '{part.name}'")
        scope.inherited = self.inherited(part, set())
        return scope

    def inherited(self, part: PartDef, seen: set[str]) -> list[Entry]:
        found: list[Entry] = []
        for name in part.general_types:
            general = self.parts.get(name)
            if general is None or name in seen:
                continue
            seen.add(name)
            body = self.body(general.name, general.name, general.members, "")
            found += [
                Entry(e.name, e.written, e.line, origin=name) for e in body.entries
            ]
            found += self.inherited(general, seen)
        return found

    def body(
        self,
        owner: str,
        port_owner: str,
        members: Sequence[ContextMember | Member],
        label: str,
    ) -> Scope:
        """A part, a nested part or a usage context."""
        scope = Scope(label)
        for member in members:
            if isinstance(member, NestedPart):
                inner = self.body(
                    f"{owner}.{member.name}",
                    port_owner + member.name,
                    member.members,
                    f"part '{owner}.{member.name}'",
                )
                scope.inner.append(inner)
                scope.entries.append(
                    Entry(self.spell.usage(member.name), member.name, member.line)
                )
            else:
                self.member(scope, port_owner, member)
        return scope

    def member(
        self, scope: Scope, port_owner: str, member: ContextMember | Member
    ) -> None:
        if isinstance(member, ContextRef):  # it is that element, so it hides nothing
            # unless the pilot reads the name as a feature of the library (H-1, A-35)
            name = self.spell.usage(member.name)
            self.captured(scope, "ref", name, member.name, member.line)
            return
        if isinstance(member, Perform | Binding):
            self.nameless(scope, member)
            return
        self.relations(scope, member)
        scope.used |= self.looked_up(port_owner, member)
        if isinstance(member, SatisfyDecl):
            first = member.path[0]
            self.captured(scope, "satisfy", self.spell.usage(first), first, member.line)
        if isinstance(member, Interface) and member.perform:
            usage = member.perform[0]
            self.captured(
                scope, "interface", self.spell.action(usage), usage, member.line
            )
        if isinstance(member, AttributeDef | PartUsage | PortUsage):
            self.captured(
                scope, "type_part", self.library(member.type), member.type, member.line
            )
        if member.name is None:  # an anonymous derivation connection
            return
        own_type = None
        if isinstance(member, AttributeDef | PartUsage | PortUsage):
            own_type = member.type
        entry = Entry(
            self.spell.member(member.name), member.name, member.line, own_type
        )
        scope.entries.append(entry)

    def relations(self, scope: Scope, member: ContextMember | Member) -> None:
        """The first name of each path of a relation, each once: the constraint has
        features of its own."""
        if isinstance(member, AssertConstraint):
            for first in dict.fromkeys(_first_names(member.formula)):
                name = self.spell.member(first)
                self.captured(scope, "relation", name, first, member.line)

    def nameless(self, scope: Scope, member: Perform | Binding) -> None:
        """A perform; the ends of a binding name members of this part and hide nothing."""
        if isinstance(member, Perform):
            self.perform(scope, member)

    def perform(self, scope: Scope, member: Perform) -> None:
        """A `perform`: its action is used, and its bindings are looked up."""
        scope.used.add(self.spell.action(member.usage))
        name = self.spell.action(member.usage)
        self.captured(scope, "perform", name, member.usage, member.line)
        for binding in member.bindings:
            self.binding(scope, self.spell.member(binding.name), binding.port, member)

    def captured(
        self, scope: Scope, place: str, name: str, written: str, line: int
    ) -> None:
        """A name that means a feature of the library in this place of the body."""
        if name in PLACES[place]:
            scope.captured.append(Entry(name, written, line))

    def names_classes(self, port_owner: str, member: Replacing) -> bool:
        """The member is written `:>> A::x`, so the classes are looked up (A-96)."""
        part = next((p for p in self.model.parts if p.name == port_owner), None)
        return spelled_with_class(member.replaces, part.general_types if part else [])

    def looked_up(self, port_owner: str, member: ContextMember | Member) -> set[str]:
        """The names the statement of a member refers to."""
        spell = self.spell
        if isinstance(member, Replacing) and self.names_classes(port_owner, member):
            classes = {spell.type_name(c.split("::")[0]) for c in member.replaces}
            return classes | self.type_of(port_owner, member)
        if isinstance(member, SatisfyDecl):
            return {spell.usage(member.path[0]), member.requirement}
        if isinstance(member, DerivationUse):
            return {member.definition}
        if isinstance(member, Interface):
            return {spell.action(member.perform[0])} if member.perform else set()
        if isinstance(member, Replacing):
            return self.type_of(port_owner, member)
        return set()

    def type_of(self, port_owner: str, member: Replacing) -> set[str]:
        """The first name of the type an attribute, a part or a port is written with."""
        if isinstance(member, PortDecl | SignaturePort):
            return {self.spell.port_definition(port_owner, member)}
        return {self.library(member.type)}

    def binding(self, scope: Scope, name: str, port: str, perform: Perform) -> None:
        """`in mp = mp.m;`: inside the perform, `mp` would be the parameter itself."""
        self.captured(scope, "binding", self.spell.member(port), port, perform.line)
        if name == self.spell.member(port):
            inner = Scope(f"perform of '{perform.usage}.{perform.action}'", local=True)
            inner.entries.append(Entry(name, port, perform.line))
            inner.used.add(name)
            scope.inner.append(inner)

    def values(
        self, owner: str, members: Sequence[AttributeDef | PortDecl], kind: str
    ) -> Scope:
        """An attribute or port definition."""
        scope = Scope(f"{kind} '{owner}'")
        place = "type_port" if kind == "port definition" else "type_attribute"
        for member in members:
            scope.used.add(self.typed(scope, place, member.type, member.line))
            name = self.spell.member(member.name)
            scope.entries.append(Entry(name, member.name, member.line))
        return scope

    def action(self, owner: str, members: list[ActionMember]) -> Scope:
        scope = Scope(f"action '{owner}'")
        for member in members:
            if isinstance(member, NestedAction):
                scope.inner.append(
                    self.action(f"{owner}.{member.name}", member.members)
                )
                name = self.spell.action(member.name)
            else:
                self.parameter_type(scope, member)
                name = self.spell.member(member.name)
            scope.entries.append(Entry(name, member.name, member.line))
        return scope

    def parameter_type(self, scope: Scope, member: ActionMember) -> None:
        """The type of an action parameter is used in the action."""
        if isinstance(member, ActionParam) and member.type:
            first = self.typed(scope, "type_action", member.type, member.line)
            scope.used.add(first)

    def usage(self, usage: UsageDecl) -> Scope:
        scope = Scope(f"usage '{usage.name}'")
        scope.used.add(usage.type)
        for nested in usage.usages:
            scope.inner.append(self.usage(nested))
            name = self.spell.usage(nested.name)
            scope.entries.append(Entry(name, nested.name, nested.line))
        return scope


def _report_captured_names(scope: Scope, diagnostics: Diagnostics, file: str) -> None:
    """A library name that a place of the scope uses where the model's element is meant."""
    for entry in scope.captured:
        message = (
            f"'{entry.written}' is used in {scope.label}, where it means the "
            f"feature '{entry.name}' of the library, not your element: rename it"
        )
        diagnostics.report(
            Problem(file, entry.line, 1, entry.written, "error", message)
        )


def _report_hiding_members(
    scope: Scope, used: set[str], diagnostics: Diagnostics, file: str
) -> None:
    """A member whose name is used inside the scope for something else."""
    for entry in [*scope.entries, *scope.inherited]:
        if entry.name in used and entry.name != entry.own_type:
            where = f" (inherited from '{entry.origin}')" if entry.origin else ""
            message = (
                f"member '{entry.written}'{where} of {scope.label} hides "
                f"'{entry.name}', which is used inside it: rename the member"
            )
            problem = Problem(file, entry.line, 1, entry.written, "error", message)
            diagnostics.report(problem)


def _check_scope(scope: Scope, diagnostics: Diagnostics, file: str) -> set[str]:
    """Report the problems of a scope and its inner scopes; the names used outside."""
    _report_captured_names(scope, diagnostics, file)
    used = set(scope.used)
    for inner in scope.inner:
        used |= _check_scope(inner, diagnostics, file)
    _report_hiding_members(scope, used, diagnostics, file)
    return set() if scope.local else used


def report_hidden(
    model: StructureModel, spell: Spelling, diagnostics: Diagnostics, file: str
) -> None:
    """One error for each member that hides a name (REQ-STR-043)."""
    for scope in Scopes(model, spell).all():
        _check_scope(scope, diagnostics, file)


def _first_names(formula: Expr) -> Iterator[str]:
    """The first name of every path in the formula."""
    if isinstance(formula, Path):
        yield formula.names[0]
    for child in operands(formula):
        yield from _first_names(child)
