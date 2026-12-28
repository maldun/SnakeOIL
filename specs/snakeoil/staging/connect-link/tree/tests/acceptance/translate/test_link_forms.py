"""Checks of flows and links in the translation (G-CONNECT.LINK, stage 1).

Expected lines are written from the `#|` lines of the sketch, not copied from the writer
(TR-CON-016); lines and names are taken from the source of the check (TR-CON-015).
"""

import re
from pathlib import Path

import pytest

from tests.helpers.connect_models import line_of, problems, translate
from tests.helpers.link_models import (
    BY_CLASS,
    DIRECTED,
    DIRECTED_ONLY,
    FORMULAS,
    HALF,
    IN_PORTS,
    LINKED,
    LINKED_BY_TYPE,
    LINKED_BY_TYPE_SWAPPED,
    UNDIRECTED,
    WITH_CONNECT,
    WITH_DEFINITION,
    WITH_PORTS,
    block,
    by_class,
    clean_text,
    statements,
)


@pytest.mark.req("REQ-SYN-080")
@pytest.mark.req("REQ-STR-051")
@pytest.mark.req("REQ-SRD-139")
@pytest.mark.req("REQ-SWR-073")
def test_tc_con_041_a_directed_attribute(tmp_path: Path) -> None:
    """TC-CON-041: `Param[Out, float]` in a part is an `out attribute`.

    Example: `torque: Param[Out, float]` gives `out attribute torque : Real;`.
    """
    # Given the directed drive with no flow
    # When it is translated
    text = clean_text(tmp_path, DIRECTED_ONLY)

    # Then the motor has an out attribute and the gearbox an in attribute
    assert "out attribute torque : Real;" in block(text, "part def Motor {")
    assert "in attribute input_torque : Real;" in block(text, "part def Gearbox {")


@pytest.mark.req("REQ-SYN-081")
def test_tc_con_042_a_directed_attribute_in_formulas(tmp_path: Path) -> None:
    """TC-CON-042: a relation, a formula, a method and a requirement use `input_torque`.

    Example: `assert_constraint(lambda g: g.gearbox.input_torque <= g.gearbox.max_torque)`.
    """
    # Given the drive whose formulas use the directed attributes
    # When it is translated
    text = clean_text(tmp_path, FORMULAS)

    # Then each formula is in the result
    limited = block(text, "part def Limited {")
    assert any(
        line.startswith("attribute shown : Real =") and "motor.torque" in line
        for line in limited
    ), limited
    constraints = [line for line in limited if line.startswith("assert constraint")]
    assert len(constraints) == 2, limited
    for line in constraints:
        assert "gearbox.input_torque <= gearbox.max_torque" in line, line
    requirement = re.search(
        r"requirement def <'REQ-X-001'> TorqueLimit \{(.*?)\n    \}", text, re.DOTALL
    )
    assert requirement, text
    assert re.search(
        r"\bgearbox\.input_torque <= \w+\.gearbox\.max_torque", requirement[1]
    )


@pytest.mark.req("REQ-SYN-082")
@pytest.mark.req("REQ-STR-052")
@pytest.mark.req("REQ-SRD-140")
@pytest.mark.req("REQ-SWR-074")
def test_tc_con_043_a_flow_from_out_to_in(tmp_path: Path) -> None:
    """TC-CON-043: two flows in source order, not succession flows.

    Example: `torque_flow = flow(motor.torque, gearbox.input_torque)`.
    """
    # Given the directed drive with two flows
    # When it is translated
    text = clean_text(tmp_path, DIRECTED)

    # Then both flows are written in source order
    assert statements(text, "Directed", "flow") == [
        "flow torque_flow from motor.torque to gearbox.input_torque;",
        "flow back from motor.torque to gearbox.input_torque;",
    ]

    # And none is a succession flow
    assert not [
        line for line in text.splitlines() if line.strip().startswith("succession")
    ]


@pytest.mark.req("REQ-SYN-082")
@pytest.mark.req("REQ-DGN-057")
@pytest.mark.parametrize(
    ("source", "part", "flow", "named", "not_named"),
    [
        (
            UNDIRECTED,
            "Undirected",
            "flow speed_flow from motor.speed to gearbox.input_speed;",
            ["motor.speed", "gearbox.input_speed"],
            [],
        ),
        (
            HALF,
            "Half",
            "flow half from motor.torque to gearbox.input_speed;",
            ["gearbox.input_speed"],
            ["motor.torque"],
        ),
    ],
    ids=["no direction", "one direction"],
)
def test_tc_con_044_a_flow_without_a_direction(
    tmp_path: Path,
    source: str,
    part: str,
    flow: str,
    named: list[str],
    not_named: list[str],
) -> None:
    """TC-CON-044: written, with one warning naming each end without a direction.

    Example: `flow(motor.speed, gearbox.input_speed)` warns about both ends.
    """
    # Given the flow
    line = line_of(source, "= flow(")

    # When it is translated
    result = translate(tmp_path, source)

    # Then exit code 0 and the flow from the first to the second end
    assert result.code == 0, result.err
    assert result.text is not None
    assert statements(result.text, part, "flow") == [flow]

    # And exactly one warning at its line, naming the ends without a direction
    ((found_line, kind, message),) = problems(result.err)
    assert (found_line, kind) == (line, "warning")
    for end in named:
        assert end in message, message
    for end in not_named:
        assert end not in message, message


