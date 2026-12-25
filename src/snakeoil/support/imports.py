# SPDX-License-Identifier: MPL-2.0
"""What a model file gets from other model files (G-IMPORT.PAIR, prototype round 04)."""

import ast
from dataclasses import dataclass, field

from snakeoil.model import (
    AttributeType,
    PartDef,
    PortDefinition,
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
    unit type of those files with its base, for the types of their values.
    """

    names: list[ImportedName] = field(default_factory=list)
    parts: dict[str, PartDef] = field(default_factory=dict)
    unit_bases: dict[str, str] = field(default_factory=dict)

    def of(self, kind: type[Definition]) -> set[str]:
        """The imported names of one kind of definition."""
        return {n.name for n in self.names if isinstance(n.definition, kind)}


@dataclass
class ParsedFile:
    """A syntax tree whose module names are resolved, and what it imports."""

    tree: ast.Module
    imports: FileImports = field(default_factory=FileImports)


def definitions(model: StructureModel) -> dict[str, Definition]:
    """The definitions of a file that another file can import, by name."""
    found: list[Definition] = [
        *model.parts,
        *model.attribute_types,
        *model.port_defs,
        *model.unit_types,
    ]
    return {d.name: d for d in found}
