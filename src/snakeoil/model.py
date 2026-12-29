# SPDX-License-Identifier: MPL-2.0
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
    doc: list[str] = field(default_factory=list)


@dataclass
class AttributeDef:
    """An attribute of a part with its type and optional literal default."""

    name: str
    type: str
    default: int | float | str | bool | None
    line: int
    bound: tuple[str, str] | None = None  # IF-002 v11: (member name, attribute name)
    formula: "Expr | None" = None  # IF-002 v12: `Expression(lambda g: ...)`
    replaces: list[str] = field(default_factory=list)  # IF-002 v14: general types


@dataclass
class PartUsage:
    """A member typed by a part of the model.

    IF-002 v5: `reference` for `Ref[P]`; `lower` and `upper` are the multiplicity (1 and 1:
    none written, `upper` None: unbounded); `subsets` and `redefines` name a member as written.
    """

    name: str
    type: str
    line: int
    reference: bool = False
    lower: int = 1
    upper: int | None = 1
    subsets: str | None = None
    redefines: str | None = None
    replaces: list[str] = field(default_factory=list)  # IF-002 v14


@dataclass
class PortDecl:
    """A declarative port: Port[direction, type]; direction is "in" or "out"."""

    name: str
    direction: str
    type: str
    line: int
    replaces: list[str] = field(default_factory=list)  # IF-002 v14


@dataclass
class SignaturePort:
    """A signature port: parameters are inputs, the return type is the output."""

    name: str
    inputs: list[tuple[str, str]]
    output: str | None
    line: int
    replaces: list[str] = field(default_factory=list)  # IF-002 v14


@dataclass
class AttributeType:
    """An attribute definition: `class Light(Attribute)` (IF-002 v2); its members are v5."""

    name: str
    line: int
    members: list[AttributeDef] = field(default_factory=list)
    doc: list[str] = field(default_factory=list)  # IF-002 v6
    visibility: str | None = None  # IF-002 v6: "private", "public" or None


@dataclass
class PortDefinition:
    """A port definition: `class LightPort(PortDef)`; the features are its Port members."""

    name: str
    features: list[PortDecl]
    line: int
    doc: list[str] = field(default_factory=list)  # IF-002 v6
    visibility: str | None = None  # IF-002 v6


@dataclass
class PortUsage:
    """A member typed by a port definition of the model; conjugated for `Conjugate[P]`."""

    name: str
    type: str
    conjugated: bool
    line: int
    replaces: list[str] = field(default_factory=list)  # IF-002 v14


@dataclass
class Interface:
    """An interface: `connect(A.p, B.q)`; an end is (nested part or part member name, port).

    `perform` is (action usage name, flow name) for `perform=u.f` (IF-002 v3).
    """

    name: str
    ends: tuple[tuple[str, str], tuple[str, str]]
    line: int
    perform: tuple[str, str] | None = None


@dataclass
class Binding:
    """A binding: `bind(a, b)`; an end is (member name or None, name) (IF-002 v11).

    The member name is None for an own port of the part. A binding has no name.
    """

    ends: tuple[tuple[str | None, str], tuple[str | None, str]]
    line: int


@dataclass
class ActionParam:
    """A parameter of an action; `type` is None for a bare `In` or `Out` (IF-002 v3)."""

    name: str
    direction: str
    type: str | None
    line: int


@dataclass
class ActionFlow:
    """A succession flow `x = flow(A.p, B.q)`; an end is (nested action, parameter)."""

    name: str
    ends: tuple[tuple[str, str], tuple[str, str]]
    line: int


@dataclass
class NestedAction:
    """An action usage with its own members: a class nested in an action class."""

    name: str
    line: int
    members: list["ActionMember"] = field(default_factory=list)
    doc: list[str] = field(default_factory=list)


ActionMember = ActionParam | ActionFlow | NestedAction


@dataclass
class ActionDef:
    """An action definition: a module-level class derived from Action (IF-002 v3)."""

    name: str
    line: int
    members: list[ActionMember] = field(default_factory=list)
    doc: list[str] = field(default_factory=list)


@dataclass
class ActionUsage:
    """A module-level `x = X()` with X an action definition (IF-002 v3)."""

    name: str
    type: str
    line: int


@dataclass
class PerformBinding:
    """A binding of an action parameter to a feature of a port of the same part."""

    name: str
    direction: str
    port: str
    feature: str


@dataclass
class Perform:
    """`perform(u.A, p=port.f)` in a part: usage, nested action, bindings (IF-002 v3)."""

    usage: str
    action: str
    bindings: list[PerformBinding]
    line: int


@dataclass
class NestedPart:
    """A part usage with its own members: a class nested in a part class."""

    name: str
    line: int
    members: list["Member"] = field(default_factory=list)
    doc: list[str] = field(default_factory=list)


@dataclass
class AssertConstraint:
    """A relation that holds for every such part: `assert_constraint(...)` (IF-002 v12)."""

    name: str | None
    formula: "Expr"
    line: int
    doc: list[str] = field(default_factory=list)  # IF-002 v13


Member = (
    AttributeDef
    | PartUsage
    | PortDecl
    | SignaturePort
    | PortUsage
    | NestedPart
    | Interface
    | Perform
    | Binding
    | AssertConstraint
)


Replacing = AttributeDef | PartUsage | PortUsage | PortDecl | SignaturePort
"""The members that can replace an inherited one (IF-002 v14)."""


@dataclass
class PartDef:
    """A part with its members in source order."""

    name: str
    line: int
    members: list[Member] = field(default_factory=list)
    abstract: bool = False
    general_types: list[str] = field(default_factory=list)
    doc: list[str] = field(default_factory=list)  # IF-002 v6
    visibility: str | None = None  # IF-002 v6


