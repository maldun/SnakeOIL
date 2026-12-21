"""Checks of the structure writer for slice 5 (N-3, N-3.1, stage 1): actions.

The writer is built against hand-made structure models (IF-002 v3), not against the reader.
Expected SysML lines are asserted as exact strings (TR-SL2-003).
"""

from pathlib import Path

import pytest

from snakeoil.diagnostics import Diagnostics
from snakeoil.model import (
    ActionDef,
    ActionFlow,
    ActionParam,
    ActionUsage,
    AttributeType,
    Interface,
    NestedAction,
    NestedPart,
    PartDef,
    Perform,
    PerformBinding,
    PortDecl,
    PortDefinition,
    PortUsage,
    StructureModel,
)
from snakeoil.writer import write_structure

GOLDEN = (
    Path(__file__).resolve().parents[2] / "helpers" / "golden" / "lamp_actions.sysml"
)


def write(model: StructureModel) -> str:
    diagnostics = Diagnostics()
    text = write_structure(model, diagnostics)
    assert diagnostics.problems == []
    return text


def lamp_actions_model() -> StructureModel:
    """The structure model of examples/lamp_actions.pyoil, written by hand."""
    illuminate = ActionDef(
        "Illuminate",
        46,
        [
            NestedAction("Press", 49, [ActionParam("request", "out", "Request", 50)]),
            NestedAction(
                "Radiate",
                52,
                [
                    ActionParam("request", "in", None, 53),
                    ActionParam("glow", "out", "Glow", 54),
                ],
            ),
            NestedAction("Receive", 56, [ActionParam("glow", "in", "Glow", 57)]),
            ActionFlow(
                "request_flow", (("Press", "request"), ("Radiate", "request")), 59
            ),
            ActionFlow("glow_flow", (("Radiate", "glow"), ("Receive", "glow")), 60),
        ],
        doc=["Switch on, shine, and light the wall."],
    )
    room = PartDef(
        "Room",
        66,
        [
            NestedPart(
                "Person",
                69,
                [
                    PortUsage("request_port", "RequestPort", False, 70),
                    Perform(
                        "illuminate",
                        "Press",
                        [PerformBinding("request", "out", "request_port", "request")],
                        71,
                    ),
                ],
            ),
            NestedPart(
                "Lamp",
                73,
                [
                    PortUsage("request_port", "RequestPort", True, 74),
                    PortUsage("glow_port", "GlowPort", False, 75),
                    Perform(
                        "illuminate",
                        "Radiate",
                        [
                            PerformBinding("request", "in", "request_port", "request"),
                            PerformBinding("glow", "out", "glow_port", "glow"),
                        ],
                        76,
                    ),
                ],
            ),
            NestedPart(
                "Wall",
                82,
                [
                    PortUsage("glow_port", "GlowPort", True, 83),
                    Perform(
                        "illuminate",
                        "Receive",
                        [PerformBinding("glow", "in", "glow_port", "glow")],
                        84,
                    ),
                ],
            ),
            Interface(
                "person_to_lamp",
                (("Person", "request_port"), ("Lamp", "request_port")),
                86,
                ("illuminate", "request_flow"),
            ),
            Interface(
                "lamp_to_wall",
                (("Lamp", "glow_port"), ("Wall", "glow_port")),
                89,
                ("illuminate", "glow_flow"),
            ),
        ],
        doc=["The person, the lamp and the wall."],
    )
    return StructureModel(
        "lamp_actions",
        [],
        [room],
        [
            AttributeType(
                "Request", 26, doc=["A request to switch the lamp on or off."]
            ),
            AttributeType("Glow", 30, doc=["The light of the lamp."]),
        ],
        [
            PortDefinition(
                "RequestPort",
                [PortDecl("request", "out", "Request", 37)],
                34,
                doc=["Sends a request."],
            ),
            PortDefinition(
                "GlowPort",
                [PortDecl("glow", "out", "Glow", 43)],
                40,
                doc=["Sends light."],
            ),
        ],
        [illuminate],
        [ActionUsage("illuminate", "Illuminate", 63)],
        doc=[
            "A person switches a lamp that lights a wall, with the actions behind it: an original example.",
            "",
            "It uses the same action constructs as the Flashlight example of OMG (an action with",
            "three nested actions, typed and untyped parameters, two succession flows, an action",
            "usage at the top level, performs with a binding in parts and a perform in an",
            "interface), so that the committed checks can stand in for it.",
        ],
    )


