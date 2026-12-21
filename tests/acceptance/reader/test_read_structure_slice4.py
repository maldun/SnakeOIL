"""Checks of the structure reader for slice 4 (N-2, N-2.1, stage 1).

Sources are small complete files with the three header lines below; the line numbers were
counted by hand (TR-SL2-002). The first class is at line 4.
"""

from pathlib import Path

import pytest

from snakeoil.diagnostics import Diagnostics
from snakeoil.model import (
    AttributeDef,
    AttributeType,
    Interface,
    NestedPart,
    PortDecl,
    PortDefinition,
    PortUsage,
    StructureModel,
)
from snakeoil.reader import read_model, read_source

HEADER = (
    "from snakeoil import Attribute, Conjugate, In, Out, Part, Port, PortDef, "
    "attribute, connect\n\n\n"
)
LAMP = Path(__file__).resolve().parents[3] / "examples" / "lamp_structure.pyoil"


def read(body: str) -> tuple[StructureModel, Diagnostics]:
    diagnostics = Diagnostics()
    return read_source(HEADER + body, "m.pyoil", diagnostics), diagnostics


PORT_DEFINITION = (
    "class Request(Attribute): ...\n\n\n"  # 4-6
    "class RequestPort(PortDef):\n    request: Port[Out, Request]\n\n\n"  # 7-10
)


@pytest.mark.req("REQ-SRD-014")
def test_tc_srd_014_an_attribute_definition_is_read() -> None:
    """TC-SRD-014: `class Beam(Attribute)` at line 4 gives an attribute definition.

    Example: name Beam, line 4.
    """
    # Given a file with the class Beam derived from Attribute
    # When it is read
    model, diagnostics = read("class Beam(Attribute): ...\n")

    # Then the model has the attribute definition Beam at line 4 and no problem
    assert model.attribute_types == [AttributeType("Beam", 4)]
    assert diagnostics.problems == []


@pytest.mark.req("REQ-SRD-015")
def test_tc_srd_015_a_port_definition_has_its_features_in_order() -> None:
    """TC-SRD-015: a PortDef class with two Port members gives two features in source order.

    Example: (speed, in, float) at line 5 and (state, out, str) at line 6.
    """
    # Given a port definition with an in and an out member
    body = (
        "class DrivePort(PortDef):\n"  # 4
        "    speed: Port[In, float]\n"  # 5
        "    state: Port[Out, str]\n"  # 6
    )

    # When it is read
    model, diagnostics = read(body)

    # Then the model has one port definition with the two features in this order
    assert model.port_defs == [
        PortDefinition(
            "DrivePort",
            [PortDecl("speed", "in", "float", 5), PortDecl("state", "out", "str", 6)],
            4,
        )
    ]
    assert diagnostics.problems == []


@pytest.mark.req("REQ-SRD-016")
def test_tc_srd_016_a_port_typed_by_a_port_definition_is_a_port_usage() -> None:
    """TC-SRD-016: `request_port: RequestPort` is a port usage that is not conjugated.

    Example: part Person at line 11 with the usage at line 12.
    """
    # Given a port definition and a part with a member of its type
    body = (
        PORT_DEFINITION + "class Person(Part):\n    request_port: RequestPort\n"
    )  # 11-12

    # When it is read
    model, diagnostics = read(body)

    # Then Person has the port usage typed RequestPort, not conjugated
    assert model.parts[0].members == [
        PortUsage("request_port", "RequestPort", False, 12)
    ]
    assert diagnostics.problems == []


@pytest.mark.req("REQ-SRD-017")
def test_tc_srd_017_a_conjugate_annotation_is_a_conjugated_port_usage() -> None:
    """TC-SRD-017: `request_port: Conjugate[RequestPort]` is a conjugated port usage.

    Example: the usage at line 12.
    """
    # Given a port definition and a part with a conjugated member
    body = (
        PORT_DEFINITION
        + "class Lamp(Part):\n    request_port: Conjugate[RequestPort]\n"  # 11-12
    )

    # When it is read
    model, diagnostics = read(body)

    # Then the member is a port usage typed RequestPort and conjugated
    assert model.parts[0].members == [
        PortUsage("request_port", "RequestPort", True, 12)
    ]
    assert diagnostics.problems == []


@pytest.mark.req("REQ-SRD-018")
def test_tc_srd_018_nested_parts_are_part_usages_with_members() -> None:
    """TC-SRD-018: classes nested in a part class are part usages, also several levels deep.

    Example: Person (line 5), Lamp (line 8) with the nested Bulb (line 11).
    """
    # Given a part Room with two nested parts, one with a nested part
    body = (
        "class Room(Part):\n"  # 4
        "    class Person(Part):\n"  # 5
        "        height: attribute[float]\n"  # 6
        "\n"  # 7
        "    class Lamp(Part):\n"  # 8
        "        power: attribute[float]\n"  # 9
        "\n"  # 10
        "        class Bulb(Part):\n"  # 11
        "            watts: attribute[float]\n"  # 12
    )

    # When it is read
    model, diagnostics = read(body)

    # Then Room is the only part definition and has the usages in source order
    assert [part.name for part in model.parts] == ["Room"]
    assert model.parts[0].members == [
        NestedPart("Person", 5, [AttributeDef("height", "float", None, 6)]),
        NestedPart(
            "Lamp",
            8,
            [
                AttributeDef("power", "float", None, 9),
                NestedPart("Bulb", 11, [AttributeDef("watts", "float", None, 12)]),
            ],
        ),
    ]
    assert diagnostics.problems == []


