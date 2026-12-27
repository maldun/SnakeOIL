"""Models of the members declared again (A-92), the Given of TC-STR-048 to TC-DGN-055.

The expected lines are written by hand from the requirement texts and the SysML v2
forms, never taken from the translator. The pilot accepts today's text too, with a
warning, so the pilot checks count the warnings (TR-RDF-001).
"""


def imports(names: str) -> str:
    """The import line of a model: exactly the names it uses."""
    return f"from snakeoil import {names}\n\n\n"


PORTS = (
    "class P(PortDef):\n    signal: Port[Out, float]\n\n\n"
    "class Q(PortDef):\n    other: Port[Out, float]\n\n\n"
)
ENGINES = (
    "class Engine(Part): ...\n\n\n"
    "class V8(Engine): ...\n\n\n"
    "class Banana(Part): ...\n\n\n"
)

# TC-STR-048: an attribute, a part and a port declared again
FITTING = (
    imports("Conjugate, Out, Part, Port, PortDef, attribute")
    + PORTS
    + ENGINES
    + "class G(Part):\n"
    + "    power: attribute[int] = 60\n"
    + "    engine: Engine\n"
    + "    plug: P\n\n\n"
    + "class L(G):\n"
    + "    power: attribute[int] = 40\n"
    + "    engine: V8\n"
    + "    plug: Conjugate[P]\n"
)

FITTING_LINES = [
    "        attribute :>> power : Integer default = 40;",
    "        part :>> engine : V8;",
    "        port :>> plug : ~P;",
]

# TC-STR-049: one name from two general classes
TWO = (
    imports("Part, attribute")
    + "class A(Part):\n    m: attribute[float] = 1.0\n\n\n"
    + "class B(Part):\n    m: attribute[float] = 2.0\n\n\n"
    + "class L(A, B):\n    m: attribute[float] = 3.0\n"
)

TWO_LINE = "        attribute :>> A::m, B::m : Real default = 3.0;"

# TC-STR-050: the subclass is in a file of its own
BASE_FILE = (
    imports("Part, attribute")
    + "class Motor(Part):\n    speed: attribute[float]\n\n\n"
    + "class Lamp(Part):\n"
    + "    power: attribute[int] = 60\n"
    + "    motor: Motor = Motor()\n"
    + "    shown: attribute[float] = motor.speed\n"
)

SUB_FILE = (
    "from base import Lamp\n"
    + imports("attribute")
    + "class Bright(Lamp):\n    power: attribute[int] = 100\n"
)


def pair(general: str, special: str, before: str = "") -> str:
    """A general class `G` with one member and a class `L(G)` with another."""
    return (
        imports("Out, Part, Port, PortDef, attribute")
        + PORTS
        + ENGINES
        + before
        + f"class G(Part):\n    {general}\n\n\n"
        + f"class L(G):\n    {special}\n"
    )


# TC-DGN-052: another kind
OTHER_KIND = pair("x: attribute[float]", "x: P")

# TC-DGN-053: (name of the model, general member, new member, the two types)
MISFITS = [
    ("part", "x: Engine", "x: Banana", "Engine", "Banana"),
    ("value", "x: attribute[float]", "x: attribute[str]", "float", "str"),
    ("port", "x: P", "x: Q", "P", "Q"),
]
FITTING_INT = pair("x: attribute[float]", "x: attribute[int]")

# TC-DGN-054: a bound end and a formula are replaced
BOUND = pair(
    "motor: Motor = Motor()\n    x: attribute[float] = motor.speed",
    "x: attribute[float] = 1.0",
    before="class Motor(Part):\n    speed: attribute[float]\n\n\n",
)

FORMULA = (
    imports("Expression, Part, attribute")
    + "class G(Part):\n"
    + "    a: attribute[float]\n"
    + "    x: attribute[float] = Expression(lambda g: g.a + g.a)\n\n\n"
    + "class L(G):\n"
    + "    x: attribute[float] = 1.0\n"
)

# TC-DGN-055: two relations of one name
RELATIONS = (
    imports("Part, assert_constraint, attribute")
    + "class G(Part):\n"
    + "    x: attribute[float]\n"
    + "    positive = assert_constraint(lambda g: g.x > 0.0)\n\n\n"
    + "class L(G):\n"
    + "    positive = assert_constraint(lambda g: g.x > 1.0)\n"
)
