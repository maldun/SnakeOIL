# SPDX-License-Identifier: MPL-2.0
"""What a model file gets from other model files (G-IMPORT.PAIR)."""

import ast
from collections.abc import Iterable, Mapping
from dataclasses import dataclass, field

from snakeoil.model import (
    AttributeDef,
    AttributeType,
    Member,
    NestedPart,
    PartDef,
    PortDefinition,
    PortUsage,
    StructureModel,
    UnitType,
)

Definition = PartDef | AttributeType | PortDefinition | UnitType


@dataclass(frozen=True)
class ImportedName:
    """One definition of another model file that this file names."""

    module: str
    definition: Definition
    line: int  # of the import statement

    @property
    def name(self) -> str:
        return self.definition.name


@dataclass
class FileImports:
    """The names a file imports, and every part of the files it can reach.

    `parts` is for looking up members along a path or a general type only: a part that
    is not in `names` cannot be named by the file. `unit_bases` likewise names every
    unit type of those files with its base, for the types of their values, and
    `feature_types` the type of every attribute and typed port of their parts, by the
    id of the feature. A type of the model is named by its key (`type_key`): two files
    can write the same name for different definitions. For the same reason
    `general_parts` holds the general types of each of those parts, by the id of the
    part, as its own file means them, `member_parts` the part class of each of
    their part members, by the id of the member, and `part_modules` the file of each
    part (A-96).
    """

    names: list[ImportedName] = field(default_factory=list)
    parts: dict[str, PartDef] = field(default_factory=dict)
    unit_bases: dict[str, str] = field(default_factory=dict)
    feature_types: dict[int, str] = field(default_factory=dict)
    general_parts: dict[int, dict[str, PartDef]] = field(default_factory=dict)
    member_parts: dict[int, PartDef] = field(default_factory=dict)
    part_modules: dict[int, str] = field(default_factory=dict)

    def of(self, kind: type[Definition]) -> set[str]:
        """The imported names of one kind of definition."""
        return {n.name for n in self.names if isinstance(n.definition, kind)}

    def named_parts(self, own: Iterable[PartDef]) -> dict[str, PartDef]:
        """The parts the file can name: its own ones and those it imports.

        Requirements: REQ-IMP-025.
        """
        imported = [n.definition for n in self.names]
        named = {d.name: d for d in imported if isinstance(d, PartDef)}
        return named | {part.name: part for part in own}


@dataclass
class ParsedFile:
    """A syntax tree whose module names are resolved, and what it imports."""

    tree: ast.Module
    imports: FileImports = field(default_factory=FileImports)


def not_imported(name: str) -> str:
    """The message for a name of a file that this one reaches but does not import."""
    return f"'{name}' is in another file: import it to use its name"


def definitions(model: StructureModel) -> dict[str, Definition]:
    """The definitions of a file that another file can import, by name."""
    found: list[Definition] = [
        *model.parts,
        *model.attribute_types,
        *model.port_defs,
        *model.unit_types,
    ]
    return {d.name: d for d in found}


def type_key(module: str, name: str) -> str:
    """The one name of a definition of the model: the file it is in, and its name."""
    return f"{module}/{name}"


def type_names(
    module: str, own: Iterable[str], imported: Iterable[ImportedName]
) -> dict[str, str]:
    """The keys of the names a file can write: its own definitions and the imports."""
    keys = {n.name: type_key(n.module, n.name) for n in imported}
    return keys | {name: type_key(module, name) for name in own}


def feature_types(members: list[Member], keys: Mapping[str, str]) -> dict[int, str]:
    """The key of the type of each attribute and typed port, nested parts included.

    A name that is no definition of the model (a scalar, a library type) is its key.
    """
    found: dict[int, str] = {}
    for member in members:
        if isinstance(member, NestedPart):
            found |= feature_types(member.members, keys)
        elif isinstance(member, AttributeDef | PortUsage):
            found[id(member)] = keys.get(member.type, member.type)
    return found
