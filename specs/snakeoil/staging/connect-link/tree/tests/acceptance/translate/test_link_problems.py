"""Checks of the faults of flows and links (G-CONNECT.LINK, stage 1).

Each fault has a model of its own whose corrected form translates without a message
(TR-CON-020); lines and names are taken from the source of the check (TR-CON-015).
"""

import re
from pathlib import Path

import pytest

from tests.helpers.connect_models import line_of, only_error, problems, translate
from tests.helpers.link_models import (
    DIRECTED,
    LINKED,
    LINKED_BY_TYPE,
    SHAFT_DEF,
    SPEED_LINK,
    WITH_DEFINITION,
    WITH_PORTS,
    block,
    clean_text,
    drive,
    imports,
    shaft,
)


def error_at(folder: Path, source: str, snippet: str) -> str:
    """The message of the only error, at the line of the snippet."""
    return only_error(folder, source, line_of(source, snippet))


def names(message: str, *words: str) -> None:
    """Every word stands in the message."""
    for word in words:
        assert re.search(rf"(?<![\w.]){re.escape(word)}(?![\w])", message), (
            word,
            message,
        )


@pytest.mark.req("REQ-DGN-056")
@pytest.mark.parametrize(
    ("ends", "wrong"),
    [
        ("gearbox.input_torque, motor.torque", "in"),
        ("motor.torque, motor.torque", "out"),
        ("gearbox.input_torque, gearbox.input_torque", "in"),
    ],
    ids=["in to out", "out to out", "in to in"],
)
def test_tc_con_055_a_flow_against_the_directions(
    tmp_path: Path, ends: str, wrong: str
) -> None:
    """TC-CON-055: a flow from an in or to an out attribute stops the run.

    Example: `flow(gearbox.input_torque, motor.torque)`.
    """
    # Given the corrected model translates
    clean_text(tmp_path / "ok", DIRECTED)

    # And the flow against the directions
    source = drive("Directed", f"    bad = flow({ends})\n", "flow")

    # When it is translated / Then one error at its line naming both ends and a direction
    message = error_at(tmp_path / "bad", source, "bad = flow(")
    names(message, *ends.split(", "), wrong)


@pytest.mark.req("REQ-DGN-058")
@pytest.mark.req("REQ-SRD-145")
@pytest.mark.parametrize(
    ("lines", "ends"),
    [
        ("    bad = gearbox.shaft >> motor.shaft\n", ("gearbox.shaft", "motor.shaft")),
        (
            (
                "    other: DrivingMotor = DrivingMotor()\n"
                "    bad = motor.shaft >> other.shaft\n"
            ),
            ("motor.shaft", "other.shaft"),
        ),
    ],
    ids=["receiving to sending", "sending to sending"],
)
def test_tc_con_056_an_arrow_against_the_directions(
    tmp_path: Path, lines: str, ends: tuple[str, str]
) -> None:
    """TC-CON-056: the arrow from a receiving port, or to a sending one, stops the run.

    Example: `gearbox.shaft >> motor.shaft`.
    """
    # Given the corrected model translates
    clean_text(tmp_path / "ok", WITH_PORTS)

    # When the reversed arrow is translated
    source = shaft("WithPorts", lines)

    # Then one error at its line naming both ends
    names(error_at(tmp_path / "bad", source, "bad = "), *ends)


BOTH = (
    imports("Conjugate, In, Out, Part, Port, PortDef")
    + "class Both(PortDef):\n    take: Port[In, float]\n    give: Port[Out, float]\n\n\n"
    + "class A(Part):\n    port: Both\n\n\n"
    + "class B(Part):\n    port: Conjugate[Both]\n\n\n"
    + "class Whole(Part):\n    a: A = A()\n    b: B = B()\n"
    + "    bad = a.port >> b.port\n"
)
EMPTY = (
    imports("Conjugate, Part, PortDef")
    + 'class Empty(PortDef):\n    """Carries nothing that has a direction."""\n\n\n'
    + "class A(Part):\n    port: Empty\n\n\n"
    + "class B(Part):\n    port: Conjugate[Empty]\n\n\n"
    + "class Whole(Part):\n    a: A = A()\n    b: B = B()\n"
    + "    bad = a.port >> b.port\n"
)


