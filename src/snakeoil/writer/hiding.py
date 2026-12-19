# SPDX-License-Identifier: MPL-2.0
"""Names that hide: a member that takes a name its body refers to (REQ-SWR-066).

SysML looks a name up in the body first, also among inherited members, so a statement
that names a package element would mean the member instead. Each body is described as a
`Scope`: what its members are called in the SysML text, and the names it looks up.
"""

from collections.abc import Callable, Sequence
from dataclasses import dataclass, field

from snakeoil.diagnostics import Diagnostics, Problem
from snakeoil.model import (
    ActionMember,
    ActionParam,
    AttributeDef,
    ContextMember,
    ContextRef,
    DerivationUse,
    Interface,
    Member,
    NestedAction,
    NestedPart,
    PartDef,
    PartUsage,
    Perform,
    PortDecl,
    PortUsage,
    SatisfyDecl,
    SignaturePort,
    StructureModel,
    UsageDecl,
)

Spell = Callable[[str], str]


@dataclass
class Entry:
    """A member as a name of its body; `own_type` is the case reported elsewhere."""

    name: str
    written: str
    line: int
    own_type: str | None = None


@dataclass
class Scope:
    label: str
    entries: list[Entry] = field(default_factory=list)
    used: set[str] = field(default_factory=set)
    inner: list["Scope"] = field(default_factory=list)
    inherited: list[Entry] = field(default_factory=list)
    local: bool = (
        False  # what it looks up is its own concern, not that of the outer body
    )


@dataclass(frozen=True)
class Spelling:
    """How the writer spells names; passed in, so that the rule follows the writer."""

    type_name: Spell
    member: Spell  # lower camel case
    usage: Spell  # a usage named after a class
    action: Spell
    port_definition: Callable[[str, PortDecl | SignaturePort], str]


class Scopes:
    def __init__(self, model: StructureModel, spell: Spelling) -> None:
        self.model = model
        self.spell = spell
        self.parts = {p.name: p for p in model.parts}

    def all(self) -> list[Scope]:
        model = self.model
        return [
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
        ]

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
                Entry(e.name, f"{e.written}' (inherited from '{name}", e.line)
                for e in body.entries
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
            return
        if isinstance(member, Perform):
            scope.used.add(self.spell.action(member.usage))
            for binding in member.bindings:
                self.binding(
                    scope, self.spell.member(binding.name), binding.port, member
                )
            return
        scope.used |= self.looked_up(port_owner, member)
        if member.name is None:  # an anonymous derivation connection
            return
        own_type = None
        if isinstance(member, AttributeDef | PartUsage | PortUsage):
            own_type = member.type
        entry = Entry(
            self.spell.member(member.name), member.name, member.line, own_type
        )
        scope.entries.append(entry)

    def looked_up(self, port_owner: str, member: ContextMember | Member) -> set[str]:
        """The names the statement of a member refers to."""
        spell = self.spell
        if isinstance(member, SatisfyDecl):
            return {spell.usage(member.path[0]), member.requirement}
        if isinstance(member, DerivationUse):
            return {member.definition}
        if isinstance(member, Interface):
            return {spell.action(member.perform[0])} if member.perform else set()
        if isinstance(member, PortDecl | SignaturePort):
            return {spell.port_definition(port_owner, member)}
        if isinstance(member, AttributeDef | PartUsage | PortUsage):
            return {spell.type_name(member.type).split("::")[0]}
        return set()

    def binding(self, scope: Scope, name: str, port: str, perform: Perform) -> None:
        """`in mp = mp.m;`: inside the perform, `mp` would be the parameter itself."""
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
        for member in members:
            scope.used.add(self.spell.type_name(member.type).split("::")[0])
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
                scope.entries.append(Entry(name, member.name, member.line))
            else:
                if isinstance(member, ActionParam) and member.type:
                    scope.used.add(self.spell.type_name(member.type).split("::")[0])
                name = self.spell.member(member.name)
                scope.entries.append(Entry(name, member.name, member.line))
        return scope

    def usage(self, usage: UsageDecl) -> Scope:
        scope = Scope(f"usage '{usage.name}'")
        scope.used.add(usage.type)
        for nested in usage.usages:
            scope.inner.append(self.usage(nested))
            name = self.spell.usage(nested.name)
            scope.entries.append(Entry(name, nested.name, nested.line))
        return scope


def report_hidden(
    model: StructureModel, spell: Spelling, diagnostics: Diagnostics, file: str
) -> None:
    """One error for each member that hides a name (REQ-STR-043)."""

    def check(scope: Scope) -> set[str]:
        used = set(scope.used)
        for inner in scope.inner:
            used |= check(inner)
        for entry in [*scope.entries, *scope.inherited]:
            if entry.name in used and entry.name != entry.own_type:
                message = (
                    f"member '{entry.written}' of {scope.label} hides '{entry.name}', "
                    "which is used inside it: rename the member"
                )
                problem = Problem(file, entry.line, 1, entry.written, "error", message)
                diagnostics.report(problem)
        return set() if scope.local else used

    for scope in Scopes(model, spell).all():
        check(scope)
