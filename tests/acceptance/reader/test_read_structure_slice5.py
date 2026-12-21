"""Checks of the structure reader for slice 5 (N-2, N-2.1, stage 1): actions.

Sources are small complete files; the expected line numbers are found with `line_of`,
which returns the line of a unique snippet, so the scenarios do not depend on counting.
"""

from pathlib import Path

import pytest

from snakeoil.diagnostics import Diagnostics, Problem
from snakeoil.model import (
    ActionFlow,
    ActionParam,
    ActionUsage,
    Interface,
    NestedAction,
    NestedPart,
    Perform,
    PerformBinding,
    PortUsage,
    StructureModel,
)
from snakeoil.reader import read_model, read_source

HEADER = (
    "from snakeoil import (\n"
    "    Action, Attribute, Conjugate, In, Out, Param, Part, Port, PortDef, connect, flow, perform\n"
    ")\n\n\n"
    "class OnOffCmd(Attribute): ...\n\n\n"
    "class Light(Attribute): ...\n\n\n"
    "class OnOffCmdPort(PortDef):\n    on_off_cmd: Port[Out, OnOffCmd]\n\n\n"
)
LAMP = Path(__file__).resolve().parents[3] / "examples" / "lamp_actions.pyoil"
ACTION = (
    "class IlluminateRegion(Action):\n"
    "    class SendOnOffCmd(Action):\n"
    "        on_off_cmd: Param[Out, OnOffCmd]\n\n"
    "    class ProduceDirectedLight(Action):\n"
    "        on_off_cmd: In\n"
    "        light: Param[Out, Light]\n\n"
    "    on_off_cmd_flow = flow(SendOnOffCmd.on_off_cmd, ProduceDirectedLight.on_off_cmd)\n\n\n"
)
USAGE = "illuminate_region = IlluminateRegion()\n\n\n"


def read(body: str) -> tuple[StructureModel, Diagnostics, str]:
    source = HEADER + body
    diagnostics = Diagnostics()
    return read_source(source, "m.pyoil", diagnostics), diagnostics, source


def line_of(source: str, snippet: str) -> int:
    assert source.count(snippet) == 1, snippet
    return source[: source.index(snippet)].count("\n") + 1


def errors(diagnostics: Diagnostics) -> list[Problem]:
    return [p for p in diagnostics.problems if p.kind == "error"]


@pytest.mark.req("REQ-SRD-029")
@pytest.mark.req("REQ-SRD-030")
def test_tc_srd_030_an_action_definition_has_nested_actions() -> None:
    """TC-SRD-030: an Action class with two nested Action classes gives one definition.

    Example: IlluminateRegion with sendOnOffCmd and produceDirectedLight in source order.
    """
    # Given a file with the action class
    # When it is read
    model, diagnostics, source = read(ACTION)

    # Then there is one action definition with two nested actions in source order
    assert diagnostics.problems == []
    assert [a.name for a in model.action_defs] == ["IlluminateRegion"]
    definition = model.action_defs[0]
    assert definition.line == line_of(source, "class IlluminateRegion")
    nested = [m for m in definition.members if isinstance(m, NestedAction)]
    assert [n.name for n in nested] == ["SendOnOffCmd", "ProduceDirectedLight"]
    assert nested[0].line == line_of(source, "class SendOnOffCmd")


@pytest.mark.req("REQ-SRD-031")
def test_tc_srd_031_action_parameters_are_read() -> None:
    """TC-SRD-031: Param[D, T], In and Out give parameters with direction and type.

    Example: on_off_cmd out OnOffCmd, on_off_cmd in without a type, light out Light.
    """
    # Given the action class with typed and untyped parameters
    # When it is read
    model, diagnostics, source = read(ACTION)

    # Then the parameters are as written
    assert diagnostics.problems == []
    send, produce = [
        m for m in model.action_defs[0].members if isinstance(m, NestedAction)
    ]
    assert send.members == [
        ActionParam(
            "on_off_cmd", "out", "OnOffCmd", line_of(source, "on_off_cmd: Param")
        )
    ]
    assert produce.members == [
        ActionParam("on_off_cmd", "in", None, line_of(source, "on_off_cmd: In")),
        ActionParam("light", "out", "Light", line_of(source, "light: Param")),
    ]


