"""Model sources of the link checks (G-CONNECT.LINK, TR-CON-025).

The models are the Given of the scenarios TC-CON-041 to 069. The names are those of
`ideas/attribute_connections_sketch.pyoil`, with the values of HR-007. Each check writes
them into a temporary folder of its own.
"""

from pathlib import Path

from tests.helpers.connect_models import translate


def _order(name: str) -> tuple[int, str]:
    """Order of ruff's import sorting: constants, then classes, then the rest."""
    if name.isupper() and len(name) > 1:
        return (0, name)
    return (1, name) if name[0].isupper() else (2, name)


def imports(names: str) -> str:
    """The import line of a model that the checkers read: exactly the names it uses."""
    ordered = sorted((n.strip() for n in names.split(",")), key=_order)
    line = f"from snakeoil import {', '.join(ordered)}\n"
    if len(line) > 89:
        line = "from snakeoil import (\n" + "".join(f"    {n},\n" for n in ordered) + ")\n"
    return line + "\n\n"


MOTOR = (
    "class Motor(Part):\n"
    "    speed: attribute[float]\n"
    "    torque: Param[Out, float]\n\n\n"
)
GEARBOX = (
    "class Gearbox(Part):\n"
    "    input_speed: attribute[float]\n"
    "    input_torque: Param[In, float]\n"
    "    max_torque: attribute[float]\n\n\n"
)
DRIVE_PARTS = MOTOR + GEARBOX
DRIVE_MEMBERS = "    motor: Motor = Motor()\n    gearbox: Gearbox = Gearbox()\n"
DRIVE_NAMES = "In, Out, Param, Part, attribute"


def drive(part: str, lines: str, names: str = "") -> str:
    """The directed drive with a part `part` whose body ends with `lines`."""
    extra = f", {names}" if names else ""
    return (
        imports(DRIVE_NAMES + extra)
        + DRIVE_PARTS
        + f"class {part}(Part):\n"
        + DRIVE_MEMBERS
        + lines
    )


SHAFT_PARTS = (
    'class Power(Attribute):\n    """What the shaft carries."""\n\n\n'
    "class ShaftPort(PortDef):\n    power: Port[Out, Power]\n\n\n"
    "class DrivingMotor(Part):\n    shaft: ShaftPort\n\n\n"
    "class DrivenGearbox(Part):\n    shaft: Conjugate[ShaftPort]\n\n\n"
)
SHAFT_MEMBERS = (
    "    motor: DrivingMotor = DrivingMotor()\n"
    "    gearbox: DrivenGearbox = DrivenGearbox()\n"
)
SHAFT_NAMES = "Attribute, Conjugate, Out, Part, Port, PortDef"


def shaft(part: str, lines: str, names: str = "", before: str = "") -> str:
    """The shaft with a part `part` whose body ends with `lines`."""
    extra = f", {names}" if names else ""
    return (
        imports(SHAFT_NAMES + extra)
        + SHAFT_PARTS
        + before
        + f"class {part}(Part):\n"
        + SHAFT_MEMBERS
        + lines
    )


SPEED_LINK = (
    "class SpeedLink(Connection):\n"
    "    driving: attribute[float]\n"
    "    driven: attribute[float]\n\n\n"
)
SHAFT_DEF = (
    "class Shaft(Interface):\n"
    "    driver: ShaftPort\n"
    "    driven: Conjugate[ShaftPort]\n\n\n"
)

# TC-CON-041: directed attributes, no flow
DIRECTED_ONLY = drive("Drive", "")

# TC-CON-042: a directed attribute in every kind of formula
FORMULAS = (
    imports(f"{DRIVE_NAMES}, Expression, assert_constraint, requirement")
    + DRIVE_PARTS
    + "class Limited(Part):\n"
    + DRIVE_MEMBERS
    + "    shown: attribute[float] = Expression(lambda g: g.motor.torque * 2.0)\n"
    + "    assert_constraint(\n"
    + "        lambda g: g.gearbox.input_torque <= g.gearbox.max_torque\n"
    + "    )\n\n"
    + "    @assert_constraint\n"
    + "    def bounded(self) -> bool:\n"
    + "        return self.gearbox.input_torque <= self.gearbox.max_torque\n\n\n"
    + '@requirement(id="REQ-X-001")\n'
    + "class TorqueLimit:\n"
    + "    subject = Limited\n\n"
    + "    @staticmethod\n"
    + "    def constraint(d: Limited) -> bool:\n"
    + "        return d.gearbox.input_torque <= d.gearbox.max_torque\n"
)

# TC-CON-043: variant 4, a flow from out to in, and a second one after it
DIRECTED = drive(
    "Directed",
    "    torque_flow = flow(motor.torque, gearbox.input_torque)\n"
    "    back = flow(motor.torque, gearbox.input_torque)\n",
    "flow",
)
# The same with the arrow between values: rejected by the type checkers (TR-CON-017)
DIRECTED_ARROW = drive(
    "Directed", "    torque_flow = motor.torque >> gearbox.input_torque\n"
)