INTERFACE_ROOM = (
    "class RequestPort(PortDef):\n    request: Port[Out, float]\n\n\n"  # 4-7
    "class Room(Part):\n"  # 8
    "    class Person(Part):\n        request_port: RequestPort\n\n"  # 9-11
    "    class Lamp(Part):\n        request_port: Conjugate[RequestPort]\n\n"  # 12-14
)


@pytest.mark.req("REQ-SRD-019")
def test_tc_srd_019_connect_is_an_interface_with_two_ends() -> None:
    """TC-SRD-019: `person_to_lamp = connect(Person.request_port, Lamp.request_port)` is an interface.

    Example: the statement at line 15.
    """
    # Given Room with two nested parts and the connect statement at line 15
    body = (
        INTERFACE_ROOM
        + "    person_to_lamp = connect(Person.request_port, Lamp.request_port)\n"
    )

    # When it is read
    model, diagnostics = read(body)

    # Then Room has the interface with its name, its two ends and its line
    interface = model.parts[0].members[-1]
    assert interface == Interface(
        "person_to_lamp", (("Person", "request_port"), ("Lamp", "request_port")), 15
    )
    assert diagnostics.problems == []


@pytest.mark.req("REQ-SRD-020")
def test_tc_srd_020_an_unknown_interface_end_is_an_error() -> None:
    """TC-SRD-020: an end that is no port of a nested part is an error naming the end.

    Example: `Person.nothing` at line 15.
    """
    # Given the same Room with an end that does not exist
    body = (
        INTERFACE_ROOM
        + "    person_to_lamp = connect(Person.nothing, Lamp.request_port)\n"
    )

    # When it is read
    model, diagnostics = read(body)

    # Then one error names Person.nothing at line 15 and Room has no interface
    (problem,) = diagnostics.problems
    assert (problem.kind, problem.name, problem.line) == ("error", "Person.nothing", 15)
    assert not any(isinstance(m, Interface) for m in model.parts[0].members)


@pytest.mark.req("REQ-SRD-021")
def test_tc_srd_021_conjugate_of_a_non_port_is_an_error() -> None:
    """TC-SRD-021: Conjugate of a scalar or of a part is an error naming the type.

    Example: `Conjugate[float]` at line 8 and `Conjugate[Room]` at line 9.
    """
    # Given a part with two wrong conjugations
    body = (
        "class Room(Part): ...\n\n\n"  # 4-6
        "class Probe(Part):\n"  # 7
        "    a: Conjugate[float]\n"  # 8
        "    b: Conjugate[Room]\n"  # 9
    )

    # When it is read
    _, diagnostics = read(body)

    # Then two errors name float and Room at the member lines
    assert [(p.kind, p.name, p.line) for p in diagnostics.problems] == [
        ("error", "float", 8),
        ("error", "Room", 9),
    ]


@pytest.mark.req("REQ-SRD-022")
def test_tc_srd_022_an_unsupported_member_of_a_definition_is_an_error() -> None:
    """TC-SRD-022: a member that is no Port feature in a definition is an error naming it.

    Example: `x` at line 5 in an Attribute class and `y` at line 9 in a PortDef class.
    """
    # Given an attribute definition and a port definition with a plain member
    body = (
        "class Bad(Attribute):\n    x: float\n\n\n"  # 4-7
        "class BadPort(PortDef):\n    y: float\n"  # 8-9
    )

    # When it is read
    _, diagnostics = read(body)

    # Then two errors name x at line 5 and y at line 9
    assert [(p.kind, p.name, p.line) for p in diagnostics.problems] == [
        ("error", "x", 5),
        ("error", "y", 9),
    ]


@pytest.mark.req("REQ-RDR-011")
def test_tc_rdr_011_the_lamp_example_is_read_as_a_whole() -> None:
    """TC-RDR-011: the lamp example gives two attribute and two port definitions and one part.

    Example: Room with the usages person, lamp, wall and the interface person_to_lamp.
    """
    # Given the lamp example
    diagnostics = Diagnostics()

    # When read_model is run on it
    model = read_model(LAMP, diagnostics)

    # Then the definitions, the part with its members and no problem are as expected
    assert [a.name for a in model.attribute_types] == ["Request", "Glow"]
    assert [(p.name, [f.name for f in p.features]) for p in model.port_defs] == [
        ("RequestPort", ["request"]),
        ("GlowPort", ["glow"]),
    ]
    assert [part.name for part in model.parts] == ["Room"]
    members = model.parts[0].members
    assert [type(m).__name__ for m in members] == [
        "NestedPart",
        "NestedPart",
        "NestedPart",
        "Interface",
    ]
    assert [m.name for m in members] == ["Person", "Lamp", "Wall", "person_to_lamp"]
    assert diagnostics.problems == []