def lines_of(text: str) -> list[str]:
    return text.splitlines()


@pytest.mark.req("REQ-SWR-022")
def test_tc_swr_024_an_action_definition_has_nested_actions_one_step_deeper() -> None:
    """TC-SWR-024: an action definition with a nested action gives the nested blocks.

    Example: `action def IlluminateRegion {` then `action sendOnOffCmd {` then `out onOffCmd : OnOffCmd;`.
    """
    # Given an action definition with one nested action that has one out parameter
    model = StructureModel(
        "m",
        attribute_types=[AttributeType("OnOffCmd", 1)],
        action_defs=[
            ActionDef(
                "IlluminateRegion",
                2,
                [
                    NestedAction(
                        "SendOnOffCmd",
                        3,
                        [ActionParam("on_off_cmd", "out", "OnOffCmd", 4)],
                    )
                ],
            )
        ],
    )

    # When it is written
    text = write(model)

    # Then the blocks are as expected
    assert (
        "    action def IlluminateRegion {\n"
        "        action SendOnOffCmd {\n"
        "            out on_off_cmd : OnOffCmd;\n"
        "        }\n"
        "    }\n"
    ) in text


def one_action(*members: object) -> StructureModel:
    return StructureModel(
        "m",
        attribute_types=[AttributeType("Light", 1)],
        action_defs=[ActionDef("A", 2, list(members))],  # type: ignore[arg-type]
    )


@pytest.mark.req("REQ-SWR-023")
def test_tc_swr_025_parameters_are_typed_or_untyped() -> None:
    """TC-SWR-025: a typed out parameter and an untyped in parameter.

    Example: `out light : Light;` and `in onOffCmd;`.
    """
    # Given a nested action with both kinds of parameter
    model = one_action(
        NestedAction(
            "B",
            3,
            [
                ActionParam("light", "out", "Light", 4),
                ActionParam("on_off_cmd", "in", None, 5),
            ],
        )
    )

    # When it is written
    lines = lines_of(write(model))

    # Then both lines are there
    assert "            out light : Light;" in lines
    assert "            in on_off_cmd;" in lines


@pytest.mark.req("REQ-SWR-024")
def test_tc_swr_026_a_succession_flow_is_written_in_its_action() -> None:
    """TC-SWR-026: a flow between two nested actions gives a succession flow.

    Example: `succession flow lightFlow from produceDirectedLight.light to reflectLight.light;`.
    """
    # Given an action with two nested actions and a flow
    model = one_action(
        NestedAction(
            "ProduceDirectedLight", 3, [ActionParam("light", "out", "Light", 4)]
        ),
        NestedAction("ReflectLight", 5, [ActionParam("light", "in", "Light", 6)]),
        ActionFlow(
            "light_flow",
            (("ProduceDirectedLight", "light"), ("ReflectLight", "light")),
            7,
        ),
    )

    # When it is written
    lines = lines_of(write(model))

    # Then the flow line is inside the action definition
    flow = "        succession flow light_flow from ProduceDirectedLight.light to ReflectLight.light;"
    assert flow in lines
    assert lines.index("    action def A {") < lines.index(flow) < lines.index("    }")


@pytest.mark.req("REQ-SWR-025")
def test_tc_swr_027_an_action_usage_follows_its_definition() -> None:
    """TC-SWR-027: the usage line comes directly after the closing brace of the definition.

    Example: `action illuminateRegion : IlluminateRegion;`.
    """
    # Given a definition and a usage of it
    model = StructureModel(
        "m",
        action_defs=[ActionDef("IlluminateRegion", 1, [])],
        action_usages=[ActionUsage("illuminate_region", "IlluminateRegion", 5)],
    )

    # When it is written
    lines = lines_of(write(model))

    # Then the usage line is right after the closing brace
    at = lines.index("    action illuminate_region : IlluminateRegion;")
    assert lines[at - 1] == "    }"


def part_model(*members: object) -> StructureModel:
    return StructureModel(
        "m",
        parts=[PartDef("Context", 1, list(members))],  # type: ignore[arg-type]
    )