@pytest.mark.req("REQ-DGN-059")
@pytest.mark.req("REQ-SRD-145")
@pytest.mark.parametrize("source", [BOTH, EMPTY], ids=["both", "none"])
def test_tc_con_057_an_arrow_at_a_port_of_both_or_no_direction(
    tmp_path: Path, source: str
) -> None:
    """TC-CON-057: the error shows `connect(a.port, b.port)`, which claims no direction.

    Example: a port definition with an in and an out feature.
    """
    # Given the corrected model with connect translates
    clean_text(
        tmp_path / "ok",
        source.replace("a.port >> b.port", "connect(a.port, b.port)").replace(
            "from snakeoil import ", "from snakeoil import connect, "
        ),
    )

    # When the arrow is translated / Then one error naming the end and showing connect
    message = error_at(tmp_path / "bad", source, "bad = ")
    names(message, "a.port")
    assert "connect(a.port, b.port)" in message, message


@pytest.mark.req("REQ-DGN-060")
def test_tc_con_058_an_arrow_between_values(tmp_path: Path) -> None:
    """TC-CON-058: the arrow between values stops the run and shows `flow(...)`.

    Example: `motor.torque >> gearbox.input_torque`.
    """
    # Given the corrected model translates
    clean_text(tmp_path / "ok", DIRECTED)

    # When the arrow between values is translated
    source = drive(
        "Directed", "    torque_flow = motor.torque >> gearbox.input_torque\n"
    )
    message = error_at(tmp_path / "values", source, "torque_flow = ")

    # Then the error names the end and shows the flow
    names(message, "motor.torque")
    assert "flow(motor.torque, gearbox.input_torque)" in message, message


@pytest.mark.req("REQ-DGN-060")
def test_tc_con_058_an_arrow_from_a_value_to_a_port(tmp_path: Path) -> None:
    """TC-CON-058: a value as the first end of an arrow to a port stops the run.

    Example: `motor.speed >> gearbox.shaft`.
    """
    # Given a gearbox with a value and a port
    source = (
        imports("Attribute, Conjugate, Out, Part, Port, PortDef, attribute")
        + 'class Power(Attribute):\n    """What the shaft carries."""\n\n\n'
        + "class ShaftPort(PortDef):\n    power: Port[Out, Power]\n\n\n"
        + "class Motor(Part):\n    speed: attribute[float]\n\n\n"
        + "class Gearbox(Part):\n    shaft: Conjugate[ShaftPort]\n\n\n"
        + "class Whole(Part):\n"
        + "    motor: Motor = Motor()\n    gearbox: Gearbox = Gearbox()\n"
        + "    x = motor.speed >> gearbox.shaft\n"
    )

    # When it is translated / Then one error naming the end that is no port
    names(error_at(tmp_path, source, "x = "), "motor.speed")


@pytest.mark.req("REQ-DGN-061")
@pytest.mark.parametrize(
    ("source", "good", "bad", "ends"),
    [
        (
            LINKED_BY_TYPE,
            "driving=motor",
            "drivin=motor",
            ("drivin", "driving", "driven"),
        ),
        (WITH_DEFINITION, "driver=motor", "drive=motor", ("drive", "driver", "driven")),
    ],
    ids=["connection", "interface"],
)
def test_tc_con_059_an_unknown_end_of_a_kind(
    tmp_path: Path, source: str, good: str, bad: str, ends: tuple[str, ...]
) -> None:
    """TC-CON-059: a keyword that is no end is named with the ends of the definition.

    Example: `SpeedLink(drivin=motor.speed, driven=gearbox.input_speed)`.
    """
    # Given the corrected model translates
    clean_text(tmp_path / "ok", source)

    # When a keyword is misspelt / Then one error naming it and both ends
    wrong = source.replace(good, bad)
    names(
        error_at(
            tmp_path / "bad",
            wrong,
            "shaft_link = " if "Shaft(" in wrong else "speed_link = ",
        ),
        *ends,
    )