# TC-CON-044: variant 5, and a flow with one directed end
UNDIRECTED = drive(
    "Undirected", "    speed_flow = flow(motor.speed, gearbox.input_speed)\n", "flow"
)
HALF = drive("Half", "    half = flow(motor.torque, gearbox.input_speed)\n", "flow")

# TC-CON-045: variant 6
LINKED = drive(
    "Linked", "    speed_link = connect(motor.speed, gearbox.input_speed)\n", "connect"
)

# TC-CON-046: variant 7, and the keywords in the other order
LINKED_BY_TYPE = (
    imports(f"Connection, {DRIVE_NAMES}")
    + DRIVE_PARTS
    + SPEED_LINK
    + "class LinkedByType(Part):\n"
    + DRIVE_MEMBERS
    + "    speed_link = SpeedLink(driving=motor.speed, driven=gearbox.input_speed)\n"
)
LINKED_BY_TYPE_SWAPPED = LINKED_BY_TYPE.replace(
    "SpeedLink(driving=motor.speed, driven=gearbox.input_speed)",
    "SpeedLink(driven=gearbox.input_speed, driving=motor.speed)",
)

# TC-CON-047: variant 8, the same with connect, and the port of an `in` feature
WITH_PORTS = shaft("WithPorts", "    shaft_link = motor.shaft >> gearbox.shaft\n")
WITH_CONNECT = shaft(
    "WithPorts", "    shaft_link = connect(motor.shaft, gearbox.shaft)\n", "connect"
)
IN_PORTS = (
    imports("Attribute, Conjugate, In, Part, Port, PortDef")
    + 'class Power(Attribute):\n    """What the shaft carries."""\n\n\n'
    + "class ShaftPort(PortDef):\n    power: Port[In, Power]\n\n\n"
    + "class DrivingMotor(Part):\n    shaft: Conjugate[ShaftPort]\n\n\n"
    + "class DrivenGearbox(Part):\n    shaft: ShaftPort\n\n\n"
    + "class WithPorts(Part):\n"
    + SHAFT_MEMBERS
    + "    shaft_link = motor.shaft >> gearbox.shaft\n"
)

# TC-CON-048: variant 9
WITH_DEFINITION = shaft(
    "WithDefinition",
    "    shaft_link = Shaft(driver=motor.shaft, driven=gearbox.shaft)\n",
    "Interface",
    SHAFT_DEF,
)

# The models of TC-CON-041 to 048 that run and pass the checkers (TC-CON-050, 051)
RUNNABLE = {
    "directed_only": DIRECTED_ONLY,
    "formulas": FORMULAS,
    "directed": DIRECTED,
    "undirected": UNDIRECTED,
    "half": HALF,
    "linked": LINKED,
    "linked_by_type": LINKED_BY_TYPE,
    "with_ports": WITH_PORTS,
    "in_ports": IN_PORTS,
    "with_definition": WITH_DEFINITION,
}

# TC-CON-049: every end by its class, the members without a value
BY_CLASS = {
    "directed": (
        DIRECTED,
        "flow(Motor.torque, Gearbox.input_torque)",
    ),
    "linked": (LINKED, "connect(Motor.speed, Gearbox.input_speed)"),
    "linked_by_type": (
        LINKED_BY_TYPE,
        "SpeedLink(driving=Motor.speed, driven=Gearbox.input_speed)",
    ),
    "with_ports": (WITH_PORTS, "DrivingMotor.shaft >> DrivenGearbox.shaft"),
    "with_definition": (
        WITH_DEFINITION,
        "Shaft(driver=DrivingMotor.shaft, driven=DrivenGearbox.shaft)",
    ),
}
BY_MEMBER_CALLS = {
    "directed": "flow(motor.torque, gearbox.input_torque)",
    "linked": "connect(motor.speed, gearbox.input_speed)",
    "linked_by_type": "SpeedLink(driving=motor.speed, driven=gearbox.input_speed)",
    "with_ports": "motor.shaft >> gearbox.shaft",
    "with_definition": "Shaft(driver=motor.shaft, driven=gearbox.shaft)",
}
MEMBER_VALUES = (
    " = Motor()",
    " = Gearbox()",
    " = DrivingMotor()",
    " = DrivenGearbox()",
)


def by_class(name: str) -> str:
    """The model `name` of BY_CLASS with every end by its class and no member values."""
    source, call = BY_CLASS[name]
    source = source.replace(BY_MEMBER_CALLS[name], call)
    for value in MEMBER_VALUES:
        source = source.replace(value, "")
    return source


def block(text: str, head: str) -> list[str]:
    """The stripped lines of the block whose first line is `head`, up to its `}`."""
    lines = [line.strip() for line in text.splitlines()]
    start = lines.index(head)
    return lines[start : lines.index("}", start) + 1]


def statements(text: str, part: str, first_word: str) -> list[str]:
    """The stripped lines of `part def part` that start with `first_word`."""
    return [
        line
        for line in block(text, f"part def {part} {{")
        if line.split(" ", 1)[0] == first_word
    ]


def clean_text(folder: Path, source: str, name: str = "model") -> str:
    """The text of a model that translates with exit code 0 and no message."""
    result = translate(folder, source, name)
    assert (result.code, result.err) == (0, ""), result.err
    assert result.text is not None
    return result.text
