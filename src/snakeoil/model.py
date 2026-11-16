"""The structure model: what the reader hands to the writer (IF-002).

Data only. The contract is described in contracts/IF-002-structure-model.md.
"""

from dataclasses import dataclass, field


@dataclass
class UnitType:
    """A named type derived from int, float, bool or str."""

    name: str
    base: str
    line: int


@dataclass
class AttributeDef:
    """An attribute of a part with its type and optional literal default."""

    name: str
    type: str
    default: int | float | str | bool | None
    line: int


@dataclass
class PartUsage:
    """A member typed by a part of the model."""

    name: str
    type: str
    line: int


@dataclass
class PortDecl:
    """A declarative port: Port[direction, type]; direction is "in" or "out"."""

    name: str
    direction: str
    type: str
    line: int


@dataclass
class SignaturePort:
    """A signature port: parameters are inputs, the return type is the output."""

    name: str
    inputs: list[tuple[str, str]]
    output: str | None
    line: int


Member = AttributeDef | PartUsage | PortDecl | SignaturePort


@dataclass
class PartDef:
    """A part with its members in source order."""

    name: str
    line: int
    members: list[Member] = field(default_factory=list)


@dataclass
class StructureModel:
    """The structure of one model file."""

    module: str
    unit_types: list[UnitType] = field(default_factory=list)
    parts: list[PartDef] = field(default_factory=list)
