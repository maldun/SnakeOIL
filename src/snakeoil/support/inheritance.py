# SPDX-License-Identifier: MPL-2.0
"""Which member of a part class Python finds, its own or an inherited one (A-87).

One rule for every use of a member: the first class in Python's method resolution
order that declares the name decides, whatever the kind of the member. SysML has no
such order, so a name that two unrelated general types declare gets a warning.
"""

from collections.abc import Iterator, Mapping

from snakeoil.model import (
    AttributeDef,
    Binding,
    Member,
    PartDef,
    PartUsage,
    Perform,
    PortDecl,
    PortUsage,
    Replacing,
    SignaturePort,
)


class Hierarchy:
    """The part classes a file can reach, and what each of them inherits."""

    def __init__(
        self,
        parts: Mapping[str, PartDef],
        general_parts: Mapping[int, Mapping[str, PartDef]],
        member_parts: Mapping[int, PartDef],
    ) -> None:
        """Keep the parts by name.

        Args:
            parts: the parts of the file and the imported ones, by name; the caller
                may add to it while it reads.
            general_parts: the general types of each imported part, as its own file
                means them, by the id of the part.
            member_parts: the part class of each part member of an imported part, as
                its own file means it, by the id of the member.
        """
        self.parts = parts
        self.general_parts = general_parts
        self.member_parts = member_parts
        self.stand_ins: dict[tuple[int, tuple[type, ...]], type | None] = {}
        """The stand-in of a part with these bases, made once (F-19)."""

    def generals_of(self, part: PartDef) -> list[PartDef]:
        """The general types of a part, as its file means their names."""
        known = self.general_parts.get(id(part), self.parts)
        return [known[name] for name in part.general_types if name in known]

    def derives(self, part: PartDef, general: PartDef) -> bool:
        """The part derives from that very class, not from one of the same name."""
        return any(above is general for above in self._above([part]))

    def class_of(self, usage: PartUsage) -> PartDef:
        """The part class of a part member, as the file that declares it means it."""
        return self.member_parts.get(id(usage)) or self.parts[usage.type]

    def order(self, part: PartDef) -> list[PartDef]:
        """The part and its general types in the order Python looks into them.

        Classes whose order Python refuses, or that form a cycle, are read depth
        first: each general type with all above it, then the next one.
        """
        found = self._stand_in(part, {})
        if found is None:
            return list(self._depth_first(part, set()))
        return [vars(cls)["part"] for cls in found.__mro__[:-1]]  # not `object`

    def member(self, part: PartDef, name: str) -> Member | None:
        """The member of that name that Python finds, or None."""
        own = _declared(part, name)  # the part is the first Python looks into
        if own is not None:
            return own
        found = (_declared(owner, name) for owner in self.order(part)[1:])
        return next((member for member in found if member is not None), None)

    def conflicts(self, part: PartDef) -> dict[str, list[PartDef]]:
        """The names the part inherits from classes of which neither derives from
        the other, each with those classes; a name the part declares is none.

        Requirements: REQ-DGN-045.
        """
        if all(len(self.generals_of(c)) < 2 for c in [part, *self._above([part])]):
            return {}  # one line of classes: each name has one owner
        declared = _names(part)
        owners: dict[str, list[PartDef]] = {}
        for general in self.order(part)[1:]:
            for name in _names(general) - declared:
                owners.setdefault(name, []).append(general)
        found = {
            name: self._unrelated(classes)
            for name, classes in owners.items()
            if len(classes) > 1
        }
        return {name: classes for name, classes in found.items() if len(classes) > 1}

    def replacements(self, part: PartDef) -> Iterator[tuple[Replacing, list[str]]]:
        """The members of the part that replace an inherited one of the same kind,
        each with the direct general types it is inherited from.

        Two of them only if it comes from classes of which neither derives from the
        other.

        Requirements: REQ-SRD-138.
        """
        above = self._above([part])
        for member in part.members:
            if not isinstance(member, Replacing):
                continue
            owners = [c for c in above if _same_kind(member, c)]
            if owners:
                yield member, self._through(part, self._unrelated(owners))

    def _through(self, part: PartDef, owners: list[PartDef]) -> list[str]:
        """The direct general types that lead to the owners, one for each, in the
        order the part names them."""
        generals = self.generals_of(part)
        found = {
            next(g.name for g in generals if g is owner or self.derives(g, owner))
            for owner in owners
        }
        return [general.name for general in generals if general.name in found]

    def _unrelated(self, classes: list[PartDef]) -> list[PartDef]:
        """Those of the classes that no other of them derives from."""
        above = {id(part) for part in self._above(classes)}
        return [c for c in classes if id(c) not in above]

    def _above(self, classes: list[PartDef]) -> list[PartDef]:
        """Every class that one of these derives from, each once."""
        todo = [general for c in classes for general in self.generals_of(c)]
        found: dict[int, PartDef] = {}
        while todo:
            part = todo.pop()
            if id(part) not in found:
                found[id(part)] = part
                todo.extend(self.generals_of(part))
        return list(found.values())

    def _stand_in(self, part: PartDef, made: dict[int, type | None]) -> type | None:
        """An empty class with the general classes of the part, so that Python says
        the order; None if it refuses them or if they form a cycle."""
        if id(part) not in made:
            made[id(part)] = None  # what a cycle meets while the bases are made
            bases = [self._stand_in(g, made) for g in self.generals_of(part)]
            known = tuple(base for base in bases if base is not None)
            if len(known) == len(bases):
                made[id(part)] = self._with_bases(part, known)
        return made[id(part)]

    def _with_bases(self, part: PartDef, bases: tuple[type, ...]) -> type | None:
        """The class of the part below these, or None if Python refuses them."""
        key = (id(part), bases)
        if key not in self.stand_ins:
            self.stand_ins[key] = _new_class(part, bases)
        return self.stand_ins[key]

    def _depth_first(self, part: PartDef, seen: set[int]) -> Iterator[PartDef]:
        if id(part) in seen:
            return
        seen.add(id(part))
        yield part
        for general in self.generals_of(part):
            yield from self._depth_first(general, seen)


def _new_class(part: PartDef, bases: tuple[type, ...]) -> type | None:
    """A new stand-in of a part, or None if Python refuses its bases."""
    try:
        return type(part.name, bases, {"part": part})
    except TypeError:
        return None


def _name(member: Member) -> str | None:
    """The name a member gives its class; a `perform` and a `bind` give none."""
    return None if isinstance(member, Perform | Binding) else member.name


def _declared(part: PartDef, name: str) -> Member | None:
    """The first member of that name that the part declares itself, or None."""
    return next((m for m in part.members if _name(m) == name), None)


def _kind(member: Member | None) -> str | None:
    """Attribute, part or port; None for a member that nothing replaces."""
    if isinstance(member, AttributeDef):
        return "attribute"
    if isinstance(member, PartUsage):
        return "part"
    if isinstance(member, PortUsage | PortDecl | SignaturePort):
        return "port"
    return None


def _same_kind(member: Replacing, general: PartDef) -> bool:
    """The general type declares a member of that name and kind itself."""
    return _kind(_declared(general, member.name)) == _kind(member)


def _names(part: PartDef) -> set[str]:
    """The names a part declares itself."""
    return {name for member in part.members if (name := _name(member))}