@pytest.mark.req("REQ-DGN-062")
@pytest.mark.parametrize(
    ("call", "end"),
    [
        ("SpeedLink(driving=motor.speed)", "driven"),
        ("SpeedLink(driving=motor.speed, driving=gearbox.input_speed)", "driving"),
        ("SpeedLink(motor.speed, driven=gearbox.input_speed)", "driving"),
    ],
    ids=["left out", "twice", "no keyword"],
)
def test_tc_con_060_an_end_left_out_twice_or_without_a_keyword(
    tmp_path: Path, call: str, end: str
) -> None:
    """TC-CON-060: the error names the end concerned.

    Example: `SpeedLink(driving=motor.speed)` leaves out `driven`.
    """
    # Given the corrected model translates
    clean_text(tmp_path / "ok", LINKED_BY_TYPE)

    # When the call is wrong / Then one error at its line naming the end
    source = LINKED_BY_TYPE.replace(
        "SpeedLink(driving=motor.speed, driven=gearbox.input_speed)", call
    )
    names(error_at(tmp_path / "bad", source, "speed_link = "), end)


PANEL = (
    "class Panel(Part):\n"
    "    label: attribute[str]\n"
    "    count: attribute[int]\n"
    "    level: Param[In, float]\n"
    "    reading: attribute[float]\n\n\n"
)


def panel(lines: str, names_: str) -> str:
    return (
        imports(f"In, Param, Part, attribute, {names_}")
        + PANEL
        + "class Desk(Part):\n    panel: Panel = Panel()\n"
        + lines
    )


@pytest.mark.req("REQ-DGN-063")
@pytest.mark.parametrize(
    ("lines", "word"),
    [
        ("    bad = flow(panel.label, panel.level)\n", "flow"),
        ("    bad = connect(panel.label, panel.reading)\n", "connect"),
    ],
    ids=["flow", "connect"],
)
def test_tc_con_061_types_of_a_flow_or_connection_that_do_not_fit(
    tmp_path: Path, lines: str, word: str
) -> None:
    """TC-CON-061: a `str` and a `float` end stop the run; `int` with `float` does not.

    Example: `flow(panel.label, panel.level)`.
    """
    # Given the contrast of related types translates (REQ-DGN-035: int fits float)
    clean_text(
        tmp_path / "ok",
        panel("    good = connect(panel.count, panel.reading)\n", "connect"),
    )

    # When the unrelated types are translated / Then one error naming both
    message = error_at(tmp_path / "bad", panel(lines, word), "bad = ")
    names(message, "str", "float")


OTHER = "class OtherPort(PortDef):\n    signal: Port[Out, float]\n\n\n"


@pytest.mark.req("REQ-DGN-064")
@pytest.mark.parametrize(
    ("source", "snippet", "words"),
    [
        (
            imports("Connection, Part, attribute")
            + "class Panel(Part):\n    label: attribute[str]\n    reading: attribute[float]\n\n\n"
            + SPEED_LINK
            + "class Desk(Part):\n    panel: Panel = Panel()\n"
            + "    bad = SpeedLink(driving=panel.label, driven=panel.reading)\n",
            "bad = ",
            ("driving", "str", "float"),
        ),
        (
            shaft(
                "WithDefinition",
                "    other: Other = Other()\n"
                "    bad = Shaft(driver=motor.shaft, driven=other.pipe)\n",
                "Interface",
                OTHER
                + "class Other(Part):\n    pipe: Conjugate[OtherPort]\n\n\n"
                + SHAFT_DEF,
            ),
            "bad = ",
            ("driven", "ShaftPort", "OtherPort"),
        ),
        (
            shaft(
                "WithDefinition",
                "    second: DrivingMotor = DrivingMotor()\n"
                "    bad = Shaft(driver=motor.shaft, driven=second.shaft)\n",
                "Interface",
                SHAFT_DEF,
            ),
            "bad = ",
            ("driven", "~ShaftPort"),
        ),
    ],
    ids=["value", "port definition", "conjugation"],
)
def test_tc_con_062_an_end_of_a_kind_that_does_not_fit(
    tmp_path: Path, source: str, snippet: str, words: tuple[str, ...]
) -> None:
    """TC-CON-062: the error names the end and both types.

    Example: `SpeedLink(driving=panel.label, ...)` with `label: attribute[str]`.
    """
    # Given the corrected models translate
    clean_text(tmp_path / "ok1", LINKED_BY_TYPE)
    clean_text(tmp_path / "ok2", WITH_DEFINITION)

    # When the end that does not fit is translated / Then one error naming it and the types
    message = error_at(tmp_path / "bad", source, snippet)
    for word in words:
        assert word in message, (word, message)