@dataclass
class StateAction:
    """An entry or exit action of a state: `@on_entry def reset_score(g): ...` (IF-002 v4)."""

    name: str
    kind: str  # "entry" or "exit"
    body: str  # the statements of the body, unparsed, joined with "; "
    line: int


@dataclass
class StateDef:
    """A state: a class derived from State, nested in a machine (IF-002 v4)."""

    name: str
    initial: bool
    actions: list[StateAction]
    line: int
    doc: list[str] = field(default_factory=list)


@dataclass
class TransitionDef:
    """A transition: a method under `@transition(Source, Target)` (IF-002 v4)."""

    name: str
    source: str
    target: str
    guard: "Expr | None"
    trigger: "Expr | None"
    line: int


@dataclass
class StateMachineDef:
    """A state machine: a class derived from StateMachine (IF-002 v4)."""

    name: str
    subject: str
    states: list[StateDef]
    transitions: list[TransitionDef]
    line: int
    doc: list[str] = field(default_factory=list)


@dataclass
class ImportDecl:
    """An import of a library member: `from snakeoil.lib.isq import TorqueValue` (IF-002 v6)."""

    package: str
    name: str
    line: int
    public: bool = False


@dataclass
class AliasDecl:
    """An alias: `Car = Automobile`; its documentation and comments make its body (IF-002 v6)."""

    name: str
    target: str
    line: int
    doc: list[str] = field(default_factory=list)
    comments: list[list[str]] = field(default_factory=list)


@dataclass
class CommentDecl:
    """A comment of the package, named or about an element of the model (IF-002 v6)."""

    text: list[str]
    line: int
    name: str | None = None
    about: str | None = None


@dataclass
class RequirementDecl:
    """A requirement definition without constraint: `class R(Requirement)` (IF-002 v8)."""

    name: str
    line: int
    doc: list[str] = field(default_factory=list)


@dataclass
class DerivationEnd:
    """An end of a derivation definition: `r1: Original[R]` or `r1_1: Derived[R]` (IF-002 v8)."""

    name: str
    kind: str  # "original" or "derived"
    type: str
    line: int


@dataclass
class DerivationDef:
    """A derivation definition: a class derived from Derivation (IF-002 v8)."""

    name: str
    ends: list[DerivationEnd]
    line: int
    doc: list[str] = field(default_factory=list)


@dataclass
class UsageDecl:
    """A module-level part usage with nested usages: `x = T(a=A())` (IF-002 v8)."""

    name: str
    type: str
    line: int
    usages: list["UsageDecl"] = field(default_factory=list)


@dataclass
class ContextRef:
    """A reference to a module-level usage in a context: `x = ref(x)` (IF-002 v8)."""

    name: str
    line: int


@dataclass
class SatisfyDecl:
    """A satisfy declaration in a context: `r = satisfy(R, by="a.b")` (IF-002 v8)."""

    name: str
    requirement: str
    path: list[str]
    line: int


@dataclass
class DerivationUse:
    """A derivation connection in a context: `D(a=x, b=y)` or `d = D(...)` (IF-002 v8)."""

    definition: str
    bindings: list[tuple[str, str]]
    line: int
    name: str | None = None


ContextMember = ContextRef | SatisfyDecl | DerivationUse | Member


@dataclass
class UsageContext:
    """A part usage without a type: a class marked `@usage` (IF-002 v9)."""

    name: str
    line: int
    members: list[ContextMember]
    doc: list[str] = field(default_factory=list)


@dataclass
class StructureModel:
    """The structure of one model file."""

    module: str
    unit_types: list[UnitType] = field(default_factory=list)
    parts: list[PartDef] = field(default_factory=list)
    attribute_types: list[AttributeType] = field(default_factory=list)  # IF-002 v2
    port_defs: list[PortDefinition] = field(default_factory=list)  # IF-002 v2
    action_defs: list[ActionDef] = field(default_factory=list)  # IF-002 v3
    action_usages: list[ActionUsage] = field(default_factory=list)  # IF-002 v3
    state_machines: list[StateMachineDef] = field(default_factory=list)  # IF-002 v4
    doc: list[str] = field(default_factory=list)  # IF-002 v6
    imports: list[ImportDecl] = field(default_factory=list)  # IF-002 v6
    aliases: list[AliasDecl] = field(default_factory=list)  # IF-002 v6
    comments: list[CommentDecl] = field(default_factory=list)  # IF-002 v6
    requirement_defs: list[RequirementDecl] = field(default_factory=list)  # IF-002 v8
    derivation_defs: list[DerivationDef] = field(default_factory=list)  # IF-002 v8
    usages: list[UsageDecl] = field(default_factory=list)  # IF-002 v8
    contexts: list[UsageContext] = field(default_factory=list)  # IF-002 v8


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


@dataclass
class Cond:
    """`then if condition else otherwise`."""

    condition: "Expr"
    then: "Expr"
    otherwise: "Expr"


@dataclass
class ValueRef:
    """`self.<name>`: a value of the requirement."""

    name: str


Expr = Const | Path | Compare | BoolOp | Not | BinOp | Neg | Implies | Cond | ValueRef


@dataclass
class Condition:
    """One demand of a constraint (one `assert`)."""

    expr: Expr
    always: bool
    line: int


@dataclass
class RequirementValue:
    """A value of a requirement."""

    name: str
    value: Const
    line: int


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
    conditions: list[Condition] = field(default_factory=list)
    values: list[RequirementValue] = field(default_factory=list)
    base: str | None = None


@dataclass
class RequirementModel:
    """The requirements of one model file."""

    requirements: list[RequirementDef] = field(default_factory=list)
