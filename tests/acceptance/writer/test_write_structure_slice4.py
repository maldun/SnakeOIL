"""Checks of the structure writer for slice 4 (N-3, N-3.1, stage 1).

The writer is built against hand-made structure models, not against the reader.
Expected SysML lines are asserted as exact strings (TR-SL2-003).
"""

from pathlib import Path

import pytest

from snakeoil.diagnostics import Diagnostics
from snakeoil.model import (
    AttributeDef,
    AttributeType,
    Interface,
    NestedPart,
    PartDef,
    PortDecl,
    PortDefinition,
    PortUsage,
    StructureModel,
)
from snakeoil.writer import write_structure

GOLDEN = (
    Path(__file__).resolve().parents[2] / "helpers" / "golden" / "lamp_structure.sysml"
)


def write(model: StructureModel) -> str:
    diagnostics = Diagnostics()
    text = write_structure(model, diagnostics)
    assert diagnostics.problems == []
    return text


def lines_of(text: str) -> list[str]:
    return text.splitlines()


def lamp_model() -> StructureModel:
    """The structure model of examples/lamp_structure.pyoil, written by hand."""
    ends = (("Person", "request_port"), ("Lamp", "request_port"))
    room = PartDef(
        "Room",
        32,
        [
            NestedPart(
                "Person", 15, [PortUsage("request_port", "RequestPort", False, 16)]
            ),
            NestedPart(
                "Lamp",
                18,
                [
                    PortUsage("request_port", "RequestPort", True, 19),
                    PortUsage("glow_port", "GlowPort", False, 20),
                ],
            ),
            NestedPart("Wall", 22, [PortUsage("glow_port", "GlowPort", True, 23)]),
            Interface("person_to_lamp", ends, 25),
        ],
        doc=["The person, the lamp and the wall."],
    )
    return StructureModel(
        "lamp_structure",
        [],
        [room],
        [
            AttributeType(
                "Request", 12, doc=["A request to switch the lamp on or off."]
            ),
            AttributeType("Glow", 16, doc=["The light of the lamp."]),
        ],
        [
            PortDefinition(
                "RequestPort",
                [PortDecl("request", "out", "Request", 21)],
                20,
                doc=["Sends a request."],
            ),
            PortDefinition(
                "GlowPort",
                [PortDecl("glow", "out", "Glow", 27)],
                26,
                doc=["Sends light."],
            ),
        ],
        doc=[
            "A person switches a lamp that lights a wall: an original example model of SnakeOIL.",
            "",
            "It uses the same structure constructs as the structure half of the OMG Flashlight",
            "example (attribute definitions, port definitions, typed and conjugated ports, nested",
            "part usages and an interface), so that the committed checks can stand in for it.",
        ],
    )


@pytest.mark.req("REQ-SWR-016")
def test_tc_swr_017_an_attribute_definition_is_written() -> None:
    """TC-SWR-017: an attribute definition Glow gives `attribute def Glow;`.

    Example: one line inside the package.
    """
    # Given a model with the attribute definition Glow
    model = StructureModel("m", attribute_types=[AttributeType("Glow", 1)])

    # When it is written
    text = write(model)

    # Then the text has the definition line
    assert "    attribute def Glow;" in lines_of(text)


@pytest.mark.req("REQ-SWR-017")
def test_tc_swr_018_a_port_definition_has_one_directed_feature_per_member() -> None:
    """TC-SWR-018: a port definition with an in and an out feature gives both, typed.

    Example: `in speed : Real;` and `out 'state' : String;` (state is a SysML keyword, so it is quoted).
    """
    # Given a port definition DrivePort with the features speed and state
    model = StructureModel(
        "m",
        port_defs=[
            PortDefinition(
                "DrivePort",
                [
                    PortDecl("speed", "in", "float", 2),
                    PortDecl("state", "out", "str", 3),
                ],
                1,
            )
        ],
    )

    # When it is written
    text = write(model)

    # Then the block is as expected
    assert (
        "    port def DrivePort {\n"
        "        in speed : Real;\n"
        "        out 'state' : String;\n"
        "    }\n"
    ) in text