@pytest.mark.req("REQ-SRD-032")
def test_tc_srd_032_a_succession_flow_is_read() -> None:
    """TC-SRD-032: `x = flow(A.p, B.q)` in an action class gives a flow with name, ends and line.

    Example: on_off_cmd_flow from SendOnOffCmd/on_off_cmd to ProduceDirectedLight/on_off_cmd.
    """
    # Given the action class with a flow
    # When it is read
    model, diagnostics, source = read(ACTION)

    # Then the flow is in the members of the action
    assert diagnostics.problems == []
    flows = [m for m in model.action_defs[0].members if isinstance(m, ActionFlow)]
    assert flows == [
        ActionFlow(
            "on_off_cmd_flow",
            (
                ("SendOnOffCmd", "on_off_cmd"),
                ("ProduceDirectedLight", "on_off_cmd"),
            ),
            line_of(source, "on_off_cmd_flow ="),
        )
    ]


@pytest.mark.req("REQ-SRD-033")
def test_tc_srd_033_an_action_usage_statement_is_read() -> None:
    """TC-SRD-033: `illuminate_region = IlluminateRegion()` gives an action usage.

    Example: name illuminate_region, type IlluminateRegion, its line.
    """
    # Given the action class and the statement at the top level
    # When it is read
    model, diagnostics, source = read(ACTION + USAGE)

    # Then there is one usage
    assert diagnostics.problems == []
    assert model.action_usages == [
        ActionUsage(
            "illuminate_region",
            "IlluminateRegion",
            line_of(source, "illuminate_region ="),
        )
    ]


PART = (
    "class Context(Part):\n"
    "    class User(Part):\n"
    "        on_off_cmd_port: OnOffCmdPort\n"
    "        {perform}\n\n"
    "    class Flashlight(Part):\n"
    "        on_off_cmd_port: Conjugate[OnOffCmdPort]\n\n"
    "    {more}\n"
)


def part_with(perform: str, more: str = "") -> str:
    return ACTION + USAGE + PART.replace("{perform}", perform).replace("{more}", more)


@pytest.mark.req("REQ-SRD-034")
def test_tc_srd_034_a_perform_in_a_part_is_read() -> None:
    """TC-SRD-034: `perform(u.A, p=port.f)` in a part class gives a perform with one binding.

    Example: illuminate_region and SendOnOffCmd, on_off_cmd = on_off_cmd_port.on_off_cmd, direction out.
    """
    # Given a part that performs the nested action with a binding
    text = (
        "perform(illuminate_region.SendOnOffCmd, on_off_cmd=on_off_cmd_port.on_off_cmd)"
    )
    # When it is read
    model, diagnostics, source = read(part_with(text))

    # Then the user part holds the perform
    assert diagnostics.problems == []
    context = model.parts[0]
    user = next(m for m in context.members if isinstance(m, NestedPart))
    assert (
        Perform(
            "illuminate_region",
            "SendOnOffCmd",
            [PerformBinding("on_off_cmd", "out", "on_off_cmd_port", "on_off_cmd")],
            line_of(source, "perform(illuminate_region"),
        )
        in user.members
    )


@pytest.mark.req("REQ-SRD-035")
def test_tc_srd_035_a_perform_in_an_interface_is_read() -> None:
    """TC-SRD-035: `connect(..., perform=u.f)` gives an interface with the perform of a flow.

    Example: user_to_flashlight with (illuminate_region, on_off_cmd_flow).
    """
    # Given an interface with the perform keyword
    link = (
        "user_to_flashlight = connect(\n        User.on_off_cmd_port, Flashlight.on_off_cmd_port,\n"
        "        perform=illuminate_region.on_off_cmd_flow,\n    )"
    )
    # When it is read
    model, diagnostics, _ = read(part_with("pass", link))

    # Then the interface holds the perform
    assert diagnostics.problems == []
    interfaces = [m for m in model.parts[0].members if isinstance(m, Interface)]
    assert len(interfaces) == 1
    assert interfaces[0].name == "user_to_flashlight"
    assert interfaces[0].perform == ("illuminate_region", "on_off_cmd_flow")


