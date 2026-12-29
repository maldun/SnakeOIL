# SPDX-License-Identifier: MPL-2.0
"""Which member of a part class Python finds, its own or an inherited one (A-87).

One rule for every use of a member: the first class in Python's method resolution
order that declares the name decides, whatever the kind of the member. SysML has no
such order, so a name that two unrelated general types declare gets a warning.
"""

from collections.abc import Iterator, Mapping
from typing import NamedTuple

from snakeoil.model import (
    AssertConstraint,
    AttributeDef,
    Binding,
    Interface,
    Member,
    NestedPart,
    PartDef,
    PartUsage,
    Perform,
    PortDecl,
    PortUsage,
    Replacing,
    SignaturePort,
)


class Inherited(NamedTuple):
    """A member that a part inherits, and the class that declares it."""

    general: PartDef
    member: Member


class DeclaredAgain(NamedTuple):
    """A member of a part whose name the part inherits too, and what it inherits."""

    name: str
    member: Member
    inherited: list[Inherited]


class Hierarchy:
    """The part classes a file can reach, and what each of them inherits."""

    def __init__(
        self,
        parts: Mapping[str, PartDef],
        general_parts: Mapping[int, Mapping[str, PartDef]],
        member_parts: Mapping[int, PartDef],
        modules: Mapping[int, str] | None = None,
    ) -> None:
        """Keep the parts by name.

        Args:
            parts: the parts of the file and the imported ones, by name; the caller
                may add to it while it reads.
            general_parts: the general types of each imported part, as its own file
                means them, by the id of the part.
            member_parts: the part class of each part member of an imported part, as
                its own file means it, by the id of the member.
            modules: the file of each imported part, by the id of the part; a part
                that is not in it is declared in the file that is read (A-96).
        """
        self.parts = parts
        self.general_parts = general_parts
        self.member_parts = member_parts
        self.modules = modules or {}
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
                yield member, self._through(part, member.name, self._unrelated(owners))

    def declared_again(self, part: PartDef) -> Iterator[DeclaredAgain]:
        """The members of the part, of any kind, whose name it inherits too.

        Each with what stands above it: two members only if they come from classes of
        which neither derives from the other.

        Requirements: REQ-DGN-052, REQ-DGN-053, REQ-DGN-054, REQ-DGN-055.
        """
        above = self._above([part])
        for member in part.members:
            name = _name(member)
            if name is None:
                continue
            owners = self._unrelated([c for c in above if _declared(c, name)])
            found = [
                Inherited(c, m) for c in owners if (m := _declared(c, name)) is not None
            ]
            if found:
                yield DeclaredAgain(name, member, found)

    def part_fits(self, usage: PartUsage, general: PartUsage) -> bool:
        """The class of the first part member is that of the second or derives from it.

        Also True if a class is not known: it was refused with an error of its own.
        """
        own, other = self._known_class(usage), self._known_class(general)
        if own is None or other is None:
            return True
        return own is other or self.derives(own, other)

    def _known_class(self, usage: PartUsage) -> PartDef | None:
        """The part class of a part member, or None if it was refused."""
        return self.member_parts.get(id(usage)) or self.parts.get(usage.type)

    def hands_down(self, part: PartDef, name: str) -> list[PartDef]:
        """The classes whose declaration of the name reaches the part in SysML.

        The part itself if it declares the name. None if it redefined the member under
        another name: Python still finds the old name there, SysML does not (A-96).
        """
        return self._hands_down(part, name, set())

    def spelled(self, general: PartDef) -> str:
        """The class that declares the member, with its package if it has one.

        Requirements: REQ-SWR-043, REQ-SWR-072.
        """
        package = self.modules.get(id(general))
        return general.name if package is None else f"{package}::{general.name}"

    def declaring(self, part: PartDef, name: str) -> PartDef | None:
        """The first class in Python's order that declares the name, or None."""
        return next((c for c in self.order(part) if _declared(c, name)), None)

    def mark_target(
        self, general: PartDef, name: str, owner: PartDef | None = None
    ) -> str:
        """`name`, or `G::name` if the plain name is not the member the mark names.

        With the part that holds the mark (`owner`), the plain name is right if
        declarations reach it through its direct general types and each is that of the
        class that declares the member or of a class below it (A-97, A-98). Without
        it, the class named in the mark is asked (A-96).

        Requirements: REQ-SWR-043.
        """
        declaring = self.declaring(general, name)
        if declaring is None:
            return name
        if owner is None:
            reaches = bool(self.hands_down(general, name))
        else:
            reaches = self._reaches(owner, name, declaring)
        return name if reaches else f"{self.spelled(declaring)}::{name}"

    def from_root(self, owner: PartDef, written: str, module: str) -> str:
        """`written` from the root of the namespace if a member of the part hides it.

        A member of the part, its own or an inherited one, that has the first name of
        the written mark makes the pilot look there (A-99). `module` is the package of
        the file that is read; a class of another file has its package already.
        """
        first, found, _ = written.partition("::")
        if not found or not any(_declared(c, first) for c in self.order(owner)):
            return written
        packaged = written.count("::") >= 2
        return "$::" + (written if packaged else f"{module}::{written}")

    def _reaches(self, owner: PartDef, name: str, declaring: PartDef) -> bool:
        """The name reaches the part from the class that declares it, and from no other
        class that is not below that one."""
        handed = [c for g in self.generals_of(owner) for c in self.hands_down(g, name)]
        return bool(handed) and all(
            c is declaring or self.derives(c, declaring) for c in handed
        )

    def _hands_down(self, part: PartDef, name: str, seen: set[int]) -> list[PartDef]:
        if _declared(part, name):
            return [part]
        renamed = _renamed_from(part, name)
        if id(part) in seen or None in renamed:
            return []
        seen.add(id(part))
        found = {
            id(c): c
            for general in self.generals_of(part)
            for c in self._hands_down(general, name, seen)
        }
        kept = [c for c in found.values() if c.name not in renamed]
        return self._unrelated(kept)

    def _through(self, part: PartDef, name: str, owners: list[PartDef]) -> list[str]:
        """What a member of the part replaces: the direct general types that hand
        down a declaration the others do not, and the classes that declare the name
        where the direct one renamed it, in the order the part names them."""
        handed = {id(g): self.hands_down(g, name) for g in self.generals_of(part)}
        covered = {id(c) for classes in handed.values() for c in classes}
        found: list[str] = []
        seen: set[frozenset[int]] = set()
        for general in self.generals_of(part):
            reached = [o for o in owners if general is o or self.derives(general, o)]
            key = frozenset(id(c) for c in handed[id(general)])
            if reached and key not in seen:
                seen |= {key} if key else set()
                found += self._named(general, key, reached, covered)
        return list(dict.fromkeys(found))

    def _named(
        self,
        general: PartDef,
        key: frozenset[int],
        reached: list[PartDef],
        covered: set[int],
    ) -> list[str]:
        """The direct general type if it hands the name down, else the classes that
        declare it and that no other direct general type hands down."""
        if key:
            return [general.name]
        return [self.spelled(o) for o in reached if id(o) not in covered]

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