@pytest.mark.req("REQ-SWR-018")
def test_tc_swr_019_typed_and_conjugated_port_usages_are_written() -> None:
    """TC-SWR-019: a typed port usage and a conjugated one are written with and without a tilde.

    Example: `port requestPort : RequestPort;` and `port glowPort : ~GlowPort;`.
    """
    # Given a part with a typed and a conjugated port usage
    part = PartDef(
        "Room",
        1,
        [
            PortUsage("request_port", "RequestPort", False, 2),
            PortUsage("glow_port", "GlowPort", True, 3),
        ],
    )

    # When it is written
    text = write(StructureModel("m", [], [part]))

    # Then both lines are in the part
    assert "        port request_port : RequestPort;" in lines_of(text)
    assert "        port glow_port : ~GlowPort;" in lines_of(text)


@pytest.mark.req("REQ-SWR-019")
def test_tc_swr_020_nested_parts_are_written_one_step_deeper() -> None:
    """TC-SWR-020: a nested part is `part name {` with its members one step deeper, in lower camel case.

    Example: ReflectingSource gives `part reflectingSource {`, with a nested Spot.
    """
    # Given a part Room with a nested part that has a port and a nested part
    spot = NestedPart("Spot", 4, [AttributeDef("size", "float", None, 5)])
    source = NestedPart(
        "ReflectingSource", 2, [PortUsage("glow_port", "GlowPort", True, 3), spot]
    )

    # When it is written
    text = write(StructureModel("m", [], [PartDef("Room", 1, [source])]))

    # Then the nesting shows in the indentation
    assert (
        "    part def Room {\n"
        "        part ReflectingSource {\n"
        "            port glow_port : ~GlowPort;\n"
        "            part Spot {\n"
        "                attribute size : Real;\n"
        "            }\n"
        "        }\n"
        "    }\n"
    ) in text


@pytest.mark.req("REQ-SWR-020")
def test_tc_swr_021_an_interface_is_written_with_its_two_ends() -> None:
    """TC-SWR-021: an interface gives one `interface ... connect ... to ...;` line.

    Example: `interface personToLamp connect person.requestPort to lamp.requestPort;`.
    """
    # Given a part with an interface between two nested parts
    ends = (("Person", "request_port"), ("Lamp", "request_port"))
    part = PartDef("Room", 1, [Interface("person_to_lamp", ends, 9)])

    # When it is written
    text = write(StructureModel("m", [], [part]))

    # Then the line is in the part
    assert (
        "        interface person_to_lamp connect Person.request_port to Lamp.request_port;"
        in lines_of(text)
    )


@pytest.mark.req("REQ-SWR-021")
def test_tc_swr_022_definitions_keep_the_order_of_their_lines() -> None:
    """TC-SWR-022: part, attribute and port definitions are written in the order of their lines.

    Example: `part def Room`, then `attribute def Request;`, then `port def RequestPort`.
    """
    # Given a model with a part and, in the model's lists, the definitions
    model = StructureModel(
        "m",
        [],
        [PartDef("Room", 1, [])],
        [AttributeType("Request", 5)],
        [PortDefinition("RequestPort", [PortDecl("request", "out", "float", 7)], 6)],
    )

    # When it is written
    text = write(model)

    # Then the order in the text is part, attribute definition, port definition
    order = [
        text.index("part def Room"),
        text.index("attribute def Request;"),
        text.index("port def RequestPort"),
    ]
    assert order == sorted(order)


@pytest.mark.req("REQ-WRT-006")
def test_tc_wrt_006_the_lamp_model_is_written_as_the_golden_text() -> None:
    """TC-WRT-006: the hand-made lamp model gives the golden text byte for byte.

    Example: the text of TC-TRN-004.
    """
    # Given the structure model of the lamp example
    model = lamp_model()

    # When write_structure is run on it
    text = write(model)

    # Then the text equals the golden file
    assert text == GOLDEN.read_text()