@pytest.mark.req("REQ-SRD-036")
def test_tc_srd_036_unknown_action_or_parameter_is_an_error() -> None:
    """TC-SRD-036: an unknown action, flow end or binding name is an error naming it.

    Example: `perform(illuminate_region.Nothing)` names Nothing.
    """
    # Given a perform of an unknown action, a flow with an unknown parameter and an unknown binding
    bad_flow = ACTION.replace(
        "    on_off_cmd_flow =",
        "    bad = flow(SendOnOffCmd.nothing, ProduceDirectedLight.light)\n    on_off_cmd_flow =",
    )
    body = (
        bad_flow
        + USAGE
        + PART.replace(
            "{perform}",
            "perform(illuminate_region.Nothing)\n"
            "        perform(illuminate_region.SendOnOffCmd, nothing=on_off_cmd_port.on_off_cmd)",
        ).replace("{more}", "")
    )

    # When it is read
    _, diagnostics, source = read(body)

    # Then there is one error each with the name and the line of the statement
    found = {(p.name, p.line) for p in errors(diagnostics)}
    assert found == {
        ("Nothing", line_of(source, "perform(illuminate_region.Nothing)")),
        ("nothing", line_of(source, "bad = flow")),
        ("nothing", line_of(source, "nothing=on_off_cmd_port")),
    }


@pytest.mark.req("REQ-SRD-037")
def test_tc_srd_037_a_binding_that_is_no_port_feature_is_an_error() -> None:
    """TC-SRD-037: a binding value that is no port of the part with a feature is an error.

    Example: `on_off_cmd=5`.
    """
    # Given two performs with wrong binding values
    text = (
        "perform(illuminate_region.SendOnOffCmd, on_off_cmd=5)\n"
        "        perform(illuminate_region.SendOnOffCmd, on_off_cmd=other_part.port.feature)"
    )

    # When it is read
    model, diagnostics, source = read(part_with(text))

    # Then there is one error each at the line of the perform and no binding is read
    assert sorted(p.line for p in errors(diagnostics)) == [
        line_of(source, "on_off_cmd=5"),
        line_of(source, "other_part.port.feature"),
    ]
    user = next(m for m in model.parts[0].members if isinstance(m, NestedPart))
    assert [m for m in user.members if isinstance(m, Perform) and m.bindings] == []


@pytest.mark.req("REQ-SRD-038")
def test_tc_srd_038_a_malformed_action_statement_is_an_error() -> None:
    """TC-SRD-038: a flow with one end, a perform without an action and `X(1)` are errors.

    Example: `flow(SendOnOffCmd.on_off_cmd)`.
    """
    # Given the three malformed statements
    bad_flow = ACTION.replace(
        "    on_off_cmd_flow =",
        "    one_end = flow(SendOnOffCmd.on_off_cmd)\n    on_off_cmd_flow =",
    )
    body = (
        bad_flow
        + "x = IlluminateRegion(1)\n\n\n"
        + USAGE
        + PART.replace("{perform}", "perform()").replace("{more}", "")
    )

    # When it is read
    model, diagnostics, source = read(body)

    # Then there is one error each at its line and nothing is read from them
    assert sorted(p.line for p in errors(diagnostics)) == sorted(
        [
            line_of(source, "one_end ="),
            line_of(source, "x = IlluminateRegion(1)"),
            line_of(source, "perform()"),
        ]
    )
    assert [
        m.name for m in model.action_defs[0].members if isinstance(m, ActionFlow)
    ] == ["on_off_cmd_flow"]
    assert [u.name for u in model.action_usages] == ["illuminate_region"]
    user = next(m for m in model.parts[0].members if isinstance(m, NestedPart))
    assert [m for m in user.members if isinstance(m, Perform)] == []


@pytest.mark.req("REQ-SRD-039")
def test_tc_srd_039_a_nested_class_that_is_no_action_is_an_error() -> None:
    """TC-SRD-039: nested E(Part), F(Action, Part) and G(Action, metaclass=type) are errors.

    Example: one error each naming E, F and G.
    """
    # Given an action class with the three nested classes
    body = (
        "class Act(Action):\n"
        "    class E(Part): ...\n"
        "    class F(Action, Part): ...\n"
        "    class G(Action, metaclass=type): ...\n"
    )

    # When it is read
    model, diagnostics, source = read(body)

    # Then there is one error each, with name and line, and no nested action
    assert {(p.name, p.line) for p in errors(diagnostics)} == {
        ("E", line_of(source, "class E")),
        ("F", line_of(source, "class F")),
        ("G", line_of(source, "class G")),
    }
    assert [
        m for m in model.action_defs[0].members if isinstance(m, NestedAction)
    ] == []


