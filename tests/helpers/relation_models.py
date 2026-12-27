"""Models of the related values (A-88), the Given of the scenarios TC-CON-031 to 038.

The expected lines are written by hand from the requirement texts and the SysML v2
forms, never taken from the translator (TR-CON-012).
"""


def imports(names: str) -> str:
    """The import line of a model: exactly the names it uses."""
    return f"from snakeoil import {names}\n\n\n"


NAMES = "Expression, Part, assert_constraint, attribute"

PARTS = (
    "class Motor(Part):\n    speed: attribute[float]\n\n\n"
    "class Gearbox(Part):\n    input_speed: attribute[float]\n\n\n"
)

# TC-CON-031: the example of the amendment
GEARED = (
    imports(NAMES)
    + PARTS
    + "class Geared(Part):\n"
    + "    motor: Motor\n"
    + "    gearbox: Gearbox\n"
    + "    ratio: attribute[float]\n"
    + "    chassis: attribute[float]\n"
    + "    total: attribute[float] = Expression(\n"
    + "        lambda g: g.chassis + g.motor.speed\n"
    + "    )\n\n"
    + "    geared = assert_constraint(\n"
    + "        lambda g: g.gearbox.input_speed == g.ratio * g.motor.speed\n"
    + "    )\n"
    + "    assert_constraint(lambda g: g.ratio > 0.0)\n\n"
    + "    @assert_constraint\n"
    + "    def limited(self) -> bool:\n"
    + "        if self.ratio > 1.0:\n"
    + "            assert self.motor.speed < 10.0\n"
    + "        return True\n"
)

GEARED_BLOCK = [
    "    part def Geared {",
    "        part motor : Motor;",
    "        part gearbox : Gearbox;",
    "        attribute ratio : Real;",
    "        attribute chassis : Real;",
    "        attribute total : Real = chassis + motor.speed;",
    "        assert constraint geared { gearbox.input_speed == ratio * motor.speed }",
    "        assert constraint { ratio > 0.0 }",
    "        assert constraint limited { ratio > 1.0 implies motor.speed < 10.0 }",
    "    }",
]

# TC-CON-032: members of a general class and of an inherited part
INHERITED = (
    imports(NAMES)
    + "class Engine(Part):\n    speed: attribute[float]\n\n\n"
    + "class G(Part):\n    mass: attribute[float]\n    engine: Engine\n\n\n"
    + "class A(G):\n"
    + "    total: attribute[float] = Expression(\n"
    + "        lambda a: a.mass + a.engine.speed\n"
    + "    )\n"
    + "    assert_constraint(lambda a: a.total > a.mass)\n"
)

INHERITED_LINES = [
    "        attribute total : Real = mass + engine.speed;",
    "        assert constraint { total > mass }",
]


def one_relation(formula: str) -> str:
    """A part with a port and one asserted relation on the given formula."""
    return (
        imports("Out, Part, Port, PortDef, assert_constraint, attribute")
        + "class P(PortDef):\n    signal: Port[Out, float]\n\n\n"
        + "class Motor(Part):\n    speed: attribute[float]\n\n\n"
        + "class Box(Part):\n"
        + "    motor: Motor\n"
        + "    port: P\n"
        + "    speed: attribute[float]\n"
        + "    label: attribute[str]\n"
        + f"    assert_constraint(lambda g: {formula})\n"
    )


def one_formula(declaration: str) -> str:
    """A part with a speed, a label and one attribute declared from a formula."""
    return (
        imports("Expression, Part, attribute")
        + "class Box(Part):\n"
        + "    speed: attribute[float]\n"
        + "    label: attribute[str]\n"
        + f"    {declaration}\n"
    )


# TC-CON-037: building code that the overlay runs
BUILT = """from snakeoil import Expression, Part, assert_constraint, attribute


class Motor(Part):
    speed: attribute[float]


def make():
    class Box(Part):
        motor: Motor
        {call}

    globals()["Box"] = Box


make()
"""

BUILT_CALLS = {
    "assert_constraint": "assert_constraint(lambda g: g.motor.speed > 0.0)",
    "Expression": "total: attribute[float] = Expression(lambda g: g.motor.speed)",
}

# TC-CON-038: the statements `vehicle1` and `vehicle2` of `Derivation Constraints`
OMG = (
    imports(NAMES)
    + "class Engine(Part):\n    mass: attribute[float]\n\n\n"
    + "class Transmission(Part):\n    mass: attribute[float]\n\n\n"
    + "class Vehicle(Part):\n"
    + "    chassisMass: attribute[float]\n"
    + "    engine: Engine\n"
    + "    transmission: Transmission\n\n\n"
    + "class Vehicle1(Vehicle):\n"
    + "    totalMass: attribute[float]\n"
    + "    assert_constraint(\n"
    + "        lambda v: v.totalMass\n"
    + "        == v.chassisMass + v.engine.mass + v.transmission.mass\n"
    + "    )\n\n\n"
    + "class Vehicle2(Vehicle):\n"
    + "    totalMass: attribute[float] = Expression(\n"
    + "        lambda v: v.chassisMass + v.engine.mass + v.transmission.mass\n"
    + "    )\n"
)

# The two statements as they stand in the original
OMG_ORIGINALS = [
    "assert constraint {totalMass == chassisMass + engine.mass + transmission.mass}",
    "attribute totalMass : MassValue = chassisMass + engine.mass + transmission.mass;",
]

OMG_LINES = [
    "assert constraint { totalMass == chassisMass + engine.mass + transmission.mass }",
    "attribute totalMass : Real = chassisMass + engine.mass + transmission.mass;",
]