@pytest.mark.req("REQ-SWR-026")
def test_tc_swr_028_performs_with_and_without_bindings() -> None:
    """TC-SWR-028: a perform with an out binding is a block, one without a binding is a line.

    Example: `perform illuminate_region.SendOnOffCmd {` with `out on_off_cmd = on_off_cmd_port.on_off_cmd;`.
    """
    # Given a part with a port and two performs
    model = part_model(
        PortUsage("on_off_cmd_port", "OnOffCmdPort", False, 2),
        Perform(
            "illuminate_region",
            "SendOnOffCmd",
            [PerformBinding("on_off_cmd", "out", "on_off_cmd_port", "on_off_cmd")],
            3,
        ),
        Perform("illuminate_region", "ReflectLight", [], 4),
    )

    # When it is written
    text = write(model)

    # Then the block and the line are as expected
    assert (
        "        perform illuminate_region.SendOnOffCmd {\n"
        "            out on_off_cmd = on_off_cmd_port.on_off_cmd;\n"
        "        }\n"
    ) in text
    assert "        perform illuminate_region.ReflectLight;" in lines_of(text)


@pytest.mark.req("REQ-SWR-027")
def test_tc_swr_029_an_interface_with_a_perform_has_a_block() -> None:
    """TC-SWR-029: the interface line has no semicolon and is followed by the perform block.

    Example: `interface userToFlashlight connect ... {` then `perform illuminateRegion.onOffCmdFlow;`.
    """
    # Given an interface with a perform of a flow
    model = part_model(
        NestedPart("User", 2, [PortUsage("on_off_cmd_port", "P", False, 3)]),
        NestedPart("Flashlight", 4, [PortUsage("on_off_cmd_port", "P", True, 5)]),
        Interface(
            "user_to_flashlight",
            (("User", "on_off_cmd_port"), ("Flashlight", "on_off_cmd_port")),
            6,
            ("illuminate_region", "on_off_cmd_flow"),
        ),
    )

    # When it is written
    text = write(model)

    # Then the block is as expected
    assert (
        "        interface user_to_flashlight connect User.on_off_cmd_port to Flashlight.on_off_cmd_port {\n"
        "            perform illuminate_region.on_off_cmd_flow;\n"
        "        }\n"
    ) in text


@pytest.mark.req("REQ-SWR-028")
def test_tc_swr_030_definitions_and_usages_keep_their_order() -> None:
    """TC-SWR-030: part, action definition, its usage and port definition keep their order.

    Example: the source order is part, action, usage, port definition.
    """
    # Given a model with the four in mixed kinds
    model = StructureModel(
        "m",
        parts=[PartDef("Context", 1, [])],
        port_defs=[PortDefinition("OnOffCmdPort", [], 9)],
        action_defs=[ActionDef("IlluminateRegion", 3, [])],
        action_usages=[ActionUsage("illuminate_region", "IlluminateRegion", 5)],
    )

    # When it is written
    text = write(model)

    # Then the order is that of the lines
    marks = [
        "part def Context",
        "action def IlluminateRegion",
        "action illuminate_region : IlluminateRegion;",
        "port def OnOffCmdPort",
    ]
    positions = [text.index(m) for m in marks]
    assert positions == sorted(positions)


@pytest.mark.req("REQ-SWR-029")
def test_tc_swr_031_name_collisions_in_actions_are_errors() -> None:
    """TC-SWR-031: parameters my_x twice, and usages my_use twice collide.

    Example: one error naming my_x and myX and one naming my_use and myUse.
    """
    # Given an action with colliding parameters and two colliding usages
    model = StructureModel(
        "m",
        action_defs=[
            ActionDef(
                "A",
                1,
                [
                    ActionParam("my_x", "in", None, 2),
                    ActionParam("my_x", "in", None, 3),
                ],
            )
        ],
        action_usages=[
            ActionUsage("my_use", "A", 4),
            ActionUsage("my_use", "A", 5),
        ],
    )

    # When it is written
    diagnostics = Diagnostics()
    write_structure(model, diagnostics)

    # Then there is one error for each pair, naming both
    errors = [p for p in diagnostics.problems if p.kind == "error"]
    assert len(errors) == 2
    texts = [p.message for p in errors]
    assert any("my_x" in t for t in texts)
    assert any("my_use" in t for t in texts)


@pytest.mark.req("REQ-WRT-007")
def test_tc_wrt_007_the_action_example_is_written_as_the_golden_text() -> None:
    """TC-WRT-007: the hand-made model of the action look-alike gives the golden text.

    Example: byte for byte the text of TC-TRN-005.
    """
    # Given the hand-made model
    # When it is written
    text = write(lamp_actions_model())

    # Then it equals the golden file
    assert text == GOLDEN.read_text()