@pytest.mark.req("REQ-SRD-040")
def test_tc_srd_040_a_flow_end_through_nested_levels_is_an_error() -> None:
    """TC-SRD-040: `flow(A.B.p, C.q)` is an error at its line and no flow is read.

    Example: limit of slice 5, like D-6 for interface ends.
    """
    # Given an action class with a flow end through two levels
    body = (
        "class Act(Action):\n"
        "    class A(Action):\n"
        "        class B(Action):\n"
        "            p: Out\n\n"
        "    class C(Action):\n"
        "        q: In\n\n"
        "    deep = flow(A.B.p, C.q)\n"
    )

    # When it is read
    model, diagnostics, source = read(body)

    # Then there is one error at the line of the flow and no flow
    assert [p.line for p in errors(diagnostics)] == [line_of(source, "deep =")]
    assert [m for m in model.action_defs[0].members if isinstance(m, ActionFlow)] == []


@pytest.mark.req("REQ-SRD-041")
def test_tc_srd_041_a_module_level_class_with_action_and_another_base_is_an_error() -> (
    None
):
    """TC-SRD-041: module-level X(Action, Part) and Y(Action, metaclass=type) are errors.

    Example: one error each naming X and Y; no action definition.
    """
    # Given the two module-level classes
    body = "class X(Action, Part): ...\n\n\nclass Y(Action, metaclass=type): ...\n"

    # When it is read
    model, diagnostics, source = read(body)

    # Then there is one error each, and no action definition
    assert {(p.name, p.line) for p in errors(diagnostics)} == {
        ("X", line_of(source, "class X")),
        ("Y", line_of(source, "class Y")),
    }
    assert model.action_defs == []


@pytest.mark.req("REQ-RDR-012")
def test_tc_rdr_012_the_action_example_is_read_as_a_whole() -> None:
    """TC-RDR-012: the action look-alike is read with all its action elements and no problem.

    Example: one definition Illuminate, one usage, three performs, two interfaces with a perform.
    """
    # Given the example
    diagnostics = Diagnostics()

    # When read_model is run on it
    model = read_model(LAMP, diagnostics)

    # Then the action elements are all there and there is no problem
    assert diagnostics.problems == []
    assert [d.name for d in model.action_defs] == ["Illuminate"]
    members = model.action_defs[0].members
    nested = [m for m in members if isinstance(m, NestedAction)]
    assert [n.name for n in nested] == ["Press", "Radiate", "Receive"]
    params = [p for n in nested for p in n.members if isinstance(p, ActionParam)]
    assert [(p.name, p.direction, p.type) for p in params] == [
        ("request", "out", "Request"),
        ("request", "in", None),
        ("glow", "out", "Glow"),
        ("glow", "in", "Glow"),
    ]
    assert [m.name for m in members if isinstance(m, ActionFlow)] == [
        "request_flow",
        "glow_flow",
    ]
    assert [(u.name, u.type) for u in model.action_usages] == [
        ("illuminate", "Illuminate")
    ]
    room = model.parts[0]
    parts = [m for m in room.members if isinstance(m, NestedPart)]
    performs = [m for p in parts for m in p.members if isinstance(m, Perform)]
    assert [(p.usage, p.action) for p in performs] == [
        ("illuminate", "Press"),
        ("illuminate", "Radiate"),
        ("illuminate", "Receive"),
    ]
    assert [(b.name, b.direction) for b in performs[1].bindings] == [
        ("request", "in"),
        ("glow", "out"),
    ]
    interfaces = [m for m in room.members if isinstance(m, Interface)]
    assert [i.perform for i in interfaces] == [
        ("illuminate", "request_flow"),
        ("illuminate", "glow_flow"),
    ]
    assert PortUsage("request_port", "RequestPort", False, 70) in parts[0].members