@pytest.mark.req("REQ-SYN-083")
@pytest.mark.req("REQ-STR-053")
@pytest.mark.req("REQ-SRD-141")
@pytest.mark.req("REQ-SWR-075")
def test_tc_con_045_a_connection_between_values(tmp_path: Path) -> None:
    """TC-CON-045: `connect` of two values is a connection, not a binding.

    Example: `connection speed_link connect motor.speed to gearbox.input_speed;`.
    """
    # Given variant 6
    # When it is translated
    text = clean_text(tmp_path, LINKED)

    # Then Linked holds the connection and no binding
    assert statements(text, "Linked", "connection") == [
        "connection speed_link connect motor.speed to gearbox.input_speed;"
    ]
    assert statements(text, "Linked", "bind") == []


@pytest.mark.req("REQ-SYN-084")
@pytest.mark.req("REQ-SYN-085")
@pytest.mark.req("REQ-STR-054")
@pytest.mark.req("REQ-STR-055")
@pytest.mark.req("REQ-SRD-142")
@pytest.mark.req("REQ-SRD-143")
@pytest.mark.req("REQ-SWR-076")
@pytest.mark.req("REQ-SWR-077")
def test_tc_con_046_a_connection_of_a_defined_kind(tmp_path: Path) -> None:
    """TC-CON-046: the definition with two ends, and the use with the ends in its order.

    Example: `SpeedLink(driving=motor.speed, driven=gearbox.input_speed)`.
    """
    # Given variant 7, and the same with the keywords in the other order
    # When both are translated
    text = clean_text(tmp_path / "a", LINKED_BY_TYPE)
    swapped = clean_text(tmp_path / "b", LINKED_BY_TYPE_SWAPPED)

    # Then the definition has the two ends in source order
    assert block(text, "connection def SpeedLink {")[1:-1] == [
        "end attribute driving : Real;",
        "end attribute driven : Real;",
    ]

    # And the use binds each value to its end, in the order of the definition
    assert statements(text, "LinkedByType", "connection") == [
        (
            "connection speed_link : SpeedLink "
            "connect driving ::> motor.speed to driven ::> gearbox.input_speed;"
        )
    ]

    # And the order of the keywords changes nothing
    assert swapped == text


@pytest.mark.req("REQ-SYN-086")
@pytest.mark.req("REQ-STR-056")
@pytest.mark.req("REQ-SRD-144")
@pytest.mark.req("REQ-SRD-145")
def test_tc_con_047_the_arrow_between_ports(tmp_path: Path) -> None:
    """TC-CON-047: `motor.shaft >> gearbox.shaft` is the interface of `connect`.

    Example: `interface shaft_link connect motor.shaft to gearbox.shaft;`.
    """
    # Given variant 8, the same with connect, and a port of an `in` feature
    # When the three are translated
    arrow = clean_text(tmp_path / "arrow", WITH_PORTS)
    longer = clean_text(tmp_path / "connect", WITH_CONNECT)
    in_ports = clean_text(tmp_path / "in", IN_PORTS)

    # Then the arrow gives the interface, and the same text as connect
    expected = ["interface shaft_link connect motor.shaft to gearbox.shaft;"]
    assert statements(arrow, "WithPorts", "interface") == expected
    assert arrow == longer

    # And with the conjugated port on the motor the arrow still goes from the motor
    assert statements(in_ports, "WithPorts", "interface") == expected


@pytest.mark.req("REQ-SYN-087")
@pytest.mark.req("REQ-SYN-088")
@pytest.mark.req("REQ-STR-057")
@pytest.mark.req("REQ-STR-058")
@pytest.mark.req("REQ-SRD-142")
@pytest.mark.req("REQ-SRD-143")
@pytest.mark.req("REQ-SWR-077")
@pytest.mark.req("REQ-SWR-078")
def test_tc_con_048_an_interface_of_a_defined_kind(tmp_path: Path) -> None:
    """TC-CON-048: the interface definition with two port ends, and its use.

    Example: `Shaft(driver=motor.shaft, driven=gearbox.shaft)`.
    """
    # Given variant 9
    # When it is translated
    text = clean_text(tmp_path, WITH_DEFINITION)

    # Then the definition has the two port ends, the second conjugated
    assert block(text, "interface def Shaft {")[1:-1] == [
        "end port driver : ShaftPort;",
        "end port driven : ~ShaftPort;",
    ]

    # And the use binds each port to its end
    assert statements(text, "WithDefinition", "interface") == [
        (
            "interface shaft_link : Shaft "
            "connect driver ::> motor.shaft to driven ::> gearbox.shaft;"
        )
    ]


@pytest.mark.req("REQ-SYN-068")
@pytest.mark.req("REQ-STR-046")
@pytest.mark.parametrize("name", sorted(BY_CLASS))
def test_tc_con_049_ends_named_by_the_class(tmp_path: Path, name: str) -> None:
    """TC-CON-049: an end written by its class gives the same result as by the member.

    Example: `flow(Motor.torque, Gearbox.input_torque)` with `motor: Motor`.
    """
    # Given the model with the member names, and the same by the class without values
    source, _call = BY_CLASS[name]
    by_member = clean_text(tmp_path / "member", source)

    # When the second is translated
    by_the_class = clean_text(tmp_path / "class", by_class(name))

    # Then the results are equal
    assert by_the_class == by_member