ONE_END = "class Half(Connection):\n    only: attribute[float]\n\n\n"
THREE_ENDS = (
    "class Triple(Connection):\n"
    "    a: attribute[float]\n    b: attribute[float]\n    c: attribute[float]\n\n\n"
)
WITH_METHOD = (
    "class Busy(Connection):\n"
    "    a: attribute[float]\n    b: attribute[float]\n\n"
    "    def size(self) -> int:\n        return 2\n\n\n"
)
VALUE_END = "class Wrong(Interface):\n    a: ShaftPort\n    b: attribute[float]\n\n\n"
WITH_DOC = (
    "class Documented(Connection):\n"
    '    """Two speeds that belong together."""\n\n'
    "    a: attribute[float]\n    b: attribute[float]\n\n\n"
)
SHAFT_ONLY = (
    imports("Attribute, Interface, Out, PortDef, Port, attribute")
    + 'class Power(Attribute):\n    """What the shaft carries."""\n\n\n'
    + "class ShaftPort(PortDef):\n    power: Port[Out, Power]\n\n\n"
)


@pytest.mark.req("REQ-DGN-065")
@pytest.mark.parametrize(
    ("source", "name"),
    [
        (imports("Connection, attribute") + ONE_END, "Half"),
        (imports("Connection, attribute") + THREE_ENDS, "Triple"),
        (imports("Connection, attribute") + WITH_METHOD, "Busy"),
        (SHAFT_ONLY + VALUE_END, "Wrong"),
    ],
    ids=["one end", "three ends", "a method", "a value end of an interface"],
)
def test_tc_con_063_a_definition_that_is_not_two_ends(
    tmp_path: Path, source: str, name: str
) -> None:
    """TC-CON-063: the error names the class and says that it is not supported yet.

    Example: a `Connection` with three ends.
    """
    # Given a definition of two ends with a docstring translates
    clean_text(tmp_path / "ok", imports("Connection, attribute") + WITH_DOC)

    # When the definition is translated / Then one error at its line
    message = error_at(tmp_path / "bad", source, f"class {name}(")
    names(message, name)
    assert "not supported yet" in message, message


@pytest.mark.req("REQ-DGN-066")
def test_tc_con_064_a_flow_with_a_port_as_an_end(tmp_path: Path) -> None:
    """TC-CON-064: a flow between ports stops the run.

    Example: `flow(motor.shaft, gearbox.shaft)`.
    """
    # Given the corrected model with the arrow translates
    clean_text(tmp_path / "ok", WITH_PORTS)

    # When the flow between ports is translated / Then one error naming a port end
    source = shaft("WithPorts", "    f = flow(motor.shaft, gearbox.shaft)\n", "flow")
    names(error_at(tmp_path / "bad", source, "f = flow("), "motor.shaft")


MIXED = (
    imports("Attribute, Conjugate, Out, Part, Port, PortDef, attribute, connect")
    + 'class Power(Attribute):\n    """What the shaft carries."""\n\n\n'
    + "class ShaftPort(PortDef):\n    power: Port[Out, Power]\n\n\n"
    + "class Motor(Part):\n    speed: attribute[float]\n\n\n"
    + "class Gearbox(Part):\n    shaft: Conjugate[ShaftPort]\n\n\n"
    + "class Whole(Part):\n"
    + "    motor: Motor = Motor()\n    gearbox: Gearbox = Gearbox()\n"
)