def kind_of(member: Member) -> str | None:
    """The kind of a member as a message names it; None for one without a name."""
    match member:
        case AttributeDef():
            return "an attribute"
        case PartUsage() | NestedPart():
            return "a part"
        case PortUsage() | PortDecl() | SignaturePort():
            return "a port"
        case Interface():
            return "an interface"
        case AssertConstraint():
            return "a relation"
        case _:
            return None


def _same_kind(member: Replacing, general: PartDef) -> bool:
    """The general type declares a member of that name and kind itself.

    A nested part is none: nothing replaces it (limit of A-92).
    """
    found = _declared(general, member.name)
    return isinstance(found, Replacing) and kind_of(found) == kind_of(member)


def _renamed_from(part: PartDef, name: str) -> list[str | None]:
    """The classes whose member of that name the part redefines under another name.

    A class is `None` if the mark does not say it, because it was written plain: all
    that reaches the part is meant (A-96, A-97). Written with a class (`Car::engine`,
    `cars::Car::engine`), only the declaration of that class is meant (A-99).
    """
    return [
        _class_of_mark(m.redefines)
        for m in part.members
        if isinstance(m, PartUsage)
        and m.redefines is not None
        and m.redefines.split("::")[-1] == name
        and m.name != name
    ]


def _class_of_mark(written: str) -> str | None:
    """The class in a written mark (`cars::Car::engine` gives `Car`), or None."""
    names = written.split("::")
    return names[-2] if len(names) > 1 else None


def _names(part: PartDef) -> set[str]:
    """The names a part declares itself."""
    return {name for member in part.members if (name := _name(member))}
