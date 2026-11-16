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


@dataclass
class Const:
    """A literal in a constraint."""

    value: int | float | str | bool


@dataclass
class Path:
    """An attribute path from the parameter: `t.sensor.limit` is ["sensor", "limit"]."""

    names: list[str]


@dataclass
class Compare:
    """A comparison: op is one of <, <=, ==, !=, >=, >."""

    op: str
    left: "Expr"
    right: "Expr"


@dataclass
class BoolOp:
    """And or or of two or more operands."""

    op: str
    operands: list["Expr"]


@dataclass
class Not:
    """The negation of a boolean expression."""

    operand: "Expr"


@dataclass
class BinOp:
    """An arithmetic operation: op is one of +, -, * and /."""

    op: str
    left: "Expr"
    right: "Expr"


@dataclass
class Neg:
    """The negation of a number."""

    operand: "Expr"


@dataclass
class Implies:
    """The implication of the consequent by the antecedent."""

    antecedent: "Expr"
    consequent: "Expr"


Expr = Const | Path | Compare | BoolOp | Not | BinOp | Neg | Implies


@dataclass
class RequirementDef:
    """A requirement: id, name, prose, subject part and constraint (IF-006)."""

    id: str
    name: str
    prose: str | None
    subject: str
    parameter: str
    constraint: Expr | None
    always: bool
    line: int


@dataclass
class RequirementModel:
    """The requirements of one model file."""

    requirements: list[RequirementDef] = field(default_factory=list)