@pytest.mark.req("REQ-DGN-067")
@pytest.mark.parametrize(
    "ends", ["motor.speed, gearbox.shaft", "gearbox.shaft, motor.speed"]
)
def test_tc_con_065_a_connection_of_a_value_and_a_port(
    tmp_path: Path, ends: str
) -> None:
    """TC-CON-065: the error names both ends.

    Example: `connect(motor.speed, gearbox.shaft)`.
    """
    # Given the corrected model with a link of two values translates
    clean_text(tmp_path / "ok", LINKED)

    # When the value and the port are connected / Then one error naming both
    source = MIXED + f"    bad = connect({ends})\n"
    names(error_at(tmp_path / "bad", source, "bad = "), *ends.split(", "))


@pytest.mark.req("REQ-DGN-068")
@pytest.mark.parametrize(
    "ends",
    [
        "    left: ShaftPort\n    right: ShaftPort\n",
        "    left: Conjugate[ShaftPort]\n    right: Conjugate[ShaftPort]\n",
    ],
    ids=["plain", "conjugated"],
)
def test_tc_con_066_an_interface_definition_of_one_direction(
    tmp_path: Path, ends: str
) -> None:
    """TC-CON-066: two ends of the same definition and side stop the run.

    Example: `left: ShaftPort` and `right: ShaftPort`.
    """
    # Given the corrected definition translates
    clean_text(tmp_path / "ok", WITH_DEFINITION)

    # When the definition of one direction is translated / Then one error naming both ends
    source = (
        imports("Attribute, Conjugate, Interface, Out, Port, PortDef")
        + 'class Power(Attribute):\n    """What the shaft carries."""\n\n\n'
        + "class ShaftPort(PortDef):\n    power: Port[Out, Power]\n\n\n"
        + "class Twice(Interface):\n"
        + ends
    )
    names(error_at(tmp_path / "bad", source, "class Twice("), "left", "right")


@pytest.mark.req("REQ-DGN-069")
def test_tc_con_067_an_interface_definition_of_two_port_definitions(
    tmp_path: Path,
) -> None:
    """TC-CON-067: written, with one warning naming both ends and both definitions.

    Example: `left: ShaftPort` and `right: Conjugate[OtherPort]`.
    """
    # Given the definition of two port definitions, without a use
    source = (
        imports("Attribute, Conjugate, Interface, Out, Port, PortDef")
        + 'class Power(Attribute):\n    """What the shaft carries."""\n\n\n'
        + "class ShaftPort(PortDef):\n    power: Port[Out, Power]\n\n\n"
        + OTHER
        + "class Mixed(Interface):\n    left: ShaftPort\n    right: Conjugate[OtherPort]\n"
    )

    # When it is translated
    result = translate(tmp_path, source)

    # Then exit code 0 and the definition is written
    assert result.code == 0, result.err
    assert result.text is not None
    assert block(result.text, "interface def Mixed {")[1:-1] == [
        "end port left : ShaftPort;",
        "end port right : ~OtherPort;",
    ]

    # And one warning at the line of the class naming both ends and both definitions
    ((line, kind, message),) = problems(result.err)
    assert (line, kind) == (line_of(source, "class Mixed("), "warning")
    names(message, "left", "right", "ShaftPort", "OtherPort")


@pytest.mark.req("REQ-DGN-070")
@pytest.mark.parametrize(
    ("source", "snippet"),
    [
        (
            drive("Directed", "    flow(motor.torque, gearbox.input_torque)\n", "flow"),
            "    flow(",
        ),
        (
            shaft("WithPorts", "    motor.shaft >> gearbox.shaft\n"),
            "    motor.shaft >>",
        ),
        (drive("Directed", "    f = flow(motor.torque)\n", "flow"), "f = flow("),
        (
            drive(
                "Linked",
                "    c = connect(motor.speed, gearbox.input_speed, motor.speed)\n",
                "connect",
            ),
            "c = connect(",
        ),
        (
            LINKED_BY_TYPE
            + "\n\ns = SpeedLink(driving=Motor().speed, driven=Gearbox().input_speed)\n",
            "s = SpeedLink(",
        ),
    ],
    ids=["bare flow", "bare arrow", "one end", "three ends", "top level"],
)
def test_tc_con_068_malformed_flows_links_and_arrows(
    tmp_path: Path, source: str, snippet: str
) -> None:
    """TC-CON-068: the error names the statement and its line.

    Example: `flow(motor.torque, gearbox.input_torque)` without a name.
    """
    # Given the corrected models translate
    clean_text(tmp_path / "ok", DIRECTED)

    # When the malformed statement is translated / Then one error at its line
    error_at(tmp_path / "bad", source, snippet)


# The four new forms with a placeholder for both ends
FORMS = {
    "flow": (
        "flow",
        "    x = flow({a}, {b})\n",
        "motor.torque",
        "gearbox.input_torque",
        "torque",
    ),
    "connect": (
        "connect",
        "    x = connect({a}, {b})\n",
        "motor.speed",
        "gearbox.input_speed",
        "speed",
    ),
    "kind": (
        "Connection",
        "    x = SpeedLink(driving={a}, driven={b})\n",
        "motor.speed",
        "gearbox.input_speed",
        "speed",
    ),
}


def form_model(form: str, first: str, members: str) -> str:
    name, line, _, b, _ = FORMS[form]
    before = SPEED_LINK if form == "kind" else ""
    return (
        imports(f"In, Out, Param, Part, attribute, {name}")
        + "class Motor(Part):\n    speed: attribute[float]\n    torque: Param[Out, float]\n\n\n"
        + "class Gearbox(Part):\n    input_speed: attribute[float]\n    input_torque: Param[In, float]\n\n\n"
        + before
        + "class Whole(Part):\n"
        + members
        + "    gearbox: Gearbox = Gearbox()\n"
        + line.format(a=first, b=b)
    )


@pytest.mark.req("REQ-DGN-031")
@pytest.mark.req("REQ-DGN-032")
@pytest.mark.req("REQ-DGN-033")
@pytest.mark.parametrize("form", sorted(FORMS))
@pytest.mark.parametrize("fault", ["unknown", "ambiguous", "no value"])
def test_tc_con_069_the_rules_of_the_ends_hold_for_the_new_forms(
    tmp_path: Path, form: str, fault: str
) -> None:
    """TC-CON-069: an unknown end, an ambiguous class and a missing value stop the run.

    Example: `flow(motor.torq, gearbox.input_torque)`.
    """
    _, _, first, _, feature = FORMS[form]
    one = "    motor: Motor = Motor()\n"

    # Given the corrected model translates
    clean_text(tmp_path / "ok", form_model(form, first, one))

    # When the end is faulty
    if fault == "unknown":
        source = form_model(form, first[:-1], one)
        words: tuple[str, ...] = (first[:-1],)
    elif fault == "ambiguous":
        two = "    left: Motor = Motor()\n    right: Motor = Motor()\n"
        source = form_model(form, f"Motor.{feature}", two)
        words = ("left", "right")
    else:
        source = form_model(form, first, "    motor: Motor\n")
        words = ("motor: Motor = Motor()",)

    # Then one error at the line of the form naming the end, the members or the value
    message = error_at(tmp_path / "bad", source, "    x = ")
    for word in words:
        assert word in message, (word, message)


@pytest.mark.req("REQ-DGN-031")
def test_tc_con_069_an_unknown_end_of_an_arrow(tmp_path: Path) -> None:
    """TC-CON-069: the arrow names an end that does not exist.

    Example: `motor.shaf >> gearbox.shaft`.
    """
    # Given the corrected model translates
    clean_text(tmp_path / "ok", WITH_PORTS)

    # When an end is misspelt / Then one error naming it
    source = WITH_PORTS.replace("motor.shaft >>", "motor.shaf >>")
    names(error_at(tmp_path / "bad", source, "shaft_link = "), "motor.shaf")
